# 📋 Panduan Guru Informatika Kelas VIII — Pertemuan 2

**Topik** — Pencarian Data dengan Fungsi Reference (MATCH, INDEX, CHOOSE) dan gabungan INDEX + MATCH  
**Rancangan waktu** — 2 JP / 80 menit  
**Berkas siswa** — [Modul belajar](Informatika_Kelas_VIII_Pertemuan_2_Modul_Aktif.md) · [LKPD untuk dibagikan](../../tugas/kelas-viii/Informatika_Kelas_VIII_Pertemuan_2_LKPD_Siswa.md)

## Dasar rancangan dan keputusan pembelajaran

**Sumber konsep** — Buku Siswa *Informatika untuk SMP/MTs Kelas VIII*, Edisi Revisi, Bab I *Analisis Data*, bagian *Pencarian Data dengan Fungsi Reference* (hlm. 14–20), termasuk penjelasan fungsi MATCH, INDEX, CHOOSE, dan aktivitas AD-K8-02. Contoh kasus mata pelajaran, soal, dan asesmen dibuat khusus untuk paket ini.

**Pengetahuan prasyarat yang tersedia pada proyek** — Modul pertemuan 1 kelas VIII membahas *sort*, *filter*, VLOOKUP, HLOOKUP, dan pencarian cocok persis. Pertemuan 2 mengaktifkan kembali konsep tersebut sebelum memperkenalkan penelusuran posisi dan pengambilan nilai.

**Dasar metode** — `AGENTS.md`, `../pedagogi/AI_LEARNING_AGENT_FRAMEWORK.md`, panduan riset *self-testing* dalam proyek, serta skill `desain-pembelajaran-smp`. Rancangan memakai retrieval practice, spaced repetition, interleaving, pengelompokan konsep, kalibrasi metakognitif, dan umpan balik korektif.

**Asumsi operasional yang perlu guru periksa** — Sekolah menggunakan 1 JP = 40 menit, sehingga paket dirancang untuk 80 menit. Kesiapan siswa, aplikasi spreadsheet, perangkat, dan jadwal pengulangan belum dipastikan. Semua aktivitas dapat disimulasikan dengan tabel di papan atau kertas. Belum ditemukan Buku Guru kelas VIII pada konteks proyek yang diperiksa, sehingga penetapan tujuan di sini bersifat rancangan pembelajaran sesuai cakupan Buku Siswa, bukan kutipan nomor CP/ATP resmi.

## 1. Tujuan, indikator, dan bukti belajar

| Tujuan operasional | Bukti yang dikumpulkan | Kriteria yang diamati |
| --- | --- | --- |
| T1. Membedakan MATCH, INDEX, CHOOSE dan pencarian lama | Brain dump, kuis nomor 1–4, tiket keluar | Mengidentifikasi **posisi** vs **isi sel** vs **nomor pilihan** beserta alasan |
| T2. Menentukan hasil dan merangkai rumus fungsi rujukan | LKPD misi 1, 2, 4, 5 serta kuis 1, 3–5 | Rentang, argumen, hasil dan pencarian cocok persis tepat |
| T3. Menjelaskan dampak data diurutkan ulang | Diskusi tabel baru, LKPD koreksi, tiket keluar | Alasan merujuk posisi relatif dan pasangan kode–nama |

**Tanda penguasaan awal** — Siswa menuntaskan minimal **4 dari 5 misi** dengan hasil tepat serta dapat menjelaskan setidaknya **satu alasan** tentang posisi relatif. Gunakan pula alasan dan bukti diskusi untuk tindak lanjut.

## 2. Persiapan pengajar

Siapkan modul, LKPD, lembar jawaban kuis, papan tulis, dan empat kartu kode `MAT`, `IPA`, `BIN`, `IPS` beserta empat kartu nama mata pelajaran. Bila menggunakan komputer, siapkan lembar kerja kosong dan masukkan tabel `A1:C5` sesuai modul.

**Pengaturan kelas** — Siswa bekerja sendiri saat tiket masuk, brain dump, kuis, dan tiket keluar. Pasangkan siswa untuk LKPD dan diskusi. Saat pemeriksaan, tampilkan pembahasan setelah semua mendapat kesempatan mencoba.

**Catatan teknis** — Contoh rumus menggunakan koma. Aplikasi dengan lokal tertentu memerlukan titik koma. Argumen pencocokan tepat MATCH adalah `0`, sedangkan VLOOKUP memakai `FALSE`. Tanda `$` pada rentang adalah acuan absolut saat rumus disalin. Jika `MATCH` tidak menemukan kode, hasil `#N/A` dapat diteruskan ke rumus INDEX yang menggunakannya.

