"""Persistent page text + SQLite FTS5. Run with Python containing PyMuPDF.

No LLM/API or network is used. Semantic extraction is a separate agent step.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3
import sys
from contextlib import closing
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "graphify-out"
TEXT = ROOT / "sumber-teks"
DB = OUT / "buku.sqlite3"


def dump(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)


def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def prepare(force=False):
    import pymupdf
    config = json.loads((ROOT / "konfigurasi-buku.json").read_text(encoding="utf-8"))
    previous = json.loads((ROOT / "katalog-buku.json").read_text(encoding="utf-8")) if (ROOT / "katalog-buku.json").exists() else {"books": []}
    old = {b["id"]: b for b in previous["books"]}
    books, changed = [], []
    TEXT.mkdir(exist_ok=True)
    OUT.mkdir(exist_ok=True)
    for spec in config["books"]:
        path = ROOT / spec["path"]
        digest = sha(path)
        cache = TEXT / spec["id"] / "pages.json"
        if not force and old.get(spec["id"], {}).get("sha256") == digest and old.get(spec["id"], {}).get("extractor") == "pymupdf-sort-v1" and cache.exists() and all((ROOT / c).exists() for c in old[spec["id"]]["chunks"]):
            books.append(old[spec["id"]])
            print(f"UNCHANGED {spec['id']}", flush=True)
            continue
        reader = pymupdf.open(path)
        pages = []
        for index, page in enumerate(reader):
            text = (page.get_text(sort=True) or "").replace("\x00", "")
            # PDF page labels are metadata, NOT verified printed folios.
            pages.append({"pdf_page": index + 1, "pdf_label": page.get_label(),
                          "printed_page": None, "text": text, "needs_visual_check": len(text.strip()) < 80})
        directory = cache.parent
        directory.mkdir(exist_ok=True)
        dump(cache, pages)
        chunks = []
        for start in range(0, len(pages), config["chunk_pages"]):
            group = pages[start:start + config["chunk_pages"]]
            target = directory / f"p{start+1:04d}-{start+len(group):04d}.md"
            content = f"# {spec['title']}\n\nPDF sumber: {spec['path']}\n\n"
            for p in group:
                content += f"## Halaman PDF {p['pdf_page']}\n\n{p['text']}\n\n"
            target.write_text(content, encoding="utf-8")
            chunks.append(target.relative_to(ROOT).as_posix())
        # Remove obsolete generated ranges only; never user files.
        keep = {Path(c).name for c in chunks}
        for stale in directory.glob("p[0-9][0-9][0-9][0-9]-[0-9][0-9][0-9][0-9].md"):
            if stale.name not in keep:
                stale.unlink()
        record = dict(spec, sha256=digest, extractor="pymupdf-sort-v1", page_count=len(pages),
                      word_count=sum(len(p["text"].split()) for p in pages),
                      low_text_pages=[p["pdf_page"] for p in pages if p["needs_visual_check"]],
                      text_pages=cache.relative_to(ROOT).as_posix(), chunks=chunks)
        books.append(record)
        changed.append(spec["id"])
        reader.close()
        print(f"EXTRACTED {spec['id']}: {len(pages)} pages, {record['word_count']} words", flush=True)
    # Match copies by byte hash; split copies are excluded explicitly, not guessed as unique books.
    canonical = {b["path"] for b in books}
    by_hash = {b["sha256"]: b["id"] for b in books}
    excluded = []
    for path in sorted(ROOT.rglob("*.pdf")):
        if not path.is_file() or path.relative_to(ROOT).as_posix() in canonical:
            continue
        digest = sha(path)
        excluded.append({"path": path.relative_to(ROOT).as_posix(),
                         "reason": "identical_copy" if digest in by_hash else "not_selected_as_canonical",
                         "identical_to": by_hash.get(digest)})
    catalog = {"schema_version": 1, "updated_at": datetime.now(timezone.utc).isoformat(),
               "printed_page_policy": "Unverified printed folios are null; cite pdf_page. PDF label is separate metadata.",
               "books": books, "excluded_pdfs": excluded}
    dump(ROOT / "katalog-buku.json", catalog)
    # Stage and replace the entire search DB, retaining the old DB if extraction/build fails.
    staging = DB.with_suffix(".tmp.sqlite3")
    if staging.exists():
        staging.unlink()
    with closing(sqlite3.connect(staging)) as conn, conn:
        conn.execute("CREATE TABLE pages(book_id TEXT, title TEXT, grade TEXT, role TEXT, pdf_path TEXT, pdf_page INTEGER, text TEXT, PRIMARY KEY(book_id,pdf_page))")
        conn.execute("CREATE VIRTUAL TABLE pages_fts USING fts5(text, content='pages', content_rowid='rowid', tokenize='unicode61')")
        for b in books:
            for p in json.loads((ROOT / b["text_pages"]).read_text(encoding="utf-8")):
                conn.execute("INSERT INTO pages VALUES(?,?,?,?,?,?,?)", (b["id"], b["title"], b["grade"], b["role"], b["path"], p["pdf_page"], p["text"]))
        conn.execute("INSERT INTO pages_fts(pages_fts) VALUES('rebuild')")
    staging.replace(DB)
    status_path = OUT / "update-status.json"
    status = json.loads(status_path.read_text(encoding="utf-8")) if status_path.exists() else {}
    status.update(changed_books=changed, semantic_refresh_needed=[])
    for b in books:
        part = OUT / "semantic" / (b["id"] + ".json")
        data = json.loads(part.read_text(encoding="utf-8")) if part.exists() else {}
        if data.get("book_sha256") != b["sha256"]:
            status["semantic_refresh_needed"].append(b["id"])
    dump(OUT / "update-status.json", status)
    print(json.dumps(status, ensure_ascii=False))


def search(query, grade=None, book=None, limit=5):
    terms = re.findall(r"[^\W_]+", query, re.UNICODE)
    if not terms:
        return []
    expression = " OR ".join('"' + term.replace('"', '""') + '"' for term in terms)
    sql = "SELECT p.book_id,p.title,p.grade,p.pdf_path,p.pdf_page,snippet(pages_fts,0,'[',']',' … ',50) AS excerpt,bm25(pages_fts) AS rank FROM pages_fts JOIN pages p ON p.rowid=pages_fts.rowid WHERE pages_fts MATCH ?"
    params = [expression]
    for column, value in (("grade", grade), ("book_id", book)):
        if value:
            sql += f" AND p.{column}=?"
            params.append(value)
    sql += " ORDER BY rank,p.book_id,p.pdf_page LIMIT ?"
    params.append(max(1, min(limit, 50)))
    with closing(sqlite3.connect(f"file:{DB.as_posix()}?mode=ro", uri=True)) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(row) for row in conn.execute(sql, params)]


def page(book, number):
    with closing(sqlite3.connect(f"file:{DB.as_posix()}?mode=ro", uri=True)) as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute("SELECT * FROM pages WHERE book_id=? AND pdf_page=?", (book, number)).fetchone()
        if not row:
            raise ValueError("Book/page not found")
        return dict(row)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("prepare"); p.add_argument("--force", action="store_true")
    p = sub.add_parser("search"); p.add_argument("query"); p.add_argument("--grade"); p.add_argument("--book"); p.add_argument("--limit", type=int, default=5)
    p = sub.add_parser("page"); p.add_argument("book"); p.add_argument("number", type=int)
    args = parser.parse_args()
    if args.command == "prepare":
        prepare(args.force)
    elif args.command == "search":
        print(json.dumps(search(args.query, args.grade, args.book, args.limit), ensure_ascii=False, indent=2))
    else:
        print(json.dumps(page(args.book, args.number), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
