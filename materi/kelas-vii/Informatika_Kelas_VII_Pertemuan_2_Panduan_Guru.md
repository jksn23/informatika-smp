# Panduan Guru — Informatika Kelas VII, Pertemuan 2

**Topik:** Optimasi Penjadwalan · **Alokasi:** 2 JP · **Aktivitas acuan:** VII-BK-03-U, Mengisi Ember

**Sumber primer:** Buku Siswa Informatika Kelas VII (PDF `BS_INFORMATIKA_VII.pdf`, **halaman PDF 24**, bagian 1.b Optimasi Penjadwalan) dan Panduan Guru Informatika Kelas VII (PDF `Panduan BG_INFORMATIKA_VII.pdf`, **halaman PDF 77–79**, topik Optimasi Penjadwalan). Buku Guru menyebut alokasi 2 JP. Rancangan di bawah **mengasumsikan 1 JP = 40 menit (total 80 menit)**. Sesuaikan dengan ketentuan sekolah. Istilah dan pemetaan tujuan di bawah merupakan tujuan operasional untuk pertemuan ini, bukan nomor CP/ATP resmi.

## Hasil belajar yang diamati

Tujuan Pembelajaran pada Buku Guru: setelah pembelajaran, peserta didik mampu menerapkan berpikir komputasional dalam menyelesaikan persoalan yang berkaitan dengan optimasi penjadwalan untuk himpunan data berstruktur sederhana dengan volume kecil. Indikatornya: peserta didik mampu menyelesaikan persoalan komputasi terkait optimasi (penjadwalan) dan memberikan argumentasi terkait solusinya.

| Tujuan operasional | Bukti belajar | Pemeriksaan |
|---|---|---|
| Siswa menjelaskan optimasi penjadwalan | Tiket keluar 1, latihan 1 | Menyebut urutan, waktu, dan sumber daya |
| Siswa menyusun jadwal tanpa bentrokan | LKPD 2, latihan 2 dan 4 | Tidak ada dua kegiatan yang memakai sumber daya sama pada waktu yang sama |
| Siswa membedakan paralel dan ketergantungan | Latihan 5, tiket keluar 2–3 | Menyebut syarat paralel dan contoh prasyarat |

## Alur pembelajaran 80 menit (contoh)

| Durasi | Kegiatan guru dan siswa | Tanda bukti |
|---|---|---|
| 0–5 menit | Tiket masuk tanpa catatan, ingat algoritma dan jadwal kemarin sore | Dua jawaban awal |
| 5–20 menit | Pemantik jadwal 07.00–12.00, peta konsep, sumber daya terbatas, paralel, ketergantungan | Siswa menjelaskan kapan dua kegiatan bisa paralel |
| 20–25 menit | Baca–tutup–ingat selama dua menit, kemudian cek sendiri | Catatan *brain dump* |
| 25–50 menit | LKPD mengisi ember secara mandiri/pasangan, lalu bandingkan rencana satu keran dan dua keran | Prediksi, tabel jadwal, argumentasi |
| 50–70 menit | Lima latihan teracak (4 materi sekarang, 1 pengulangan algoritma), diskusi umpan balik | Jawaban dan alasan |
| 70–80 menit | Tiga tiket keluar, refleksi hijau/kuning/merah berdasarkan bukti, tindak lanjut | Hasil dan rencana belajar |

### Cara memakai kegiatan tanpa perangkat

Kegiatan ini *unplugged* (tanpa komputer). Gunakan **kertas, pensil, dan kartu kegiatan**:

1. Tulis tiap kegiatan pada kartu terpisah beserta durasinya.
2. Minta siswa menyusun kartu pada garis waktu di meja atau papan tulis.
3. Untuk LKPD ember, gunakan tiga gelas dan dua "keran" (misalnya dua botol air) sebagai peraga, atau cukup tabel waktu pada modul.
4. Jika ada perangkat, siswa dapat menggambar jadwalnya di aplikasi apa pun; isi jadwalnya yang dinilai, bukan aplikasinya.

## Kunci guru dan penjelasan

### Data acuan Buku Guru

Aktivitas VII-BK-03-U: Mengisi Ember (kegiatan *unplugged*):

- Proses pengisian ember terbagi menjadi **tiga tahap yang setiap tahap terdiri atas tiga puluh menit**.
- Mengisi ember 1 dan ember 2 hingga penuh, lalu dilanjutkan dengan ember ke-3, **bukanlah solusi yang optimal**. Kita perlu **memecah pekerjaan menjadi beberapa pekerjaan** dan memilih dengan saksama cara mengatur penugasan agar tercapai optimasi.
- Penjadwalan dipakai dalam Informatika ketika beberapa pekerjaan dapat diselesaikan lebih cepat karena dibagikan ke beberapa CPU: kita memilih CPU mana yang mengerjakan tugas tertentu dan menentukan durasinya. Salah satu algoritma termudah adalah **"first come, first served"** — pekerjaan yang datang terlebih dahulu, dikerjakan terlebih dahulu.
- Soal lengkap aktivitas ini diakses melalui tautan pada Buku Siswa; angka ember pada LKPD modul ini adalah **contoh latihan yang dibuat mengikuti prinsip yang sama**, bukan teks soal buku.

### Kunci LKPD ember (data latihan modul)

Tiga ember @ 30 menit, 2 keran:

