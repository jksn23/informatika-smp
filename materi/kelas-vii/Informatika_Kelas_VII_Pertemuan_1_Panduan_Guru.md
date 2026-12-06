# Panduan Guru — Informatika Kelas VII, Pertemuan 1

**Topik:** Algoritma · **Alokasi:** 2 JP · **Aktivitas acuan:** VII-BK-01-U, Gelang Warna-Warni dan VII-BK-02-U, Pengembangan Soal Gelang Warna-Warni

**Sumber primer:** Buku Siswa Informatika Kelas VII (PDF `BS_INFORMATIKA_VII.pdf`, **halaman PDF 20–23**, bagian A. Berpikir Komputasional dan 1.a Algoritma) dan Panduan Guru Informatika Kelas VII (PDF `Panduan BG_INFORMATIKA_VII.pdf`, **halaman PDF 75–77**, topik Algoritma). Buku Guru menyebut alokasi 2 JP. Rancangan di bawah **mengasumsikan 1 JP = 40 menit (total 80 menit)**. Sesuaikan dengan ketentuan sekolah. Istilah dan pemetaan tujuan di bawah merupakan tujuan operasional untuk pertemuan ini, bukan nomor CP/ATP resmi.

## Hasil belajar yang diamati

Tujuan Pembelajaran pada Buku Guru: setelah pembelajaran, peserta didik mampu menerapkan berpikir komputasional dalam menyelesaikan persoalan yang berkaitan dengan algoritma untuk himpunan data berstruktur sederhana dengan volume kecil. Indikatornya: peserta didik mampu menyelesaikan persoalan komputasi terkait algoritma dan memberikan argumentasi terkait solusinya.

| Tujuan operasional | Bukti belajar | Pemeriksaan |
|---|---|---|
| Siswa menjelaskan apa itu algoritma dengan bahasa sendiri | Tiket keluar 1, latihan 1 | Menyebut langkah-langkah terstruktur, bukan sekadar tujuan |
| Siswa menuliskan langkah terurut beserta syaratnya | LKPD 2–3, latihan 2–3 | Urutan logis; syarat dinyatakan jelas |
| Siswa menilai efisien dan efektif suatu cara kerja | Latihan 4–5, tiket keluar 2–3 | Membedakan "berlebihan" dan "tidak mencapai tujuan" |

## Alur pembelajaran 80 menit (contoh)

| Durasi | Kegiatan guru dan siswa | Tanda bukti |
|---|---|---|
| 0–5 menit | Tiket masuk pengetahuan prasyarat (urutan kegiatan pagi, kaos kaki–sepatu) | Dua jawaban awal |
| 5–20 menit | Pemantik biskuit, empat fondasi berpikir komputasional, definisi algoritma, efisien vs efektif | Siswa menjelaskan beda efisien dan efektif |
| 20–25 menit | Baca–tutup–ingat selama dua menit, kemudian cek sendiri | Catatan *brain dump* |
| 25–50 menit | LKPD gelang warna-warni secara mandiri/pasangan, lalu uji dengan HTML atau manik kertas | Prediksi, urutan warna, argumentasi syarat |
| 50–70 menit | Lima latihan teracak, diskusi umpan balik | Jawaban dan alasan |
| 70–80 menit | Tiga tiket keluar, refleksi hijau/kuning/merah berdasarkan bukti, tindak lanjut | Hasil dan rencana belajar |

### Cara memakai web interaktif

1. Buka `Informatika_Kelas_VII_Pertemuan_1_Interaktif.html` di peramban, tanpa server atau internet.
2. Minta siswa menjawab pemantik, mencoba "Bangun rumah dengan urutanmu!", lalu mengerjakan **Tantangan gelang warna-warni**.
3. Pada tantangan gelang, minta siswa **menuliskan prediksi jumlah manik maksimum dan alasannya sebelum** menyusun gelang. Stok pada halaman: Kuning 5, Merah 2, Biru 1; aturan: tetangga harus berbeda warna, gelang tertutup, dan sebanyak mungkin manik dipakai.
4. Gunakan **Kuis kilat** di halaman yang sama untuk memeriksa pemahaman. Pembahasan tampil setelah siswa menjawab.
5. Siswa mengisi prediksi skor sebelum mengerjakan pemeriksaan kuis. Mereka membandingkan prediksi dengan hasil sebenarnya lalu memilih refleksi dengan menyebut bukti.

Jika perangkat belum tersedia, gunakan **manik-manik asli, kancing warna, atau lingkaran kertas berwarna** dan tali. Semua konsep, latihan, dan jawaban dapat diperiksa secara *unplugged*.

## Kunci guru dan penjelasan

### Data acuan Buku Guru

Aktivitas VII-BK-01-U (individu, meronce gelang dengan manik-manik atau menggambar gelang pada kertas):

- Ada empat warna manik dengan jumlah 5, 3, 7, dan 2 (total 17 manik).
- Syarat: manik berwarna sama tidak boleh dirangkai bersebelahan.
- **Jebakan umum:** siswa terburu-buru menjawab dengan menjumlahkan semua manik, 5 + 3 + 7 + 2 = 17.
- Setelah dirangkai, **2 manik kuning tersisa dan tidak dapat digunakan** karena tidak ada lagi tempat yang memenuhi syarat.

Aktivitas VII-BK-02-U (kelompok 2 orang): peserta didik mengevaluasi hasil aktivitas sebelumnya, mengemukakan jawaban dan langkah menyelesaikan soal, lalu berdiskusi. Latihan bernalar kritis.

### Kunci LKPD gelang (data halaman interaktif)

