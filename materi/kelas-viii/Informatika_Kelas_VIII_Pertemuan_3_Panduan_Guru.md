# 📋 Panduan Guru Informatika VIII — Pertemuan 3

**Materi —** Visualisasi Data, Bab I Analisis Data  
**Rancangan waktu —** 2 JP / 80 menit  
**Berkas siswa —** [Modul](Informatika_Kelas_VIII_Pertemuan_3_Modul_Aktif.md) · [LKPD](../../tugas/kelas-viii/Informatika_Kelas_VIII_Pertemuan_3_LKPD_Siswa.md) · [HTML Interaktif](../../interaktif/kelas-viii/Informatika_Kelas_VIII_Pertemuan_3_Interaktif.html)

## Sumber dan asumsi

Materi konsep mengikuti *Informatika untuk SMP/MTs Kelas VIII*, Buku Siswa Edisi Revisi, Bab I **B. Visualisasi Data**, hlm. 22–29, termasuk aktivitas AD-K8-03. Buku membahas bentuk grafik kolom/batang/garis/lingkaran/area, label, legenda, pemilihan jenis grafik, penyuntingan skala, dan bahaya tampilan yang menyesatkan. **Semua data peminjaman buku dibuat untuk latihan** dan tidak dikutip sebagai data buku. Aktivitas pembuatan grafik merupakan adaptasi dari arah aktivitas spreadsheet buku.

Dasar pedagogi ialah `AGENTS.md`, `../pedagogi/AI_LEARNING_AGENT_FRAMEWORK.md`, catatan penelitian self-testing pada proyek, skill `desain-pembelajaran-smp`, dan `desain-web-pembelajaran-interaktif`. Pertemuan 1 membahas sort, filter, VLOOKUP/HLOOKUP. Pertemuan 2 membahas MATCH, INDEX, CHOOSE, INDEX + MATCH. Rancangan **1 JP = 40 menit** diambil dari paket sebelumnya. Periksa kembali durasi nyata dan ketersediaan perangkat sekolah. Tujuan di sini adalah **tujuan kerja pertemuan**, bukan nomor CP/ATP resmi.

## Tujuan dan bukti keberhasilan

| Tujuan | Bukti | Kriteria |
| --- | --- | --- |
| T1 Memilih grafik berdasarkan pertanyaan | LKPD misi 1–3, kuis 1–3 | Memilih kolom untuk kategori, garis untuk waktu, lingkaran untuk komposisi dengan alasan |
| T2 Menyajikan tabel menjadi grafik | Produk grafik dari Tabel A | Judul, kategori, satuan, nilai dan sumbu yang tepat, sesuai tabel |
| T3 Menafsirkan skala secara kritis | LKPD misi 4, diskusi, kuis 4, tiket keluar | Menghitung selisih **7** dengan benar dan menjelaskan dampak sumbu terpotong |

**Tanda pemahaman awal:** 4 dari 5 misi benar **dan** alasan kritis skala benar. Nilai kuis dipakai sebagai dasar umpan balik, bukan satu-satunya ukuran.

## Persiapan dan pelaksanaan 80 menit

Siapkan proyektor bila tersedia, web HTML yang disalin ke perangkat, kartu nama grafik, LKPD dan kertas berpetak. Bila menggunakan spreadsheet, guru dapat mencoba menu **Insert/Sisipkan → Chart** dahulu karena posisi menu berbeda antar aplikasi. Web berjalan **tanpa internet** dengan peramban modern dan tidak memerlukan akun. Alternatif tanpa perangkat berupa tabel tercetak dan gambar berskala di papan/kertas.

| Tahap | Menit | Tindakan guru | Bukti siswa |
| --- | ---: | --- | --- |
| Tiket masuk dari pertemuan 1–2 | 8 | Minta jawaban tertutup, beri kesempatan pemeriksaan bersama | Tiga jawaban prasyarat |
| Peta konsep dan prediksi | 10 | Hubungkan jenis pertanyaan ke jenis grafik | Alasan memilih grafik |
| Materi dan brain dump | 17 | Peragakan tiga tabel, pembuatan grafik, ingat tertutup 2 menit dan koreksi | Rekonstruksi konsep |
| Lima misi LKPD dan diskusi | 24 | 15 menit misi, 6 menit debat skala, 3 menit koreksi | Grafik, hasil hitung, argumen |
| Kuis formatif tanpa catatan | 11 | Minta prediksi skor dulu, kumpulkan jawaban/alasan | Lima jawaban campuran |
| Tiket keluar dan refleksi | 6 | Tanyakan tiga soal lalu minta warna dan bukti | Jawaban dan refleksi |
| Umpan balik dan tindak lanjut | 4 | Bahas jawaban, perbaiki satu miskonsepsi, beri latihan ulang | Koreksi terarah |
| **Total** | **80** | | |

## Kunci tiket masuk

1. **Sort** mengurutkan data. **Filter** menampilkan hanya baris yang memenuhi syarat, dengan data lain tetap ada dalam sumber.
2. **3**. `MATCH` mengembalikan posisi ketiga **di dalam rentang A2:A5**, bukan nomor baris lembar kerja (BIN ada pada baris 4).
3. `MATCH` mencari posisi relatif berdasarkan kode dan `INDEX` mengambil informasi pada posisi terkait.

## Kunci LKPD dan alasan

