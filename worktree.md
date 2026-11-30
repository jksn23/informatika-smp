# Peta Struktur Folder SPEKAT

```text
spekat/
|-- AGENTS.md
|-- README.md
|-- worktree.md
|-- katalog-buku.json
|-- konfigurasi-buku.json
|-- requirements-indeks.txt
|-- .agents/
|-- .codex/
|-- dokumentasi/
|   |-- PANDUAN_INDEKS_BUKU.md
|   `-- README_PEMASANGAN.md
|-- graphify-out/
|-- interaktif/
|   |-- kelas-vii/
|   |-- kelas-viii/
|   `-- kelas-ix/
|-- materi/
|   |-- kelas-vii/
|   |-- kelas-viii/
|   |-- kelas-ix/
|   `-- pedagogi/
|-- prompts/
|-- referensi/
|   |-- buku/
|   |   |-- kelas-vii/
|   |   |-- kelas-viii/
|   |   `-- kelas-ix/
|   |-- kurikulum/
|   `-- pedagogi/
|-- scripts/
|-- sumber-teks/
|-- tugas/
|   |-- kelas-vii/
|   |-- kelas-viii/
|   `-- kelas-ix/
`-- tmp/
```

## Pembagian isi

- `materi/` menyimpan modul pertemuan, panduan pembelajaran, dan kerangka pedagogi.
- `tugas/` menyimpan pekerjaan siswa, LKPD, tugas rumah, kunci, serta petunjuk pengumpulan.
- `interaktif/` menyimpan media pembelajaran HTML. HTML yang merupakan lembar tugas tetap berada di `tugas/`.
- `referensi/` menyimpan PDF buku dan panduan resmi, arsip PDF terbagi, dokumen kurikulum, serta catatan riset pedagogi.
- `prompts/` dan `dokumentasi/` memisahkan prompt kerja dari panduan teknis.

Folder infrastruktur `.agents/`, `.codex/`, `scripts/`, `sumber-teks/`, dan `graphify-out/` tetap berada di root karena dipakai oleh konfigurasi dan skrip indeks buku. `konfigurasi-buku.json`, `katalog-buku.json`, dan `requirements-indeks.txt` juga tetap di root agar entry point indeks tetap konsisten.
