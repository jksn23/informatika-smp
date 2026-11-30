# Indeks buku Informatika

Indeks ini menggabungkan graf konsep Graphify dengan pencarian teks lokal SQLite FTS5. Skrip tidak mengunggah buku atau memanggil API LLM. Ekstraksi konsep awal menggunakan AI dalam sesi; graf bukan penyimpanan pemahaman sempurna seluruh buku.

## Isi dan lokasi

| Berkas/folder | Fungsi |
|---|---|
| `konfigurasi-buku.json` | Daftar sumber resmi yang dipilih; tambah buku di sini |
| `katalog-buku.json` | SHA-256, jumlah halaman, lokasi PDF, salinan yang dikecualikan |
| `sumber-teks/<book_id>/pages.json` | Semua teks per halaman; nomor halaman tercetak belum diverifikasi |
| `sumber-teks/<book_id>/pNNNN-NNNN.md` | Teks per rentang 24 halaman untuk ekstraksi AI |
| `graphify-out/buku.sqlite3` | Indeks pencarian teks lengkap, bisa dibangun ulang |
| `graphify-out/semantic/*.json` | Hasil ekstraksi konsep per buku, wajib dipertahankan |
| `graphify-out/graph.json` | Graf persisten yang dibaca MCP Graphify |
| `graphify-out/graph.html` | Visualisasi graf yang dapat dibuka di browser |
| `graphify-out/GRAPH_REPORT.md` | Struktur komunitas, cohesion, dan batas cakupan |
| `graphify-out/update-status.json` | Buku yang memerlukan penyegaran semantik |
| `.codex/config.toml` | Dua server MCP khusus proyek ini |

Buku utuh dipakai sebagai sumber resmi. Pecahan PDF tidak diindeks ulang; salinan identik diverifikasi dengan hash. Panduan guru kelas VIII belum tersedia pada daftar sumber. Tambahkan bila tersedia. Halaman dengan teks sangat sedikit dicatat pada `low_text_pages`; gambar dan tabel pada halaman lain juga perlu diperiksa langsung pada PDF.

## Penggunaan sehari-hari

Dari PowerShell pada folder proyek:

```powershell
.\scripts\buku.ps1 search 'dekomposisi' -Grade VII
.\scripts\buku.ps1 search 'privasi data' -Book informatika_ix_siswa
.\scripts\buku.ps1 page -Book informatika_vii_siswa -Page 21
.\scripts\buku.ps1 status
graphify query "dekomposisi" --budget 2000
```

Pencarian teks memakai kata/token dan peringkat BM25, bukan embedding. Jika konsep tidak ditemukan, coba istilah lain yang memang ada pada label atau teks buku. Kata digabung menggunakan OR; periksa relevansi hasil berperingkat. Filter kelas/buku membantu membatasi konteks.

Contoh permintaan kepada AI: “Gunakan indeks buku untuk mencari konsep berpikir komputasional kelas VII, telusuri halaman sumber, lalu susun kegiatan berdasarkan AGENTS.md.”

## MCP

Setelah konfigurasi proyek dimuat ulang oleh klien Codex, tersedia:

- `spekat-graphify`: pencarian node, tetangga, komunitas, dan jalur antarkonsep.
- `spekat-buku`: `search_book_pages`, `read_book_page`, dan `book_index_status`.

Server menggunakan stdio lokal; tidak perlu membuka port. Konfigurasi ini tidak menambahkan tool secara retroaktif ke sesi yang berjalan. Jika tool belum muncul, buka sesi baru atau muat ulang klien. Fallback PowerShell tetap dapat dipakai. Konfigurasi MCP global lain tidak diubah.

## Menambah atau memperbarui buku

1. Tambahkan sumber resmi ke `konfigurasi-buku.json`, atau ganti PDF pada jalur sumber yang sama. Jangan hapus sumber asli.
2. Jalankan `.\scripts\buku.ps1 prepare`. Hanya PDF berubah/belum tersimpan yang diekstrak; indeks pencarian teks dibangun ulang secara lokal.
3. Baca `semantic_refresh_needed`. Minta AI mengekstrak ulang **hanya buku yang ditandai**, mengikuti `scripts/pedoman-ekstraksi-buku.md`. Tahap ini memerlukan pembacaan sumber berubah, bukan pengindeksan AST kode.
4. Jalankan `.\scripts\buku.ps1 build`. SHA dan seluruh fragmen divalidasi sebelum graf ditulis. Periksa laporan dan diagnostik.

Graf lama tidak dianggap mutakhir untuk sumber berubah. Pembangunan yang sengaja mengurangi jumlah node memerlukan pemeriksaan lalu `bangun_graf_buku.py --force`; jangan otomatis memaksa melewati pengaman Graphify.

## Memasang ulang dependensi

Implementasi memakai Python lingkungan tool uv Graphify di `%APPDATA%\uv\tools\graphifyy\Scripts\python.exe`.

```powershell
uv tool install --reinstall graphifyy==0.9.115
uv pip install --python "$env:APPDATA\uv\tools\graphifyy\Scripts\python.exe" -r requirements-indeks.txt
```

Jalur absolut pada `.codex/config.toml` sesuai komputer ini. Jika proyek dipindah, sesuaikan jalur interpreter, skrip, dan `graph.json`. Backup PDF asli, katalog, konfigurasi, teks, dan fragmen semantik; indeks SQLite serta visualisasi dapat dibuat ulang.

## Batas interpretasi

- Semua halaman masuk indeks teks; graf menyimpan pilihan konsep dan hubungan, bukan seluruh kalimat atau soal.
- Nomor rujukan adalah **halaman PDF**, mulai dari 1. Metadata label PDF tidak otomatis sama dengan nomor tercetak.
- `EXTRACTED` adalah hubungan eksplisit; `INFERRED` adalah kesimpulan; `AMBIGUOUS` perlu verifikasi.
- Relasi lintas buku berlabel sama ditambahkan sebagai `INFERRED` (0.75), hanya petunjuk kemiripan, bukan penyamaan definisi atau bukti prasyarat.
- Ringkasan AI dapat keliru; halaman sumber tetap acuan. Tabel, diagram, dan rumus perlu pemeriksaan visual. Tidak dilakukan OCR otomatis.
- Biaya token subagen tidak tersedia dari antarmuka sesi. Nilai nol pada templat laporan bukan klaim bahwa ekstraksi tanpa biaya pemrosesan.
