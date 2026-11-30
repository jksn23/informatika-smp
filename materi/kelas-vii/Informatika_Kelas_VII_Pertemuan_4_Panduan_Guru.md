# Panduan Guru — Informatika Kelas VII, Pertemuan 4

**Topik:** Representasi Data (Biner) · **Alokasi:** 2 JP · **Aktivitas acuan:** VII-BK-05-U, Peminjaman Ruang

**Sumber primer:** Buku Siswa Informatika Kelas VII (PDF `BS_INFORMATIKA_VII.pdf`, **halaman PDF 26**) dan Panduan Guru Informatika Kelas VII (PDF `Panduan BG_INFORMATIKA_VII.pdf`, **halaman PDF 81–83**). Buku Guru menyebut alokasi 2 JP. Rancangan di bawah **mengasumsikan 1 JP = 40 menit (total 80 menit)**. Sesuaikan dengan ketentuan sekolah. Istilah dan pemetaan tujuan di bawah merupakan tujuan operasional untuk pertemuan ini, bukan nomor CP/ATP resmi.

## Hasil belajar yang diamati

| Tujuan operasional | Bukti belajar | Pemeriksaan |
|---|---|---|
| Siswa menjelaskan hubungan dua keadaan dengan `0/1` | Jawaban tiket keluar 1, soal latihan 1 dan 5 | Tepat menyebut arti kode **sesuai aturan** |
| Siswa membandingkan bit menurut posisi A–L | LKPD 2–3 dan latihan 2–3 | Tiap pasangan mengacu ruang yang sama |
| Siswa menentukan ruang kosong pada dua hari dan alasannya | Prediksi LKPD, alasan LKPD 4–5, simulasi dan tiket keluar 2 | Menemukan pasangan `(0,0)` dan memahami OR |

## Alur pembelajaran 80 menit (contoh)

| Durasi | Kegiatan guru dan siswa | Tanda bukti |
|---|---|---|
| 0–5 menit | Tiket masuk tanpa catatan, ingat fungsi daftar dan arti urutan | Dua jawaban awal |
| 5–20 menit | Pemantik dua keadaan, peta konsep, contoh satu bit dan tabel OR | Siswa menjelaskan `0 OR 0` |
| 20–25 menit | Baca–tutup–ingat selama dua menit, kemudian cek sendiri | Catatan *brain dump* |
| 25–50 menit | LKPD kasus 12 ruang secara mandiri/pasangan, lalu uji perubahan dengan HTML atau kartu kertas | Prediksi, tabel OR, argumentasi |
| 50–70 menit | Lima latihan teracak (4 materi sekarang, 1 pengulangan daftar), diskusi umpan balik | Jawaban dan alasan |
| 70–80 menit | Tiga tiket keluar, refleksi hijau/kuning/merah berdasarkan bukti, tindak lanjut | Hasil dan rencana belajar |

### Cara memakai web interaktif

1. Buka `Informatika_Kelas_VII_Pertemuan_4_Interaktif.html` di peramban, tanpa server atau internet.
2. Minta siswa menjawab tiket masuk, memahami aturan kode, lalu mengisi *brain dump*.
3. Pada **Laboratorium 12 Ruang**, minta siswa **memperkirakan jumlah ruang kosong dan menulis alasan** sebelum menekan **Periksa prediksi**. Angka OR per ruang dan pembahasannya akan muncul setelah percobaan.
4. Gunakan **Ubah data** (tekan angka Senin/Selasa per ruang), **Data buku**, dan **Skenario latihan** untuk membandingkan kasus. Data latihan merupakan contoh buatan untuk eksplorasi, bukan klaim data dari buku.
5. Siswa mengisi prediksi skor sebelum mengerjakan pemeriksaan kuis. Mereka membandingkan prediksi dengan hasil sebenarnya lalu memilih refleksi dengan menyebut bukti.

Jika perangkat belum tersedia, gunakan **tabel 12 ruang di modul cetak**, pensil dua warna, dan pasangan kartu `0` dan `1`. Semua konsep, latihan, dan jawaban dapat diperiksa secara *unplugged*.

## Kunci guru dan penjelasan

### Data acuan Buku Guru

| Ruang | A | B | C | D | E | F | G | H | I | J | K | L |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Senin | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 0 |
| Selasa | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| OR | **1** | **0** | **1** | **1** | **0** | **1** | **0** | **0** | **1** | **1** | **1** | **1** |

