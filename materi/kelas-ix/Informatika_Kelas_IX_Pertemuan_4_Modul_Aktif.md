# Struktur Data Graph — Modul Belajar Aktif Informatika SMP Kelas IX

**Pertemuan 4 · Bab I Berpikir Komputasional dalam Analisis Data · Usulan 2 JP (80 menit)**

Bayangkan kamu hendak berjalan dari gerbang ke laboratorium. Bagaimana menunjukkan jalan yang tersedia agar temanmu bisa memeriksa rute pilihanmu?

**Target belajarmu**

1. Menjelaskan makna simpul dan ruas dalam sebuah model.
2. Membaca arah panah dan memeriksa apakah sebuah urutan langkah dapat dilakukan.
3. Menggambar model graph yang sesuai dengan aturan dan menjelaskan satu keputusan pada modelmu.

**Alat** — buku tulis dan pensil. Jika memakai perangkat, buka [Jelajah Graph](../../interaktif/kelas-ix/Informatika_IX_Pertemuan_4_Konsep_Graph_Interaktif.html) di peramban. Catat jawaban di buku atau di LKPD web.

## 1. 🏁 Tiket masuk

Tutup catatan selama 3 menit. Jawab dengan kalimat sendiri. Setelah selesai, cocokkan melalui menu **Kenali graph** atau penjelasan guru.

1. **Flashback Pertemuan 2** — Apa ciri simpul daun pada sebuah tree?
2. **Ulasan Pertemuan 3** — Dalam pohon folder, A terhubung ke B dan B terhubung ke C. Bagaimana kamu menuliskan jalur dari A ke C?

## 2. 🗺️ Peta konsep dan contoh

```text
GRAPH memodelkan objek atau keadaan beserta hubungannya
├── SIMPUL mewakili objek atau keadaan
│   ├── Tempat pada jaringan sekolah
│   └── Jenis binatang pada Gedung Ajaib
├── RUAS menghubungkan dua simpul
│   ├── Tanpa panah → jalan yang bisa dilalui dua arah
│   └── Dengan panah → perubahan dari keadaan asal ke keadaan tujuan
└── JALUR mengikuti ruas yang tersedia dengan memperhatikan arahnya

TREE adalah bentuk khusus graph yang terhubung dan tanpa putaran.
Pada tree folder, akar dan hubungan induk–anak memperlihatkan hierarki.
```

| Situasi | Simpul | Ruas dan cara membacanya |
| --- | --- | --- |
| Jaringan sekolah | Gerbang dan Kelas | **Gerbang–Kelas** berarti ada jalan langsung yang dapat dilalui kedua arah. |
| Jaringan akun | Bima dan Hasan | **Bima → Hasan** berarti Bima mengikuti Hasan. Untuk menyatakan saling mengikuti, tambahkan **Hasan → Bima**. |
| Gedung Ajaib | Kucing dan Semut | **Kucing → Semut**, dengan label **D**, berarti Kamar D dapat melakukan perubahan itu. |

Kedekatan titik pada gambar tidak membuktikan adanya jalan. Periksa garis yang menghubungkan kedua titik. Jika ada panah, mulai dari pangkal dan ikuti ke ujungnya.

**Coba ubah model.** Gambar A–B dan B–C. Prediksi apa yang terjadi jika kamu menambah C–A, kemudian gambar ruasnya. Bisakah kamu berangkat dari A, melewati B dan C, lalu kembali ke A? Di web, gunakan tombol **Tambahkan ruas C–A**.

## 3. 🧠 Baca, tutup, ingat, periksa

Baca kembali peta konsep dan contoh. Lalu tutup halaman atau pilih **Sembunyikan materi** pada web. Selama 2 menit, tulis arti simpul dan ruas, lalu buat satu contoh panah dan jelaskan maknanya. Wajar jika butuh waktu untuk mengingat. Setelah mencoba, buka penjelasan, tandai bagian yang terlewat, dan perbaiki satu kalimat atau gambar.

## 4. 🔀 Bangun model dan kerjakan latihan campuran

**A. Graph sekolah.** Gunakan enam tempat fiktif. G adalah Gerbang, K adalah Kelas, P adalah Perpustakaan, C adalah Kantin, L adalah Laboratorium, dan O adalah Lapangan. Gambar simpulnya dan tambahkan delapan jalan dua arah berikut.

