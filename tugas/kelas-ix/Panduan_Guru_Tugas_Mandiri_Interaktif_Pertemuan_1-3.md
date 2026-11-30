# Panduan Guru — Tugas Mandiri Interaktif Informatika Kelas IX

**Tema:** Membuat Struktur Tree dan Membuktikan Penelusuran  
**Cakupan:** Pertemuan 1–3  
**Bentuk:** Proyek mini individu berbasis HTML interaktif (dapat digunakan offline)  
**Alokasi usulan:** 70–80 menit dalam satu sesi atau dua sesi lebih singkat  
**Berkas siswa:** Tugas_Mandiri_Interaktif_Pertemuan_1-3.html

## Tujuan dan bukti belajar

1. **Membuat hierarki data sendiri.** Siswa menyusun minimal dua kategori, tiga berkas, dan tiga tingkat, lalu menjelaskan alasan pengelompokan. Bukti berupa pohon yang dibuat dan alasan tertulis.
2. **Menelusuri struktur tree dengan benar.** Siswa menuliskan jalur dari akar menuju berkas sendiri, kemudian membuktikan jalur serta jam pengisian ruang pada model labirin air. Bukti berupa jalur, waktu, dan penjelasan simultanitas.
3. **Menerapkan pohon keputusan dan menilai pemahaman.** Siswa membuat dua variasi kondisi, mengikuti cabang sesuai fakta, mengenali informasi yang belum ada, dan merefleksikan hasil. Bukti berupa rekaman jejak keputusan, kuis, serta refleksi.

## Kaitan dengan materi yang tersedia di proyek

| Materi yang telah tersedia | Penerapan pada tugas |
| --- | --- |
| Pertemuan 1 — pengantar tree, root, parent, child, leaf dan jalur berkas | Latihan mengingat dan interpretasi simpul |
| Pertemuan 2 — klasifikasi berkas dan representasi tree | Siswa membuat pohon folder sesuai kategori pilihannya |
| Pertemuan 3 — penelusuran folder, model labirin air, dan pohon keputusan | Penelusuran berkas, simulasi A–I, dan uji keputusan ya/tidak/belum diketahui |

Sumber utama yang ditelaah ialah materi HTML pertemuan 1–3 dan Modul Aktif Pertemuan 1 di folder yang sama. Materi proyek tersebut merujuk Buku Siswa Informatika Kelas IX (Edisi Revisi, 2025) Bab I dan Panduan Guru Informatika Kelas IX (Edisi Revisi, 2025). Alokasi dan skenario tugas ini merupakan rancangan pendamping dari materi yang sudah ada, bukan pembagian jam resmi buku.

## Alur pelaksanaan

| Tahap | Waktu usulan | Pekerjaan individu | Bukti yang diperiksa |
| --- | ---: | --- | --- |
| 1. Ingat kembali | 7 menit | Menjawab tiga pertanyaan tanpa catatan sebelum membuka pembahasan | Ketepatan root, leaf, parent–child, dan ruas |
| 2. Rancang pohon | 22 menit | Menambah, mengubah, dan mengorganisasi folder/berkas serta menulis jalur | Pohon orisinal, alasan pengelompokan, jalur yang sah |
| 3. Labirin air | 14 menit | Memprediksi waktu dan memilih jejak A ke I serta A ke F | Dua jalur, hitungan jam, penjelasan cabang bersamaan |
| 4. Pohon keputusan | 13 menit | Membuat kasus dengan data lengkap dan satu kasus yang informasinya kurang | Rekaman langkah, hasil keputusan, alasan tidak menebak |
| 5. Kuis campuran | 10 menit | Memprediksi skor, menjawab delapan soal, membaca umpan balik | Jawaban kuis, skor, perbandingan prediksi |
| 6. Refleksi dan pengumpulan | 10 menit | Memilih lampu lalu lintas, menyebut bukti, menjawab tiket keluar, mengunduh hasil | Berkas TXT dan refleksi yang punya tindak lanjut |
| **Total** | **76 menit** | | |

**Petunjuk distribusi:** Bagikan berkas HTML kepada setiap siswa. Berkas dapat dibuka langsung dengan peramban modern. Semua interaksi berjalan secara lokal. Tidak ada akun atau server yang diperlukan. Guru menentukan cara pengumpulan berkas TXT, misalnya melalui LMS atau penyerahan langsung.

**Catatan perangkat:** Jika siswa berbagi komputer, minta unduh hasil sebelum berganti pengguna. Peramban dapat menyimpan pekerjaan lokal di perangkat yang sama, bergantung kebijakan penyimpanan peramban. Jika penyimpanan tidak tersedia, siswa masih dapat menyelesaikan kegiatan dan mengunduh hasil sebelum menutup halaman.

## Jawaban acuan untuk guru

### Tahap 1 — Mengingat konsep

- **Root** adalah simpul yang tidak memiliki parent. **Leaf** adalah simpul yang tidak memiliki child. Pada tree dengan satu simpul saja, root sekaligus leaf.
- **Parent–child langsung** berarti terhubung satu ruas, misalnya IPA → Laporan Energi.pdf.
- Jalur sah mengikuti ruas yang memang ada pada diagram. Posisi yang berdekatan di layar tidak otomatis membentuk hubungan.

### Tahap 2 — Produk pohon folder

