# 📘 Modul Pembelajaran Aktif Informatika SMP Kelas VIII — Pertemuan 1

**Bab I:** Analisis Data  
**Topik:** Mengapa Perlu Pencarian Data? Mengenal *Lookup*, VLOOKUP, dan HLOOKUP  
**Alokasi:** 2 JP / 80 menit (rancangan pertemuan pembuka)  
**Moda:** Dapat dilaksanakan tanpa komputer menggunakan kartu data atau melalui HTML interaktif.  
**Sumber utama:** *Informatika untuk SMP/MTs Kelas VIII*, Edisi Revisi, Bab I hlm. 1–11, terutama bagian A *Pencarian Data* dan Aktivitas AD-K8-01. Contoh kode mata pelajaran dan soal di modul ini disusun ulang untuk latihan.

> **Keputusan pembelajaran:** Buku Siswa membuka Bab I dengan pengantar data mentah, *sort*, *filter*, dan dua bentuk *lookup*. Pertemuan pertama ini memusatkan perhatian pada cara membaca tabel dan mensimulasikan pencarian **cocok persis**. Pembahasan lanjutan fungsi *reference* (MATCH, INDEX, CHOOSE) disiapkan untuk pertemuan berikutnya. Karena ini pertemuan pertama Kelas VIII, soal pengingat menggunakan prasyarat dari Kelas VII.

## Tujuan pembelajaran

Pada akhir pertemuan, siswa mampu:

1. Menjelaskan mengapa data perlu ditata agar mudah ditemukan dan dianalisis.
2. Membedakan kegunaan *sort*, *filter*, dan *lookup* sesuai pertanyaan yang ingin dijawab.
3. Menelusuri tabel vertikal dengan logika VLOOKUP dan tabel horizontal dengan logika HLOOKUP.
4. Menafsirkan hasil ditemukan atau **tidak ditemukan** dalam pencarian cocok persis (*exact match*).
5. Menjelaskan alasan memilih fungsi pencarian tertentu, bukan sekadar menebak nama fungsi.

**Indikator cek diri:** Siswa dapat menemukan `IPA` di tabel vertikal, `BIN` di tabel horizontal, dan menjelaskan akibat mencari kode yang tidak tersedia, semuanya tanpa melihat kunci.

## ⏱️ 1. ENTRANCE TICKET — MENGINGAT PENGETAHUAN AWAL (8 menit)

**Tutup buku dan catatan dahulu.** Ini pemeriksaan ingatan prasyarat dari Kelas VII, bukan penilaian yang menghukum kesalahan. Tuliskan jawaban singkat beserta alasan.

1. Jika ingin menampilkan hanya data siswa dari **kelas 7B**, tindakan mana yang diperlukan di lembar kerja? Jelaskan.
2. Jika ingin mengetahui nilai **terbesar** dengan cepat, apa yang dapat kamu lakukan terhadap kolom nilai?
3. Mengapa sebuah tabel perlu judul kolom yang jelas, misalnya `Kode`, `Mata Pelajaran`, dan `Nilai`?

**Ruang jawaban**

1. ................................................................................
2. ................................................................................
3. ................................................................................

## 🗺️ 2. PETA KONSEP DAN INTI HUBUNGAN (10 menit)

```text
ANALISIS DATA — dari tabel menjadi informasi
│
├── Menata data
│   ├── Data mentah → data yang belum diatur untuk kebutuhan analisis
│   └── Judul kolom → memberi arti pada setiap nilai
│
├── Pertanyaan yang ingin dijawab
│   ├── "Mana nilai terbesar?" → SORT (urutkan)
│   ├── "Tampilkan hanya kelas 7B" → FILTER (saring)
│   └── "Kode IPA berarti apa?" → LOOKUP (cari pasangan data)
│       ├── Data disusun ke bawah → VLOOKUP
│       └── Data disusun ke samping → HLOOKUP
│
└── Sesudah menemukan data
    ├── Visualisasi → menyajikan grafik
    └── Peringkasan → mengambil informasi yang penting
```

**Mengapa penting?** Daftar kode mata pelajaran bisa memuat banyak entri. Jika setiap kode memiliki nama lengkap, pencarian pasangan data yang tepat membantu pembaca memahami tabel tanpa memeriksa semua nama satu per satu setiap kali.

**Diskusi pasangan:** Mengapa membalik susunan kode dari **kolom** menjadi **baris** mengubah fungsi *lookup* yang sesuai? Berikan alasan berdasarkan arah penelusurannya.