- **Waktu tercepat: 60 menit.** Contoh jadwal: 0–30 menit keran 1 mengisi A dan keran 2 mengisi B; 30–60 menit keran 1 mengisi C.
- Cara satu keran (satu per satu) memakan **90 menit**; selisihnya **30 menit**.
- Jika hanya ada 1 keran: **90 menit** (A 0–30, B 30–60, C 60–90).

### Kunci soal dan refleksi

**Tiket masuk:** (1) Algoritma adalah langkah-langkah terstruktur untuk melakukan suatu pekerjaan; contoh jawaban beragam. (2) Jadwal kemarin sore beragam; yang dinilai kesadaran bahwa kegiatan punya waktu masing-masing.

**Latihan 1–5:** (1) Benturan sumber daya: satu proyektor tidak bisa dipakai dua kelompok sekaligus; jadwalkan bergantian atau cari proyektor lain. (2) Bentrokan 13.30–14.00 (buku vs musik) dan 14.00–14.30 (musik vs memasak); perbaikan: susun berurutan tanpa tumpang tindih dengan durasi tetap 60 menit tiap kegiatan, misalnya 13.00–14.00 buku, 14.00–15.00 musik, 15.00–16.00 memasak. (3) Dinilai dari keterurutan langkah dan penjelasan mengapa urutan penting. (4) Contoh benar: 16.00–16.45 PR, 16.45–17.45 basket, 17.45–18.15 makan; jadwal lain yang memenuhi syarat dan tanpa bentrokan juga benar. (5) Ya, paralel, karena membaca tidak memakai kompor; tidak bisa diparalelkan jika memakai sumber daya yang sama atau saling bergantung.

**Tiket keluar:** (1) Menyusun urutan dan waktu kegiatan dengan cara terbaik agar tidak bertabrakan dan selesai tepat waktu. (2) Jika tidak memakai sumber daya yang sama dan tidak saling bergantung. (3) Jawaban beragam, misalnya harus menyiapkan bahan dulu sebelum memasak.

**Kuis web:** Tidak ada halaman interaktif untuk pertemuan ini. Jika guru membutuhkan kuis, gunakan lima soal latihan pada modul sebagai kuis formatif dengan pembahasan setelah siswa mencoba.

### Panduan rubrik singkat untuk LKPD

| Kriteria | 2 — Tepat dan beralasan | 1 — Sebagian | 0 — Belum terlihat |
|---|---|---|---|
| Menyusun jadwal | Tabel lengkap, tanpa bentrokan, 60 menit | Ada bentrokan kecil atau waktu keliru | Jadwal belum runtut |
| Membandingkan rencana | Menjelaskan keunggulan paralel dengan angka | Menyebut paralel tanpa hitungan | Alasan belum sesuai |
| Menjelaskan ketergantungan | Menyebut prasyarat dan akibatnya pada urutan | Menyebut prasyarat saja | Belum membedakan paralel dan bergantung |

**Skor maks. 6**, dipakai sebagai umpan balik formatif. Jawaban alternatif dengan penalaran yang setara dapat diberi kredit penuh.

## Miskonsepsi dan dukungan

- **"Jadwal yang penuh pasti jadwal yang baik."** Tunjukkan jadwal latihan 2: padat tetapi bertabrakan. Jadwal yang baik adalah yang tidak bertabrakan, bukan yang paling penuh.
- **"Semua kegiatan bisa diparalelkan."** Tanyakan apakah kedua kegiatan memakai sumber daya yang sama atau saling bergantung. Contoh: merebus mi tidak bisa dilakukan sebelum air mendidih.
- **"First come, first served selalu paling cepat."** Jelaskan bahwa aturan itu adil (yang datang dulu dilayani dulu), tetapi belum tentu menghasilkan waktu total tercepat — optimasi kadang perlu memecah dan mengatur ulang pekerjaan.
- **"Mengisi satu per satu sampai penuh itu paling rapi, jadi paling cepat."** Hitung bersama: satu keran 90 menit, dua keran 60 menit. Kerapian urutan bukan ukuran kecepatan.

**Diferensiasi:** Untuk siswa yang memerlukan dukungan, mulai dari dua kegiatan dan satu garis waktu, gunakan kartu kegiatan yang bisa digeser di meja. Untuk pengayaan, gunakan modifikasi soal dari Buku Guru: tambahkan jumlah ember dengan kondisi awal yang berbeda (tidak harus kosong), tambahkan jumlah keran, ubah ukuran ember dan durasi pengisian (durasi tiap ember tidak harus sama).

**Pengulangan berjarak:** Setelah 3 hari, minta siswa menyusun jadwal sorenya tanpa catatan. Setelah 7 hari, minta siswa menjelaskan beda paralel dan ketergantungan dengan contoh baru. Setelah 14 hari, gabungkan penjadwalan dan algoritma dalam tantangan baru (misalnya susun jadwal sekaligus tuliskan langkah tiap kegiatan). Jadwal ini adalah usulan yang bisa disesuaikan dengan pembelajaran nyata.

**Pemeriksaan awal guru:** Pastikan pertemuan algoritma benar-benar telah dilaksanakan sebelum memakai pertanyaan pengulangan algoritma sebagai *retrieval*. Jika belum, ganti tiket masuk soal 1 dengan pertanyaan pengetahuan awal tentang urutan kegiatan sehari-hari tanpa menyebutnya review.