## 3. Alur mengajar 80 menit

| Tahap | Menit | Aktivitas guru | Bukti belajar siswa |
| --- | ---: | --- | --- |
| 1. Tiket masuk | 8 | Minta menjawab tanpa catatan, pasangkan untuk saling memeriksa, bahas VLOOKUP/HLOOKUP dan `FALSE` | 3 jawaban prasyarat |
| 2. Peta konsep | 10 | Gambar empat cabang kebutuhan pencarian dan tekankan `posisi relatif ≠ nomor baris lembar kerja` | Alasan memilih fungsi |
| 3. Materi dan brain dump | 18 | Telusuri contoh MATCH, INDEX, CHOOSE, INDEX + MATCH. Laksanakan baca 2 menit → tutup 2 menit → cek 1 menit | Rekonstruksi konsep dari ingatan |
| 4. LKPD dan diskusi | 23 | Dampingi 5 misi selama 15 menit, ubah urutan data untuk diskusi 5 menit, berikan kunci untuk koreksi 3 menit | 5 rumus, alasan, kesimpulan, perbaikan |
| 5. Kuis formatif | 11 | Minta prediksi skor dan jawaban beralasan tanpa catatan. Simpan kunci hingga selesai | 5 pilihan dan 5 alasan |
| 6. Tiket keluar/refleksi | 6 | Ajukan 3 pertanyaan ingatan, minta warna dan bukti pemahaman | 3 jawaban dan kalibrasi |
| 7. Umpan balik | 4 | Bahas kunci kuis, cocokkan prediksi dengan skor, tentukan dukungan berikutnya | Koreksi tertulis |
| **Total** | **80** | | |

**Kalimat pemantik yang dapat digunakan** — “Bagaimana kita tahu angka `3` berarti urutan ketiga dalam rentang, bukan baris ketiga lembar kerja?” dan “Jika tabel berubah urutannya, bagaimana mencari nama berdasarkan kode agar hasilnya tetap sesuai?”

## 4. Kunci tiket masuk dan penjelasan

1. **VLOOKUP**. Kode dicari pada kolom paling kiri tabel vertikal, kemudian nilai pasangan diambil dari kolom yang ditentukan.
2. **HLOOKUP**. Kode berada pada baris paling atas tabel mendatar, kemudian nilai pasangan diambil dari baris yang ditentukan.
3. **`FALSE` meminta pencocokan persis**. Kode `SEN` yang tidak ditemukan menghasilkan `#N/A` pada pencarian seperti contoh. Ajak siswa memeriksa ejaan atau isi tabel.

Untuk jawaban tambahan tentang *sort* atau *filter*, terima definisi benar beserta contoh. *Sort* mengurutkan data berdasarkan kriteria, sedangkan *filter* menampilkan data yang memenuhi kondisi tertentu.

## 5. Kunci dan pembahasan LKPD

Tabel asal mempunyai data pertama pada **baris lembar kerja 2**, sehingga urutan relatif dan nomor baris fisik berbeda satu angka.

| Misi | Rumus acuan | Jawaban dan alasan |
| --- | --- | --- |
| 1. Posisi kode | `=MATCH("BIN",$A$2:$A$5,0)` | **3**, karena BIN data ketiga pada rentang `A2:A5`. BIN berada pada **baris lembar kerja 4**. |
| 2. Nilai berdasar posisi | `=INDEX($A$2:$C$5,4,2)` | **Ilmu Pengetahuan Sosial**. Baris relatif ke-4 ialah baris fisik 5 dan kolom ke-2 ialah B, sehingga sel **B5**. |
| 3. Kilas balik VLOOKUP | `=VLOOKUP("BIN",$A$2:$C$5,2,FALSE)` | **Bahasa Indonesia**. Kode dicari pada kolom A lalu nama diambil dari kolom kedua. |
| 4. Daftar pilihan | `=CHOOSE(2,"Senin","Selasa","Rabu")` | **Selasa**, karena isi pilihan kedua adalah Selasa. |
| 5. Kombinasi posisi dan isi | `=INDEX($B$2:$B$5,MATCH("IPA",$A$2:$A$5,0))` | **Ilmu Pengetahuan Alam**. MATCH memberi posisi **2**, INDEX mengambil nama di posisi kedua rentang `B2:B5`. |

**Variasi jawaban yang diterima** — Alamat rentang relatif tanpa `$` sah jika rumus tidak perlu disalin. Pemisah `;` diterima apabila sesuai aplikasi. Hasil dan penjelasan harus merujuk rentang dengan benar.

### Arah diskusi perubahan urutan

Untuk tabel baru berurutan `IPS`, `MAT`, `IPA`, `BIN`:

1. `BIN` berada pada **posisi relatif 4** karena terletak pada baris fisik 5.
2. `=INDEX(B2:B5,3)` menghasilkan **Ilmu Pengetahuan Alam**, karena posisi relatif ketiga sekarang berisi nama untuk `IPA`.
3. `=INDEX(B2:B5,MATCH("BIN",A2:A5,0))` menghasilkan **Bahasa Indonesia**, karena MATCH mencari posisi BIN yang baru, yaitu `4`, kemudian INDEX mengambil nilai B5.
4. Untuk pencarian **berdasarkan kode**, gabungan **INDEX + MATCH** lebih sesuai ketika urutan data berubah karena posisi ditemukan ulang melalui kode.

**Pendalaman** — Minta pasangan menguji apakah nama dan kode selalu harus berpindah **bersama-sama**. Jika hanya kode yang diacak tanpa nama pasangannya, tabel menjadi tidak konsisten dan kedua cara pencarian dapat memberikan informasi yang keliru.

**Pertanyaan lanjutan jika diskusi macet** — “Hitung empat kode dari A2 sampai A5. BIN ada di urutan berapa sekarang?” Lanjutkan dengan “Apa isi B4?” dan “Apa isi B5?” sebelum memperlihatkan rumus.

## 6. Kunci kuis formatif dan penskoran

**Pedoman** — Tiap nomor bernilai **2 poin**. Berikan **1 poin** untuk pilihan benar dan **1 poin** jika alasan menunjukkan pemahaman yang tepat. Alasan boleh berbeda redaksi. Total **10 poin**.

| No. | Jawaban | Penjelasan alasan yang diharapkan |
| --- | --- | --- |
| 1 | **A — 3** | BIN urutan ketiga dari `A2` sampai `A5`; baris fisiknya 4. |
| 2 | **B — Ilmu Pengetahuan Alam** | VLOOKUP mencari `IPA` di A dan mengembalikan kolom ke-2 (B). Soal kilas balik pertemuan 1. |
| 3 | **C — Ilmu Pengetahuan Sosial** | Baris relatif ke-4 dalam `A2:C5` adalah baris fisik 5; kolom relatif ke-2 adalah B. |
| 4 | **A — Kamis** | CHOOSE mengambil isi dari pilihan kedua dalam daftar Rabu–Kamis–Jumat. |
| 5 | **B — `#N/A`, periksa kode** | MATCH cocok persis gagal menemukan `SEN`, sehingga nilai tidak ditemukan dan kesalahan diteruskan ke INDEX. |

**Kisi-kisi ringkas** — Nomor 1 menilai posisi MATCH (T1–T2), nomor 2 mengulas VLOOKUP (T1), nomor 3 menguji INDEX (T1–T2), nomor 4 menguji CHOOSE (T1–T2), nomor 5 menguji gabungan fungsi dan penanganan data hilang (T2–T3). Satu dari lima soal kuis mengulang konsep pertemuan sebelumnya, begitu pula satu dari lima misi LKPD.

### Kunci tiket keluar

1. **Posisi relatif** dihitung dari awal rentang `A2:A5`; BIN adalah data ketiga walaupun letaknya di baris fisik 4.
2. **INDEX mengembalikan isi atau nilai sel** pada koordinat relatif yang diberikan dalam rentang.
3. **CHOOSE memilih nilai berdasarkan nomor dari daftar pilihan yang dituliskan dalam rumus**, sedangkan **INDEX mengambil isi berdasarkan posisi dalam rentang sel**.

### Pedoman skor tiket keluar

Gunakan **1 poin per jawaban benar** (total 3) sebagai indikator cepat pemahaman. Terima parafrasa yang setara. Jawaban yang hanya mengulang nama fungsi tanpa menjelaskan prinsip kerjanya belum memenuhi tujuan penjelasan.

## 7. Rubrik observasi LKPD dan diskusi (0–12)

Nilai tiap aspek **0–3**. Gunakan bukti tertulis dan cara siswa menjelaskan, bukan seberapa sering siswa berbicara.

| Aspek | 3 — Tepat dan mandiri | 2 — Hampir tepat | 1 — Perlu bantuan | 0 — Belum terlihat |
| --- | --- | --- | --- | --- |
| Membedakan fungsi dan posisi | Membedakan posisi relatif dan nilai sel dengan alasan benar | Memahami fungsi tetapi satu alasan kurang tepat | Masih mencampur posisi dan nilai | Belum dapat membedakan |
| Ketepatan lima misi | **5 misi** benar | **4 misi** benar | **2–3 misi** benar | **0–1 misi** benar |
| Bukti dan penalaran diskusi | Menunjuk baris/sel untuk menjelaskan kedua hasil rumus | Memberi alasan yang benar tetapi bukti belum lengkap | Alasan masih berupa tebakan atau parsial | Tidak memberi alasan yang dapat diperiksa |
| Koreksi serta kontribusi | Memperbaiki kesalahan dengan alasan dan menanggapi pasangan secara relevan | Memperbaiki kesalahan atau memberi kontribusi dengan alasan | Koreksi atau kontribusi masih membutuhkan arahan | Belum menunjukkan keduanya |

