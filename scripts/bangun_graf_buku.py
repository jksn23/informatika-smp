"""Validate cached semantic fragments, then build a directed Graphify graph.

Semantic fragments must be produced from the actual text by an AI agent.
This script never silently stamps stale fragments as current.
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
import json
import re
import sys
from pathlib import Path
from datetime import datetime, timezone
from indeks_buku import ROOT, OUT, TEXT, dump


def main():
    from graphify.build import build_from_json
    from graphify.cluster import cluster, score_all
    from graphify.analyze import god_nodes, surprising_connections, suggest_questions
    from graphify.report import generate
    from graphify.export import to_json
    from graphify.detect import detect, save_manifest
    from graphify.cache import save_semantic_cache
    from graphify.diagnostics import diagnose_extraction, format_diagnostic_report

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--force", action="store_true", help="Allow an intentional smaller graph after removal")
    args = parser.parse_args()
    catalog = json.loads((ROOT / "katalog-buku.json").read_text(encoding="utf-8"))
    detection = detect(TEXT, extra_excludes=["**/pages.json"])
    dump(OUT / ".graphify_detect.json", detection)
    print(f"Corpus: {detection['total_files']} files, ~{detection.get('total_words', 0)} words", flush=True)
    if detection["total_files"] > 500 or detection.get("total_words", 0) > 2_000_000:
        raise ValueError("Corpus exceeds reviewed size; split the corpus before rebuilding")
    if detection.get("skipped_sensitive"):
        print("Skipped sensitive: " + str(detection["skipped_sensitive"]))
    nodes, edges, hyperedges, all_sem = [], [], [], {"nodes": [], "edges": [], "hyperedges": []}
    known = set()
    def add(n):
        if n["id"] in known:
            raise ValueError("Duplicate node ID: " + n["id"])
        known.add(n["id"])
        nodes.append(n)
    def edge(a, b, relation, source_file, location, confidence="EXTRACTED", score=1.0):
        edges.append(dict(source=a, target=b, relation=relation, source_file=source_file,
                          source_location=location, confidence=confidence, confidence_score=score,
                          weight=1.0, _origin="semantic"))
    for book in catalog["books"]:
        part_path = OUT / "semantic" / (book["id"] + ".json")
        part = json.loads(part_path.read_text(encoding="utf-8"))
        if part.get("book_sha256") != book["sha256"]:
            raise ValueError("Missing/stale semantic fragment: " + book["id"])
        if not isinstance(part.get("nodes"), list) or not part["nodes"] or not isinstance(part.get("edges"), list):
            raise ValueError("Invalid extraction: " + str(part_path))
        chunks = {str((ROOT / c).resolve()).replace("\\", "/"): c for c in book["chunks"]}
        book_id = "book_" + book["id"]
        add(dict(id=book_id, label=book["title"], file_type="document", source_file=book["chunks"][0],
                 source_location="Halaman PDF 1", pdf_path=book["path"], book_id=book["id"],
                 grade=book["grade"], role=book["role"], kind="book", _origin="semantic"))
        chunk_nodes = {}
        for c in book["chunks"]:
            start, end = map(int, re.search(r"p(\d+)-(\d+)\.md$", c).groups())
            nid = "chunk_" + book["id"] + f"_{start}_{end}"
            chunk_nodes[c] = nid
            add(dict(id=nid, label=f"{book['title']} — halaman PDF {start}–{end}",
                     file_type="document", source_file=c, source_location=f"Halaman PDF {start}–{end}",
                     book_id=book["id"], grade=book["grade"], role=book["role"], kind="page_range",
                     pdf_path=book["path"], pdf_page_start=start, pdf_page_end=end, _origin="semantic"))
            edge(book_id, nid, "contains", c, f"Halaman PDF {start}–{end}")
        for n in part["nodes"]:
            if not re.fullmatch(r"[a-z0-9_]+", n["id"]):
                raise ValueError("Invalid semantic ID: " + n["id"])
            path = str(Path(n["source_file"]).resolve()).replace("\\", "/")
            if path not in chunks:
                raise ValueError("Source outside assigned book: " + path)
            page = n.get("pdf_page")
            if not isinstance(page, int) or not 1 <= page <= book["page_count"]:
                raise ValueError("Missing/invalid PDF page: " + n["id"])
            range_start, range_end = map(int, re.search(r"p(\d+)-(\d+)\.md$", chunks[path]).groups())
            if not range_start <= page <= range_end:
                raise ValueError("Source chunk/page mismatch: " + n["id"])
            if not n.get("summary") or not n.get("source_location"):
                raise ValueError("Missing summary/location: " + n["id"])
            n.update(book_id=book["id"], grade=book["grade"], role=book["role"], pdf_path=book["path"], _origin="semantic")
            add(n)
            edge(chunk_nodes[chunks[path]], n["id"], "contains", n["source_file"], n["source_location"])
        for e in part["edges"]:
            confidence, score = e.get("confidence"), e.get("confidence_score")
            if confidence not in ("EXTRACTED", "INFERRED", "AMBIGUOUS") or not isinstance(score, (int, float)) or not 0 <= score <= 1:
                raise ValueError("Invalid evidence/confidence")
            if confidence == "EXTRACTED" and score != 1.0:
                raise ValueError("Extracted confidence must be 1.0")
            e["_origin"] = "semantic"
        edges.extend(part["edges"])
        hyperedges.extend(part.get("hyperedges", []))
        for key in ("nodes", "edges", "hyperedges"):
            all_sem[key].extend(part.get(key, []))
    if any(e["source"] not in known or e["target"] not in known for e in edges):
        raise ValueError("Dangling edge endpoint")
    # Same label is a navigational lead, not proof that curricula define it identically.
    groups = defaultdict(list)
    for n in nodes:
        if n.get("kind") in ("concept", "subchapter"):
            groups[re.sub(r"\s+", " ", n["label"].casefold().strip())].append(n)
    for label, group in groups.items():
        if len(label) < 5 or label in {"refleksi", "asesmen", "evaluasi", "rangkuman", "pendahuluan"}:
            continue
        for i, a in enumerate(group):
            for b in group[i+1:]:
                if a["book_id"] != b["book_id"]:
                    edge(a["id"], b["id"], "semantically_similar_to", a["source_file"], a["source_location"], "INFERRED", 0.75)
    # Keep every distinct relationship, including multiple relations between a pair.
    seen, unique_edges = set(), []
    for e in edges:
        key = (e["source"], e["target"], e["relation"])
        if key not in seen:
            seen.add(key); unique_edges.append(e)
    extraction = dict(nodes=nodes, edges=unique_edges, hyperedges=hyperedges, input_tokens=0, output_tokens=0)
    diagnostic = diagnose_extraction(extraction, directed=True, root=str(ROOT))
    dump(OUT / "diagnostics.json", diagnostic)
    print(format_diagnostic_report(diagnostic), flush=True)
    graph = build_from_json(extraction, root=ROOT, directed=True, dedup=False)
    if not graph:
        raise ValueError("Empty graph; refusing to overwrite")
    if graph.number_of_nodes() > 5000:
        raise ValueError("Graph exceeds reviewed visualization limit of 5000 nodes")
    communities = cluster(graph)
    cohesion = score_all(graph, communities)
    labels = {}
    for cid, members in communities.items():
        candidates = [n for n in members if graph.nodes[n].get("kind") == "chapter"]
        if not candidates:
            candidates = [n for n in members if graph.nodes[n].get("kind") in ("concept", "subchapter")]
        if candidates:
            anchor = max(candidates, key=lambda n: graph.degree(n))
            labels[cid] = graph.nodes[anchor]["label"][:90]
        else:
            labels[cid] = Counter(graph.nodes[n].get("grade", "Dokumen") for n in members).most_common(1)[0][0] + " — sumber buku"
    gods = god_nodes(graph)
    surprises = surprising_connections(graph, communities)
    questions = suggest_questions(graph, communities, labels)
    # No usage metrics are supplied by the subagent interface; do not invent token counts.
    tokens = {"input": 0, "output": 0}
    report = generate(graph, communities, cohesion, labels, gods, surprises, detection, tokens, str(ROOT), suggested_questions=questions)
    report += "\n## Batas cakupan dan biaya\n\nSemua halaman PDF tersedia di indeks teks. Graf berisi konsep terpilih hasil ekstraksi AI, bukan semua kalimat/soal. Nomor halaman tercetak belum diverifikasi. Halaman minim teks, gambar, dan tabel perlu pemeriksaan visual.\n\nBiaya token ekstraksi semantik: tidak tersedia dari antarmuka subagen; nilai 0 pada templat laporan bukan berarti pemrosesan gratis. Tidak ada panggilan API berbayar terpisah oleh skrip ini.\n"
    if not to_json(graph, communities, str(OUT / "graph.json"), force=args.force, community_labels=labels, original_links=unique_edges):
        raise ValueError("Graphify refused smaller graph; inspect changes before --force")
    (OUT / "GRAPH_REPORT.md").write_text(report, encoding="utf-8")
    dump(OUT / ".graphify_labels.json", {str(k): v for k, v in labels.items()})
    dump(OUT / "extraction.json", extraction)
    dump(OUT / "analysis.json", dict(communities=communities, cohesion=cohesion, labels=labels, gods=gods, surprises=surprises, questions=questions))
    prompt = ROOT / "scripts" / "pedoman-ekstraksi.md"
    files = [str((ROOT / c).resolve()) for b in catalog["books"] for c in b["chunks"]]
    save_semantic_cache(all_sem["nodes"], all_sem["edges"], all_sem["hyperedges"], root=str(TEXT), allowed_source_files=files, prompt_file=str(prompt))
    save_manifest({"document": files}, str(OUT / "manifest.json"), root=ROOT, scan_corpus=set(files))
    dump(OUT / "update-status.json", dict(changed_books=[], semantic_refresh_needed=[], built_at=datetime.now(timezone.utc).isoformat(),
                                          nodes=graph.number_of_nodes(), edges=graph.number_of_edges(), books=len(catalog["books"]),
                                          token_usage=None, token_usage_note="Not exposed by subagent interface"))
    (OUT / ".graphify_python").write_text(sys.executable, encoding="utf-8")
    (OUT / ".graphify_root").write_text(str(ROOT), encoding="utf-8")
    print(f"Graph: {graph.number_of_nodes()} nodes, {graph.number_of_edges()} edges, {len(communities)} communities")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