Stok: Kuning 5, Merah 2, Biru 1 (total 8). Aturan: tetangga berbeda warna, gelang tertutup.

- **Maksimum 6 manik.** Dalam gelang tertutup, satu warna hanya bisa dipisahkan oleh manik warna lain; paling banyak **3 manik kuning** bisa dipisahkan, sehingga 2 kuning tersisa.
- Contoh urutan benar: **K – M – K – B – K – M** (M terakhir bertetangga dengan K pertama, berbeda warna).
- **Coba perubahan** (tambah 1 merah → Kuning 5, Merah 3, Biru 1): maksimum **8 manik**, contoh **K – M – K – M – K – B – K – M**. Manik kuning yang bisa dipakai bertambah dari 3 menjadi 4 karena manik bukan kuning bertambah dari 3 menjadi 4.

### Kunci soal dan refleksi

**Tiket masuk:** (1) Jawaban beragam; yang dinilai urutan langkah yang masuk akal. (2) Sepatu tidak bisa dipakai dengan benar sebelum kaos kaki; urutan yang salah mengubah hasil.

**Latihan 1–5:** (1) "Pergi ke sekolah" bukan algoritma yang baik karena hanya menyebut tujuan, bukan langkah yang jelas dan terurut. (2) Urutan keliru: gelas harus diambil dulu; urutan benar: ambil gelas → masukkan kantong teh → tuang air panas. (3) Dinilai dari keterurutan langkah dan kejelasan syarat, misalnya kartu anggota sebagai syarat meminjam. (4) Tidak efisien karena mesin pabrik berlebihan untuk 5 biskuit; tidak efektif karena bisa saja tidak ada biskuit yang dihasilkan (adonan menempel pada mesin). (5) Syarat membatasi penempatan: setiap kuning butuh tetangga bukan kuning; dengan 3 manik bukan kuning, paling banyak 3 kuning yang bisa dipisahkan dalam gelang tertutup.

**Tiket keluar:** (1) Langkah-langkah terstruktur untuk melakukan suatu pekerjaan. (2) Jawaban beragam sesuai algoritma yang ditulis siswa. (3) Hasil tiap langkah menjadi dasar langkah berikutnya; urutan yang salah mengubah atau merusak hasil.

**Kuis web:** Pilihan dan pembahasan tampil **sesudah** semua soal dijawab. Kuis itu latihan mandiri dengan umpan balik segera. Jika dibutuhkan tes sumatif tertutup, guru menyiapkan lembar soal lain dan menyimpan kuncinya terpisah.

### Panduan rubrik singkat untuk LKPD

| Kriteria | 2 — Tepat dan beralasan | 1 — Sebagian | 0 — Belum terlihat |
|---|---|---|---|
| Menulis urutan langkah | Urutan lengkap dan logis | Ada langkah terlewat/tertukar | Urutan belum runtut |
| Mematuhi syarat | Semua pasangan tetangga berbeda warna | Ada 1 pasangan melanggar | Syarat belum dipahami |
| Menjelaskan batasan | Menjelaskan mengapa 2 kuning tersisa | Menyebut hasil tanpa alasan | Alasan belum sesuai |

**Skor maks. 6**, dipakai sebagai umpan balik formatif. Jawaban alternatif dengan penalaran yang setara dapat diberi kredit penuh.

## Miskonsepsi dan dukungan

- **"Algoritma = tujuan."** Tanyakan langkah apa saja yang dilakukan, bukan apa tujuannya. Minta siswa menuliskan langkahnya satu per satu.
- **"Menjumlah semua bahan = jawaban."** Tunjukkan kasus gelang: 17 manik tersedia, tetapi syarat membatasi hasil. Minta siswa memeriksa syarat sebelum menghitung.
- **"Efisien dan efektif itu sama."** Bedakan dengan contoh biskuit: mesin pabrik untuk 5 biskuit boros (tidak efisien) dan bisa gagal menghasilkan biskuit (tidak efektif).
- **"Urutan tidak penting selama semua langkah dilakukan."** Gunakan contoh kaos kaki–sepatu dan air panas–gelas: urutan yang salah mengubah hasil.

**Diferensiasi:** Untuk siswa yang memerlukan dukungan, mulai dari algoritma 3 langkah yang sangat dikenal (misalnya memakai seragam), gunakan kartu langkah yang bisa diurutkan di meja. Untuk pengayaan, gunakan modifikasi soal dari Buku Guru: ubah syarat gelang (misalnya merah dan kuning juga tidak boleh bersebelahan), atau minta siswa menebak pola dan syarat dari rangkaian contoh Kiki (2 merah, 3 hijau, 5 kuning, 3 biru; rangkaian K M H K M H K H K B B B) — pada contoh itu syarat untuk merah, hijau, dan kuning berbeda dengan syarat untuk biru.

**Pengulangan berjarak:** Setelah 3 hari, minta siswa menulis algoritma 3 langkah tanpa catatan. Setelah 7 hari, minta siswa menjelaskan beda efisien dan efektif dengan contoh baru. Setelah 14 hari, minta siswa menggabungkan algoritma dan syarat dalam tantangan baru. Jadwal ini adalah usulan yang bisa disesuaikan dengan pembelajaran nyata.

**Pemeriksaan awal guru:** Ini pertemuan pertama Bab I, jadi jangan memakai pertanyaan pengulangan dari materi Informatika sebelumnya. Tiket masuk memakai pengetahuan prasyarat sehari-hari. Pastikan aktivitas gelang benar-benar dilaksanakan sebelum memakai pertanyaan pengulangan algoritma pada pertemuan berikutnya.
