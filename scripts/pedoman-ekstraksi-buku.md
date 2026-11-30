# Ekstraksi semantik buku Informatika

Gunakan skill Graphify dan delegasikan ekstraksi per buku kepada subagen. Baca semua berkas `chunks` untuk buku dalam `katalog-buku.json` secara bertahap, tanpa pemotongan output. Jangan memakai pengetahuan umum untuk mengisi bagian yang belum dibaca.

Simpan satu fragmen JSON di `graphify-out/semantic/<book_id>.json` dengan `book_sha256` yang cocok.

- Node wajib: `id`, `label`, `file_type`, `source_file`, `source_location`, `kind`, `summary`, `pdf_page`.
- `source_file`: path absolut berkas chunk sumber. `pdf_page`: nomor dari penanda `## Halaman PDF N`. `source_location`: `Halaman PDF N; nama bagian`.
- `id`: deterministik, huruf kecil, hanya `[a-z0-9_]`, berasal dari path chunk dan nama konsep.
- `kind`: `chapter`, `subchapter`, `concept`, `example`, `activity`, atau `assessment`.
- `file_type`: `concept` untuk konsep; `document` untuk struktur bab/contoh/aktivitas/asesmen.
- `summary`: 1–3 kalimat Bahasa Indonesia yang didukung sumber. Jangan menyalin panjang isi buku. Pertahankan istilah agar pencarian konsisten lintas buku.
- Cakup setiap bab utama dan pilih konsep, contoh, aktivitas, serta asesmen yang representatif. Nyatakan cakupan ini sebagai indeks konsep terpilih, bukan seluruh soal.
- Edge wajib: `source`, `target`, `relation`, `source_file`, `source_location`, `confidence`, `confidence_score`, `weight`. Semua endpoint didefinisikan pada fragmen yang sama.
- Relasi Graphify: `references`, `cites`, `conceptually_related_to`, `semantically_similar_to`, atau `rationale_for`. Tambahkan `relation_detail` untuk arti pedagogis khusus.
- `EXTRACTED` = eksplisit di sumber, skor 1.0. `INFERRED` = kesimpulan beralasan, skor 0.95/0.85/0.75/0.65/0.55. `AMBIGUOUS` = belum pasti, skor 0.1–0.3. Jangan mengarang relasi prasyarat.
- `hyperedges` boleh kosong. Jangan membuat root buku; skrip pembangunan menambahkannya.
- `input_tokens`/`output_tokens` hanya boleh diisi dari metrik nyata. Bila antarmuka tidak menyediakannya, gunakan 0 sebagai placeholder dan nyatakan ketidaktersediaan metrik pada `coverage_note`.

Validasi JSON, endpoint edge, sumber, halaman, dan SHA sebelum menulis. Seluruh fragmen harus valid sebelum `buku.ps1 build` dijalankan. Pertahankan fragmen yang tidak berubah. Tinjau `diagnostics.json` dan laporan hasil pembangunan sebelum menggunakan graf.