Tidak ada satu susunan benar yang wajib dipakai. Salah satu contoh ialah akar TUGAS SEKOLAH, anak folder IPA dan BAHASA INDONESIA, kemudian berkas Laporan Energi.pdf dan Pengamatan.pdf di IPA serta Cerita.txt di BAHASA INDONESIA. Jalur yang benar menuju Cerita.txt adalah TUGAS SEKOLAH → BAHASA INDONESIA → Cerita.txt. Terima susunan lain dengan hubungan dan alasan yang konsisten.

Periksa apakah setiap simpul selain root mempunyai tepat satu parent, folder disusun secara logis, dan jalur ditulis lengkap tanpa melompati ruas. Pemeriksaan otomatis hanya mengecek syarat struktural dan kecocokan jalur; **kualitas alasan siswa dinilai guru**.

### Tahap 3 — Labirin air

Model dalam halaman siswa mempunyai ruas A→B, A→C, A→D, B→E, B→F, C→G, D→H, dan H→I. A penuh pada jam ke-0. Setiap ruang anak penuh satu jam sesudah induknya.

- **Menuju I** — A → D → H → I, penuh jam ke-3.
- **Menuju F** — A → B → F, penuh jam ke-2.
- **Jam ke-1** — B, C, D.
- **Jam ke-2** — E, F, G, H.
- **Jam ke-3** — I. Semua ruang selesai terisi pada jam ke-3 karena cabang yang berbeda bisa terisi bersamaan. Menghitung delapan ruang secara berurutan merupakan kekeliruan yang perlu dikoreksi.

### Tahap 4 — Pohon keputusan

Aturan yang diikuti siswa adalah hari libur → cuaca atau, bila bukan hari libur, waktu istirahat → cuaca. Pada cabang yang masih bisa bermain, pemeriksaan dilanjutkan ke PR dan izin. Setiap jawaban “tidak” pada istirahat, cuaca, PR, atau izin mengakhiri penelusuran dengan “tidak boleh”.

- **Contoh kasus data lengkap** — Libur = ya, cerah = ya, PR selesai = ya, izin = ya. Hasil **boleh bermain**.
- **Contoh kasus informasi kurang** — Libur = ya, cerah = ya, PR selesai = ya, izin = belum diketahui. Hasil **perlu informasi izin**. “Belum diketahui” bukan berarti “tidak”.
- **Contoh jalur berhenti lebih awal** — Libur = tidak, waktu istirahat = tidak. Hasil **tidak boleh bermain**. Data lain tidak perlu diperiksa setelah kesimpulan tercapai.

### Tahap 5 — Kunci kuis

| No. | Jawaban benar | Alasan |
| ---: | --- | --- |
| 1 | Induk (parent) | A terhubung langsung ke B |
| 2 | Leaf (daun) | Tidak memiliki anak, termasuk folder kosong |
| 3 | A → D → H → I | Setiap langkah mengikuti ruas |
| 4 | 2 | A → B → F adalah dua ruas |
| 5 | B, C, D | Tiga anak langsung dari A |
| 6 | Tidak boleh bermain | Bukan libur dan bukan waktu istirahat |
| 7 | Tidak boleh bermain | Izin tidak terpenuhi |
| 8 | Cari informasi izin dahulu | Fakta belum diketahui |

Kuis dipakai untuk latihan pengujian diri dengan umpan balik langsung setelah siswa mencoba. Skor otomatis bukan nilai akhir tugas karena tidak mengukur mutu uraian, penalaran, maupun orisinalitas produk.

## Rubrik usulan (maksimum 20 poin)

Nilai setiap aspek 0–4 berdasarkan bukti yang tampak dalam berkas siswa. Interpretasi umum: **4** akurat dan lengkap disertai alasan, **3** akurat dengan kekurangan kecil, **2** sebagian benar, **1** ada percobaan tetapi miskonsepsi dominan, **0** belum ada bukti.

| Aspek | Bukti untuk skor 4 |
| --- | --- |
| Struktur dan klasifikasi tree | Minimal dua kategori, tiga berkas, tiga tingkat, jalur parent–child valid, pengelompokan bermakna |
| Penelusuran berkas | Jalur lengkap pada pohon buatan sendiri dengan alasan hubungan setiap tingkat |
| Model labirin | Jalur I dan F benar, hitungan jam benar, serta penjelasan pengisian bersamaan sesuai model |
| Pohon keputusan | Minimal satu kasus berkeputusan dan satu kasus membutuhkan informasi, jejak sah, kesimpulan sesuai fakta |
| Penalaran dan evaluasi diri | Alasan tertulis kuat, kuis diperiksa, refleksi menyebut bukti dan tindak lanjut yang spesifik |

**Penerapan dukungan:** Untuk siswa yang kesulitan, arahkan membuat dua folder dan tiga berkas terlebih dahulu. Minta siswa menunjuk parent untuk setiap child, lalu coba satu jalur A–F. Untuk pengayaan, minta membandingkan dua pohon folder berbeda dan menjelaskan kelebihan salah satunya berdasarkan tujuan pencarian.

**Latihan berjarak:** Pada pertemuan berikutnya, gunakan dua pertanyaan singkat tanpa catatan tentang peran root/leaf serta hitungan jam I. Ulangi seminggu kemudian dengan nama simpul dan konteks baru agar siswa memilih strategi berdasarkan hubungan datanya.

## Kriteria pemeriksaan akhir

Pastikan berkas TXT yang dikumpulkan memuat nama/kode siswa bila dipakai, tree yang benar-benar dibuat, jalur menuju berkas, jalur labirin, dua variasi keputusan, kuis, dan refleksi. Jika bagian kosong, minta siswa melengkapi atau berikan latihan perbaikan pada konsep yang terkait.