| Misi | Jawaban acuan dan pembahasan |
| --- | --- |
| **1** | **Kolom** (atau batang). Kategori adalah nama kelas. Tertinggi **VIII D = 35**. Selisih VIII D dan VIII A **35 − 28 = 7 buku**. Grafik produk diberi judul, label dan sumbu 0. |
| **2** | **Garis** untuk urutan pekan. Dari pekan 2 **16** ke pekan 3 **14** turun **2 buku**. Label waktu harus berurutan. |
| **3** | **Lingkaran** karena bagian dari **40**. Cerita `18/40 × 100 = 45%`, sains `12/40 × 100 = 30%`. Sejarah **15%**, seni **10%**. Total **100%**. |
| **4** | Selisih tetap **7 buku**. Pada sumbu 25–40, tinggi bagian yang tampak dari 28 ialah 3, sedangkan dari 35 ialah 10, sehingga perbedaan visual tampak **10/3 ≈ 3,33 kali**, padahal banyak peminjaman asli 35/28 = **1,25 kali**. Untuk perbandingan panjang kolom pilih **sumbu 0**. |
| **5** | `MATCH("BIN",A2:A5,0)` menghasilkan **3**, kemudian `INDEX(B2:B5,3)` menghasilkan **Bahasa Indonesia**. Kode BIN berada pada baris lembar kerja 4 tetapi posisi relatifnya 3. |

**Jawaban diskusi:** Tidak setuju. Banyak buku VIII D adalah `35/28 = 1,25 kali` jumlah VIII A. Usulan poster, “VIII D meminjam **7 buku lebih banyak** dibanding VIII A” atau “Peminjaman VIII D **25% lebih banyak** daripada VIII A.” Angka 3,33 kali hanya membandingkan tinggi **bagian yang terlihat** jika sumbu dipotong di 25. Gunakan perhitungan untuk mengoreksi klaim, tanpa mempermalukan penulis poster.

## Kunci kuis formatif dan umpan balik

| No. | Kunci | Umpan balik yang diberikan sesudah jawaban |
| --- | --- | --- |
| 1 | **A — kolom** | Kategori kelas ingin dibandingkan menurut tinggi kolom. |
| 2 | **B — garis** | Data pekan memiliki urutan waktu. Garis memperlihatkan tren naik-turun. |
| 3 | **B — 30%** | `12 ÷ 40 × 100% = 30%`. Irisan adalah bagian dari total yang sama. |
| 4 | **A — tetap 7** | Perubahan skala hanya mengubah kesan visual, bukan angka aslinya. |
| 5 | **B — 3** | MATCH mengembalikan posisi relatif ketiga. Ini ulasan pertemuan 2. |

**Penskoran yang disarankan:** 1 poin jawaban tepat dan 1 poin alasan benar per soal, **maksimal 10 poin**. Untuk kuis HTML, sistem menghitung **5 jawaban pilihan** dan menampilkan umpan balik per nomor sesudah dikirim. **Guru memeriksa kualitas alasan lisan/tulisan** secara terpisah. Ajak siswa membandingkan perkiraan skor 0–5 dengan skor aktual 0–5 untuk kalibrasi.

## Kunci tiket keluar

1. **Garis**, karena data pekan berurutan dan yang dicari ialah tren.
2. Sumbu nilai harus diberi **label/satuan** dan diperiksa titik awalnya, terutama **nol untuk kolom/batang**.
3. `12/40 × 100 = 30%`.

## Rubrik grafik produk (0–8)

| Aspek | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Kecocokan bentuk | Bentuk tidak sesuai | Sesuai tetapi alasan belum jelas | Kolom/batang dan alasan tepat |
| Ketepatan nilai | Ada banyak nilai salah | Ada satu kesalahan kecil | Semua 28, 32, 30, 35 sesuai tabel |
| Judul dan label | Tidak jelas | Hanya satu jenis label | Judul, label kelas, satuan nilai jelas |
| Skala dan keterbacaan | Skala keliru | Skala terbaca tetapi belum rapi | Sumbu 0, proporsi dan tanda nilai tepat |

## Antisipasi miskonsepsi dan tindak lanjut

- **Semua data bisa digambar lingkaran.** Tanyakan “apakah empat angka ini bagian dari **satu total** yang sama?” Jika menunjukkan urutan waktu, minta membaca tren dengan garis.
- **Grafik tinggi berarti angkanya berkali-kali lipat.** Minta siswa membaca label angka, menghitung selisih dan rasio, kemudian membandingkan sumbu 0 dengan sumbu 25.
- **Lingkaran boleh lebih dari 100%.** Minta siswa menjumlahkan nilai, lalu menghitung persen terhadap total yang benar.
- **Grafik sudah cukup tanpa label.** Minta siswa lain menerangkan grafik tanpa membaca tabel asal. Lengkapi judul, satuan, dan legenda jika ada beberapa seri.

**Remedial:** Mulai dari dua kategori, gambar dua kolom dari nol dan bandingkan dengan tabel. Beri satu kasus pekan dan satu kasus persentase. **Pengayaan:** Minta siswa menyunting grafik yang menyesatkan lalu menguraikan perubahan persepsi dan angka. **Pengulangan berjarak:** Hari ke-3 pilih grafik untuk kasus baru, hari ke-7 baca satu grafik dengan sumbu terpotong, hari ke-14 gabungkan pemilihan grafik dan `MATCH` untuk mencari data. Pertahankan sekitar **20–30% butir ulasan** saat set latihan campuran berikutnya.