**Interpretasi awal, untuk dipadukan dengan kuis** — `10–12`: pengayaan aplikasi perubahan urutan, `7–9`: latihan terarah pada satu fungsi yang keliru, `0–6`: contoh ulang posisi relatif dengan kartu dan bimbingan pasangan. Angka adalah panduan formatif, bukan label kemampuan permanen.

## 8. Miskonsepsi, diferensiasi, dan umpan balik

| Gejala | Kemungkinan kesulitan | Tindakan guru |
| --- | --- | --- |
| Menulis MATCH BIN = 4 | Menyamakan posisi relatif dan baris fisik | Beri nomor 1–4 di samping A2:A5, lalu bandingkan dengan nomor baris 2–5 |
| Menulis INDEX menghasilkan angka posisi | Mencampur keluaran MATCH dan INDEX | Minta siswa menjawab dua pertanyaan terpisah, “Di urutan berapa?” dan “Apa isi selnya?” |
| Menyalin posisi lama setelah pengurutan | Menganggap posisi kode tidak berubah | Urutkan ulang empat kartu kode–nama dan telusuri kembali satu per satu |
| Mengambil `Sains` saat diminta nama IPA | Keliru memilih kolom | Tunjukkan kolom B untuk nama dan kolom C untuk kelompok |
| Kode tidak ditemukan | Salah ketik atau data rujukan absen | Periksa karakter kode, pilihan cocok persis, dan keberadaan kode pada daftar |

**Untuk siswa yang memerlukan dukungan** — Beri kartu bernomor posisi relatif `1–4`, tandai rentang dengan warna, dan pecah rumus gabungan menjadi dua langkah tertulis. Minta siswa menjelaskan dengan menunjuk sel sebelum menuliskan rumus.

**Untuk siswa yang siap tantangan** — Ubah urutan baris beberapa kali, lalu uji apakah `INDEX + MATCH` tetap mengembalikan pasangan kode–nama yang sama. Minta siswa menjelaskan syaratnya, yaitu rentang kode dan rentang nama tetap sejajar.

**Umpan balik singkat yang bisa dipakai** — “Kamu sudah menemukan BIN di baris 4. Sekarang hitung ulang dari A2 sebagai posisi 1. Berapa posisinya dalam rentang?” atau “Hasil fungsi ini berupa nomor atau teks? Bagian mana pada rumus yang menentukannya?”

## 9. Tindak lanjut, *spaced retrieval*, dan catatan hasil

**Koreksi segera** — Setelah LKPD dan kuis selesai, tampilkan pembahasan. Minta siswa memilih satu jawaban salah, menuliskan alasan awal, kemudian membetulkannya dengan bukti dari tabel. Jangan meminta siswa menghafal rumus tanpa memahami posisi dan keluaran.

**Hari ke-3, ke-7, dan ke-14** — Gunakan tiga pertanyaan pendek pada akhir modul. Kunci `VLOOKUP` dipakai ketika kode ada di kolom paling kiri tabel menurun, `MATCH("IPS",A2:A5,0)` pada tabel awal menghasilkan **4**, dan `INDEX` membutuhkan posisi untuk menunjuk nilai yang akan diambil. Tambahkan satu variasi urutan data pada peninjauan berikutnya.

**Catatan refleksi pengajar sesudah kelas**

| Hal yang diamati | Catatan |
| --- | --- |
| Banyak siswa dengan kuis ≥ 8/10 | ................................................ |
| Kesalahan paling sering muncul pada fungsi | ................................................ |
| Siswa yang perlu contoh posisi relatif ulang | ................................................ |
| Perubahan alokasi waktu untuk kelas berikutnya | ................................................ |

**Pemeriksaan akhir sebelum mengajar** — Pastikan data tabel pada modul dan LKPD sama, sesuaikan pemisah argumen aplikasi, pastikan lembar siswa tidak mencantumkan kunci kuis, dan tetapkan waktu guru akan menayangkan pembahasan. Pemilihan contoh mata pelajaran ini membantu siswa memahami fungsi rujukan sebelum latihan dengan data bandara seperti aktivitas Buku Siswa AD-K8-02.