## 📖 3. MATERI INTI, SIMULASI, DAN BRAIN DUMP (30 menit)

### A. Pilih strategi berdasarkan kebutuhan

**Data mentah** ialah data sebagaimana dikumpulkan, yang mungkin belum ditata untuk tujuan analisis tertentu. Saat data membesar, kita perlu memilih langkah sesuai pertanyaan. **Sort** mengurutkan, misalnya nilai dari tinggi ke rendah. **Filter** menampilkan baris yang memenuhi syarat, misalnya hanya kelas 7B. **Lookup** mencari suatu kunci dalam tabel rujukan untuk mengambil informasi pasangannya, misalnya kode `IPA` menjadi `Ilmu Pengetahuan Alam`.

### B. VLOOKUP — mencari kunci di kolom paling kiri

Bayangkan tabel rujukan pada sel `A1:C5` berikut. Baris 1 adalah judul, sedangkan data ada pada `A2:C5`.

| Baris | A — Kode | B — Mata Pelajaran | C — Kelompok |
| ---: | --- | --- | --- |
| 2 | MAT | Matematika | Numerasi |
| 3 | IPA | Ilmu Pengetahuan Alam | Sains |
| 4 | BIN | Bahasa Indonesia | Bahasa |
| 5 | IPS | Ilmu Pengetahuan Sosial | Sosial |

Untuk mencari nama lengkap kode `IPA`, mulai dari **kolom A** dan temukan baris yang mempunyai `IPA` (baris 3). Lalu bergerak **ke kolom kedua pada baris yang sama**. Hasilnya `Ilmu Pengetahuan Alam`.

Contoh rumus dengan pencocokan tepat:

```text
=VLOOKUP("IPA",$A$2:$C$5,2,FALSE)
```

Artinya, cari `IPA` pada kolom pertama rentang `A2:C5`, ambil nilai dari kolom ke-**2** pada baris yang sama, dan gunakan `FALSE` agar hasil harus **sama persis**. Tanda `$` mempertahankan alamat rentang ketika rumus disalin. Pemisah argumen pada aplikasi lembar kerja dapat berupa `,` atau `;`, sesuai pengaturannya.

### C. HLOOKUP — mencari kunci di baris paling atas

Sekarang data yang sama disusun **mendatar** pada `E2:H3`.

| Baris | E | F | G | H |
| --- | --- | --- | --- | --- |
| 2 — Kode | MAT | IPA | BIN | IPS |
| 3 — Nama | Matematika | Ilmu Pengetahuan Alam | Bahasa Indonesia | Ilmu Pengetahuan Sosial |

Untuk mencari `BIN`, telusuri **baris 2 dari kiri ke kanan** hingga menemukan `BIN` (kolom G). Ambil nilai pada **baris kedua dari rentang** di kolom yang sama. Hasilnya `Bahasa Indonesia`.

```text
=HLOOKUP("BIN",$E$2:$H$3,2,FALSE)
```

Dalam rumus ini angka `2` berarti **baris kedua dari rentang**. Jika kode yang dicari adalah `SEN`, tetapi kode tersebut tidak ada pada tabel, pencocokan persis (`FALSE`) menghasilkan **`#N/A`**. Periksa apakah kodenya salah ketik atau perlu ditambahkan ke tabel rujukan.

### D. Simulasi pencarian tanpa komputer — aktivitas berpasangan

**Alat:** 4 kartu bertuliskan `MAT`, `IPA`, `BIN`, `IPS`, 4 kartu nama lengkap mata pelajaran, serta selembar kertas sebagai tabel.

1. Susun kartu **kode** di kolom kiri dan kartu **nama** di kolom kanan. Seorang siswa bertanya, “Apa nama lengkap `IPA`?”. Teman menelusuri kode dari atas ke bawah, lalu mengambil nama pada baris yang sama.
2. Ubah susunannya menjadi **baris kode** di atas dan **baris nama** di bawah. Ulangi pertanyaan untuk `BIN`. Telusuri dari kiri ke kanan, kemudian ambil nama pada kolom yang sama.
3. Uji kode `SEN`. Catat bahwa data **tidak ditemukan**, lalu diskusikan langkah untuk memeriksa penyebabnya.
4. Jelaskan mengapa satu nama mata pelajaran yang tepat harus diambil dari **baris/kolom pasangan yang sama**.

**Tantangan transfer:** Jika suatu tabel mendatar diubah menjadi tabel menurun, apa yang berubah pada arah pencarian dan jenis fungsi yang dipakai?

### 🧠 Brain Dump — Read & Recall (5 menit, termasuk dalam 30 menit)

