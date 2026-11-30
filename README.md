# SPEKAT ? Materi Pembelajaran Informatika SMP

Repositori ini menyimpan materi ajar, tugas siswa, media interaktif, referensi sumber, dan infrastruktur indeks buku.

## Struktur utama

| Folder | Isi |
|---|---|
| `materi/kelas-vii` sampai `materi/kelas-ix` | Modul belajar aktif, panduan guru, dan contoh uji skill per kelas |
| `materi/pedagogi` | Kerangka desain pembelajaran dan contoh modul berbasis sains belajar |
| `tugas/kelas-vii` sampai `tugas/kelas-ix` | Tugas rumah, LKPD, tugas mandiri, petunjuk siswa, dan kunci/panduan tugas |
| `interaktif/kelas-vii` sampai `interaktif/kelas-ix` | Media HTML interaktif untuk kegiatan pembelajaran |
| `referensi/buku` | Buku siswa, panduan guru, arsip PDF terbagi, dan salinan yang tidak dipilih sebagai sumber utama |
| `referensi/kurikulum` | Dokumen kurikulum dan panduan mata pelajaran |
| `referensi/pedagogi` | Catatan dan landasan riset pembelajaran |
| `prompts` | Prompt master untuk menyusun materi per pertemuan |
| `dokumentasi` | Panduan indeks buku dan petunjuk pemasangan |

## Infrastruktur proyek

- `AGENTS.md` berisi instruksi kerja AI untuk proyek ini.
- `konfigurasi-buku.json` memilih PDF sumber resmi untuk indeks.
- `katalog-buku.json` menyimpan metadata, hash, halaman, dan daftar PDF yang dikecualikan.
- `sumber-teks/` menyimpan hasil ekstraksi teks per halaman dan fragmen buku.
- `graphify-out/` menyimpan indeks pencarian dan status pemrosesan buku.
- `scripts/` berisi perintah untuk menyiapkan, mencari, dan membangun indeks.
- `.agents/` dan `.codex/` menyimpan skill serta konfigurasi MCP proyek.
- `tmp/` dipakai untuk berkas sementara.

## Perintah indeks buku

Jalankan dari root proyek menggunakan PowerShell.

```powershell
.\scripts\buku.ps1 status
.\scripts\buku.ps1 search 'berpikir komputasional' -Grade VII
.\scripts\buku.ps1 page -Book informatika_vii_siswa -Page 21
```

Baca `dokumentasi/PANDUAN_INDEKS_BUKU.md` sebelum menambah atau mengganti sumber PDF.