```text
G–K   G–P   K–P   K–C   P–L   C–L   C–O   L–O
```

Prediksi apakah G dan L punya jalan langsung. Buktikan dengan daftar ruas, lalu tulis satu jalur dari G ke L. Geser posisi dua simpul di gambarmu atau pilih **Ubah tata letak** di web. Periksa apakah daftar jalan berubah.

**B. Gedung Ajaib.** Gunakan potongan aturan berikut untuk membuat Kucing berubah menjadi Kelinci. Gambar dulu tiga panah yang akan kamu ikuti dan beri label kamar. Kemudian uji secara berurutan. Jika buntu, kembali satu langkah dan jelaskan perubahan pilihanmu.

| Kamar | Aturan yang dipakai pada contoh kertas |
| --- | --- |
| D | Kucing → Semut |
| E | Burung → Kelinci |
| G | Semut → Burung atau Kucing → Kodok |

Model kertas memakai empat aturan pada tabel. Menu **Gedung Ajaib** menyediakan daftar lengkap dari buku. Pada contoh kertas, prediksi apa yang terjadi jika Kucing memilih aturan G lebih dahulu.

**Latihan mandiri.** Perkirakan berapa dari lima soal yang bisa kamu jawab tepat tanpa catatan. Sebelum menjawab tiap soal, tulis petunjuk yang akan kamu periksa, misalnya ada-tidaknya anak, daftar jalan, atau arah panah. Setelah mencoba, periksa dengan pembahasan guru.

1. Pada graph sekolah, bolehkah kamu menambahkan ruas G–L karena kedua simpul kebetulan tampak dekat? Jelaskan.
2. **Flashback Pertemuan 2.** Folder Kelas berisi folder IPA dan file Jadwal.pdf. Folder IPA berisi file Laporan.pdf. Sebutkan dua simpul daun dan ciri yang kamu periksa.
3. Kamar E dapat mengubah Burung menjadi Kelinci. Dapatkah Kelinci memakai panah yang sama untuk kembali menjadi Burung? Jelaskan.
4. Untuk menyatakan Rani dan Dani saling mengikuti, ada satu panah **Rani → Dani**. Apa yang perlu kamu tambahkan?
5. Dalam graph sekolah, dua teman mengusulkan G–P–L dan G–K–L. Rute mana yang cocok dengan daftar? Sebutkan bukti untuk setiap rute.

## 5. 🚦 Tiket keluar dan refleksi

Jawab tanpa catatan. Bandingkan dengan jawaban acuan setelah mencoba.

1. Pada graph halte bus, apa contoh simpul dan ruas?
2. Jika bus hanya boleh bergerak dari halte B ke C pada ruas tersebut, bagaimana kamu menggambarnya?

Pilih satu pernyataan. Catat bukti dari model atau jawabanmu dan satu langkah yang akan kamu lakukan.

- 🟢 **Hijau** — Saya bisa menjelaskan simpul, ruas, dan arah kepada teman tanpa catatan. Uji diri lagi dengan contoh lain.
- 🟡 **Kuning** — Saya bisa menjelaskan sebagian. Pilih satu jawaban yang perlu diperbaiki dan coba kembali.
- 🔴 **Merah** — Saya masih kesulitan membedakan bagian model. Gambar dua simpul dan jelaskan satu ruas bersama guru atau teman.

Bandingkan perkiraan jawaban benar dengan hasil latihanmu. Tulis satu hal yang ternyata lebih mudah atau lebih sulit dari perkiraanmu.

## 6. 🔑 Cek jawaban

Di web, gunakan pembahasan setelah mencoba latihan pada layar. Untuk soal di modul ini, mintalah pembahasan dari guru setelah selesai. Kemudian perbaiki satu jawaban dan tulis apa yang membuat jawaban barumu lebih tepat.

**Sumber** — *Informatika untuk SMP/MTs Kelas IX (Edisi Revisi, 2025)*, Buku Siswa, PDF hlm. 31–32 dan 34–35. Nama tempat dan jaringan sekolah pada latihan dikembangkan untuk modul ini.