1. Baca kembali bagian A–C selama **2 menit**.
2. **Tutup materi.** Selama **2 menit**, tuliskan tiga gagasan tentang *sort/filter/lookup* dan urutan langkah mencari `IPA` dengan VLOOKUP.
3. Buka materi selama **1 menit**. Cocokkan tulisanmu dan beri tanda pada bagian yang perlu diperbaiki.

Usaha mengingat yang terasa menantang adalah bagian wajar dari latihan. Setelah mencoba, segera periksa pembahasannya untuk memperbaiki jawaban.

## 🔀 4. LEMBAR LATIHAN TERACAK — INTERLEAVING (18 menit)

Empat soal membahas konsep baru (80%), sedangkan satu soal merupakan kilas balik dari Kelas VII (20%). Kerjakan berdasarkan kebutuhan, susunan data, dan alasan pemilihan strategi.

1. **Analisis konsep — baru.** Dari tabel vertikal `A2:C5`, apa hasil `=VLOOKUP("IPA",$A$2:$C$5,2,FALSE)`? Tuliskan langkah menemukan jawaban.
2. **Memilih strategi — baru.** Sinta menyusun kode di **baris teratas** tabel mendatar. Ia ingin mengambil nama pelajaran pada baris kedua. Fungsi apa yang cocok? Mengapa?
3. **Kilas balik Kelas VII — pengulangan.** Guru ingin **hanya menampilkan** data siswa dari kelas `7B`, tanpa perlu mengurutkan semua baris. Pilih *sort* atau *filter*, lalu jelaskan.
4. **Temukan kesalahan — baru.** Raka mengatakan, “Dalam VLOOKUP, kunci selalu dicari di **kolom kedua**, dan `FALSE` membolehkan kecocokan mendekati.” Temukan **dua kekeliruan** serta perbaikannya.
5. **Studi kasus dan diagnosis — baru.** Pada tabel hanya tersedia kode `MAT`, `IPA`, `BIN`, `IPS`. Apa yang terjadi jika siswa mencari `SEN` dengan *lookup* cocok persis? Berikan dua langkah masuk akal untuk menindaklanjutinya.

**Soal terbuka tambahan:** Buat tabel rujukan dengan tiga kode kegiatan ekstrakurikuler dan nama lengkapnya. Tunjukkan satu pencarian yang berhasil dan satu yang tidak ditemukan. Tentukan apakah tabelmu cocok untuk VLOOKUP atau HLOOKUP.

## 🚦 5. REFLEKSI METAKOGNITIF DAN EXIT TICKET (7 menit)

**Sebelum melihat pembahasan**, pilih satu status berdasarkan kemampuan menjelaskan dengan kata-katamu sendiri.

- 🟢 **Hijau** — Saya dapat memilih fungsi yang sesuai dan menelusuri pasangan data tanpa catatan.
- 🟡 **Kuning** — Saya sudah mengerti sebagian, tetapi masih ragu pada bagian: ____________.
- 🔴 **Merah** — Saya masih kesulitan menjelaskan bagian: ____________.

**Exit Ticket — tutup materi terlebih dahulu**

1. Apa perbedaan mendasar arah pencarian VLOOKUP dan HLOOKUP?
2. Mengapa `FALSE` penting saat mencari kode pelajaran yang harus sama persis?
3. Jika kode tidak ditemukan, langkah pemeriksaan apa yang kamu lakukan terlebih dahulu?

**Kalibrasi setelah melihat pembahasan:** Perkiraan jumlah soal yang saya kuasai sebelum memeriksa: ___ dari 5. Hasil pengecekan: ___ dari 5. Warna yang paling sesuai setelah mengecek: ___. Besok saya akan memperbaiki: ____________________.

**Pengulangan berjarak:** Hari ke-3, jelaskan kembali beda VLOOKUP/HLOOKUP tanpa melihat catatan. Hari ke-7, buat ulang contoh tabel vertikal dan mendatar. Hari ke-14, tentukan strategi *sort/filter/lookup* pada tiga pertanyaan baru. Jadwalkan dari tanggal pertemuan sebenarnya.

## 🔑 6. KUNCI JAWABAN, PENJELASAN, DAN UMPAN BALIK (7 menit)

### Entrance Ticket — prasyarat Kelas VII