**Senin:** `101001001010`  
**Selasa:** `100100000111`  
**OR:** `101101001111`  
**Jawaban:** **4 ruang**, yaitu **B, E, G, H**. Hanya empat ruang tersebut memiliki dua angka `0` pada posisi yang sama. Jika E pada Selasa berubah menjadi `1`, hasilnya tinggal **3 ruang** (B, G, H).

### Kunci soal dan refleksi

**Tiket masuk:** Daftar mengelompokkan item agar mudah diproses, sedangkan pada daftar giliran urutan menentukan posisi siapa yang maju. Hubungannya dengan biner ialah posisi A–L menjadi pengenal tetap.

**Latihan 1–5:** (1) B yang dipinjam karena `010` hanya punya bit tengah `1`. (2) C kosong di kedua hari karena pasangan `(0,0)`; A `(1,0)` dan B `(0,1)`. (3) Urutan daftar presentasi menentukan giliran, sama seperti urutan deret biner menentukan ruang yang dibaca. (4) `1 OR 1 = 1`, OR berarti setidaknya satu kondisi benar, bukan menghitung peminjaman. (5) Pertanyaan (a) karena jawabannya ya/tidak, sedangkan (b) membutuhkan banyak kategori.

**Tiket keluar:** (1) `0` berarti tidak dipinjam. (2) OR menghasilkan `0` hanya untuk pasangan `0,0`. (3) Posisi harus konsisten supaya setiap pasangan bit mengacu pada ruang yang sama.

**Kuis web:** Pilihan dan pembahasan tampil **sesudah** semua soal dijawab. Kuis itu latihan mandiri dengan umpan balik segera. Jika dibutuhkan tes sumatif tertutup, guru menyiapkan lembar soal lain dan menyimpan kuncinya terpisah.

### Panduan rubrik singkat untuk LKPD

| Kriteria | 2 — Tepat dan beralasan | 1 — Sebagian | 0 — Belum terlihat |
|---|---|---|---|
| Membaca pasangan bit | Semua posisi A–L sesuai | Ada 1–2 posisi keliru | Belum memasangkan dengan benar |
| Menghitung hasil | Menemukan B, E, G, H dan jumlah 4 | Jumlah/daftar benar sebagian | Hasil belum sesuai |
| Menjelaskan logika | Menjelaskan alasan `(0,0)` dan OR secara benar | Menyebut aturan tanpa penjelasan cukup | Alasan belum sesuai |

**Skor maks. 6**, dipakai sebagai umpan balik formatif. Jawaban alternatif dengan penalaran yang setara dapat diberi kredit penuh.

## Miskonsepsi dan dukungan

- **“1 OR 1 = 2.”** Tanyakan apakah pertanyaannya “pernah dipinjam?” atau “berapa kali dipinjam?”. Dalam kasus ini OR menjawab *pernah* sehingga hasilnya tetap 1.
- **“Ruang kosong Senin pasti kosong dua hari.”** Tunjukkan ruang D dan J: Senin `0` tetapi Selasa `1`.
- **“Angka 0 selalu berarti salah.”** Ingatkan siswa arti bit bergantung pada definisi yang disepakati.
- **“Urutan angka dapat ditukar.”** Minta siswa menaruh label A–L di atas deret dan menguji akibat pertukaran posisi.

**Diferensiasi:** Untuk siswa yang memerlukan dukungan, mulai dari tiga ruang A–C lalu perbesar ke A–L, gunakan dua warna bersama angka dan kata “dipinjam/kosong”. Untuk pengayaan, ubah satu status dan minta siswa memprediksi perubahan hasil sebelum menyentuh tombol.

**Pengulangan berjarak:** Setelah 3 hari, berikan dua pasangan bit baru untuk aturan OR. Setelah 7 hari, minta siswa menjelaskan arti satu deret tanpa catatan. Setelah 14 hari, gabungkan daftar nama ruang dan kode dua keadaan. Jadwal ini adalah usulan yang bisa disesuaikan dengan pembelajaran nyata.

**Pemeriksaan awal guru:** Pastikan pertemuan daftar (*list*) benar-benar telah dilaksanakan sebelum memakai pertanyaan pengulangan sebagai *retrieval*. Jika belum, ganti dengan pertanyaan pengetahuan awal yang relevan tanpa menyebutnya review.
