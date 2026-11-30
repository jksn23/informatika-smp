# 📝 LKPD Informatika Kelas VIII — Pertemuan 2

**Tema** — Menemukan posisi, memilih nilai, dan menjaga ketepatan pencarian data  
**Nama** — ...................................... **Kelas** — ........ **Tanggal** — ........  
**Pasangan** — ......................................  
**Durasi** — 23 menit (15 menit misi, 5 menit diskusi, 3 menit koreksi)  
**Alat** — Pensil dan kertas. Jika tersedia, gunakan aplikasi lembar kerja.

## Target kerja

Kamu dapat membedakan **posisi** dan **isi sel**, memilih fungsi yang tepat, serta menjelaskan akibat perubahan urutan data. Kumpulkan jawaban **lima misi**, hasil **diskusi**, dan **satu koreksi pribadi**.

## Data yang digunakan

Anggap tabel berikut ditempatkan pada sel `A1:C5`. Baris ke-1 adalah judul. Semua rumus bekerja menggunakan **rentang data `A2:C5`**.

| Nomor baris lembar kerja | A — Kode | B — Nama | C — Kelompok |
| ---: | --- | --- | --- |
| 1 | **Kode** | **Nama** | **Kelompok** |
| 2 | MAT | Matematika | Numerasi |
| 3 | IPA | Ilmu Pengetahuan Alam | Sains |
| 4 | BIN | Bahasa Indonesia | Bahasa |
| 5 | IPS | Ilmu Pengetahuan Sosial | Sosial |

**Penting** — Pada rentang `A2:A5`, posisi pertama dimulai dari `A2`. Gunakan penelusuran cocok persis (`0` pada MATCH dan `FALSE` pada VLOOKUP). Pemisah rumus dapat berupa koma atau titik koma sesuai aplikasi.

## Aturan dan pembagian peran

1. **Tebak hasilnya sebelum mengetik rumus.** Tulis dugaan, fungsi/rumus yang kamu pilih, dan alasan berdasarkan tabel.
2. Pada misi 1–3, siswa A menelusuri data dan siswa B memeriksa. Pada misi 4–5, **tukar peran**.
3. Coba sendiri terlebih dahulu selama satu menit untuk setiap misi, lalu sepakati jawaban pasangan.
4. Jika tidak ada komputer, hitung nomor posisi dari awal rentang dan tunjuk selnya dengan jari atau pensil.

## 🔀 Lima misi campuran — 15 menit

### Misi 1 — Mencari posisi

Petugas perpustakaan ingin mengetahui **urutan kode `BIN`** di dalam `A2:A5`, dihitung mulai dari posisi relatif 1. Gunakan fungsi **MATCH** dengan cocok persis.

**Prediksi hasil** — ....................  
**Rumus** — .....................................................................  
**Alasan posisi itu benar** — ........................................................  
**Apakah angka tersebut sama dengan nomor baris lembar kerja? Mengapa?** — ................

### Misi 2 — Mengambil isi sel

Carilah **nama mata pelajaran** pada **baris relatif ke-4, kolom relatif ke-2** dari rentang `A2:C5` menggunakan **INDEX**.

**Prediksi hasil** — ..........................................................  
**Rumus** — .....................................................................  
**Sel fisik yang dituju** — ....................  
**Bukti dari tabel** — ................................................................

### Misi 3 — Kilas balik pertemuan 1

Temukan **nama lengkap kode `BIN`** dengan fungsi **VLOOKUP** pada rentang `A2:C5` dan pencarian cocok persis.

**Prediksi hasil** — ..........................................................  
**Rumus** — .....................................................................  
**Mengapa fungsi ini cocok dengan tabel tersebut?** — ................................

### Misi 4 — Memilih dari daftar

Jadwal piket ditawarkan dalam urutan **Senin, Selasa, Rabu**. Gunakan **CHOOSE** untuk memilih **pilihan ke-2**.

**Prediksi hasil** — ....................  
**Rumus** — .....................................................................  
**Mengapa pilihan itu diambil?** — ......................................................

### Misi 5 — Dua langkah dalam satu rumus

Temukan **nama lengkap kode `IPA`** tanpa langsung menulis angka posisi pada INDEX. Gunakan **MATCH** untuk mencari posisinya di `A2:A5`, lalu jadikan hasilnya sebagai argumen posisi dalam **INDEX** untuk `B2:B5`.

**Prediksi posisi IPA** — ....................  
**Prediksi nama lengkap** — ........................................................  
**Rumus gabungan** — ...............................................................  
**Tuliskan alur logikanya** — `MATCH` menemukan ........ sehingga `INDEX` mengambil ........ dari rentang ........ .

## 💬 Diskusi investigasi — 5 menit

Kepala sekolah mengurutkan ulang daftar menjadi seperti berikut. **Setiap kode masih dipasangkan dengan nama yang benar.** Anggap tabel baru ini juga berada pada `A1:C5`.

| Nomor baris lembar kerja | A — Kode | B — Nama |
| ---: | --- | --- |
| 1 | **Kode** | **Nama** |
| 2 | IPS | Ilmu Pengetahuan Sosial |
| 3 | MAT | Matematika |
| 4 | IPA | Ilmu Pengetahuan Alam |
| 5 | BIN | Bahasa Indonesia |

**Masalah** — Seorang siswa menyimpan angka posisi `3` karena pada tabel lama BIN ada di posisi ketiga. Ia memakai `=INDEX(B2:B5,3)` untuk mendapatkan nama BIN. Temannya memakai `=INDEX(B2:B5,MATCH("BIN",A2:A5,0))`.

Diskusikan bergantian. Keduanya harus menyebutkan **bukti baris** yang mendukung jawaban.

1. Pada tabel baru, BIN ada di **posisi relatif ke berapa**? ....................................
2. Pada tabel baru, apa hasil `=INDEX(B2:B5,3)`? Mengapa? ....................................
3. Pada tabel baru, apa hasil rumus `INDEX + MATCH` milik temannya? Mengapa? ...........................
4. **Kesimpulan bersama** — Rumus mana yang lebih mudah mengikuti perubahan urutan data ketika kita mencari **berdasarkan kode**? Tulis alasannya, jangan hanya menyebut nama rumus.

........................................................................................................

........................................................................................................

**Aturan diskusi** — Dengarkan alasan teman sampai selesai. Jika tidak setuju, tunjukkan bukti dari tabel. Catat satu ide pasangan yang membuat pemahamanmu berubah.

**Ide yang saya pelajari dari teman** — ............................................................

## ✅ Periksa dan perbaiki — 3 menit

Tutup jawabanmu dahulu. Saat guru menampilkan pembahasan, periksa **kelima misi** dan penalaran diskusimu. Tandai jawaban yang masih perlu diperbaiki.

**Satu jawaban awal yang saya perbaiki** — ......................................................

**Perbaikannya dan alasan** — ................................................................

**Perkiraan misi yang benar sebelum pemeriksaan** — ...... / 5  
**Misi yang benar setelah pemeriksaan** — ...... / 5

### Kriteria keberhasilan

- Saya menuliskan fungsi/rumus dan hasil yang bisa ditelusuri ke tabel.
- Saya membedakan posisi relatif dari nomor baris lembar kerja.
- Saya dapat menjelaskan alasan perubahan hasil ketika baris diurutkan ulang.
- Saya memperbaiki kesalahan setelah melihat bukti atau pembahasan.

**Refleksi singkat** — 🟢 Saya bisa menjelaskan sendiri / 🟡 Perlu mengulang satu langkah / 🔴 Perlu contoh bersama guru.  
**Buktinya** — ....................................................................................