1. **Filter.** Syarat `Kelas = 7B` menyaring baris sehingga hanya data kelas itu yang tampil. Kekeliruan umum ialah memilih *sort* yang sekadar mengubah urutan.
2. **Sort menurun** pada kolom nilai menampilkan nilai tertinggi lebih dulu. Menggunakan *filter* tertentu juga mungkin jika syarat nilainya diketahui, tetapi itu belum menjawab tujuan menemukan yang tertinggi dari semua nilai.
3. **Judul kolom** menjaga arti dan hubungan data. Angka `85` bisa disalahartikan jika tidak diketahui apakah itu nilai tugas, nilai akhir, atau sesuatu yang lain.

### Lembar latihan

1. **Ilmu Pengetahuan Alam.** Cari `IPA` di kolom pertama rentang, temukan pada baris 3, kemudian baca kolom kedua pada baris yang sama. Kekeliruan umum ialah mengambil `Sains` dari kolom ketiga.
2. **HLOOKUP.** Kunci pencarian berada di **baris teratas** dan hasil diambil dari baris tertentu pada **kolom yang sama**. Kekeliruan umum ialah memilih berdasarkan nama fungsi tanpa memeriksa susunan tabel.
3. **Filter**, karena guru ingin menampilkan hanya baris yang memenuhi syarat kelas `7B`. *Sort* mengubah urutan sehingga baris kelas lain masih tampil.
4. **Koreksi pertama:** VLOOKUP mencari kunci pada **kolom pertama (paling kiri) dari rentang**. **Koreksi kedua:** `FALSE` berarti **cocok persis**, sedangkan `TRUE` mengizinkan kecocokan mendekati dan memerlukan perhatian pada pengurutan data. Kekeliruan umum ialah menyamakan nomor kolom hasil dengan kolom tempat mencari kunci.
5. **`#N/A`**, karena kode `SEN` tidak terdapat pada tabel rujukan dengan pencarian cocok persis. Periksa **ejaan kode** pada sel pencarian, lalu periksa apakah kode `SEN` memang perlu **ditambahkan** ke tabel rujukan. Jangan mengganti kodenya secara sembarang agar rumus tampak berhasil.

### Exit Ticket

1. **VLOOKUP** menelusuri kolom paling kiri dari atas ke bawah, **HLOOKUP** menelusuri baris teratas dari kiri ke kanan.
2. **FALSE** meminta pasangan dengan kode yang benar-benar sama, agar nama mata pelajaran yang dikembalikan sesuai kode.
3. Periksa penulisan kode dan ketersediaannya pada kolom/baris pencarian dalam tabel rujukan.

### Contoh penyelesaian soal terbuka

| Kode | Kegiatan |
| --- | --- |
| PRM | Pramuka |
| PMR | Palang Merah Remaja |
| FTS | Futsal |

Jika kunci di kolom paling kiri, bentuknya cocok untuk **VLOOKUP**. Kode `PMR` menghasilkan `Palang Merah Remaja`, sedangkan `MUS` tidak ditemukan. Tabel lain bisa benar jika susunan, pasangan data, dan penjelasannya konsisten.

---

### Panduan pelaksanaan singkat untuk guru

| Tahap | Waktu | Aktivitas siswa | Bukti belajar |
| --- | ---: | --- | --- |
| Entrance Ticket | 8 menit | Mengingat *sort*, *filter*, dan judul tabel | Tiga jawaban diagnostik |
| Peta konsep | 10 menit | Menghubungkan tujuan dengan strategi pencarian | Alasan pemilihan strategi |
| Materi dan simulasi | 30 menit | Menyusun kartu, menelusuri tabel, Brain Dump | Langkah pencarian dan catatan ingatan |
| Latihan campuran | 18 menit | Menggunakan informasi, mengkritik kesalahan | Lima jawaban beralasan |
| Refleksi dan Exit Ticket | 7 menit | Mengkalibrasi kemampuan dan mengingat lagi | Tiga jawaban dan warna pemahaman |
| Pembahasan | 7 menit | Memeriksa dan memperbaiki alasan | Koreksi diri |
| **Total** | **80 menit** | | |

**Catatan sumber dan adaptasi:** Buku Siswa *Informatika untuk SMP/MTs Kelas VIII (Edisi Revisi)*, Bab I hlm. 1–11 membahas pengantar data mentah, *sort/filter*, fungsi *lookup* vertikal-horizontal, arti rumus termasuk `FALSE`, serta simulasi *unplugged* (AD-K8-01). Pembagian 2 JP, contoh kode dan desain latihan di sini merupakan rancangan modul pertemuan pertama. Buku Guru Kelas VIII belum tersedia dalam kumpulan referensi proyek, sehingga alur ini diturunkan dari Buku Siswa dan panduan pembelajaran aktif proyek.
