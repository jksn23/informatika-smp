# 📘 Modul Pembelajaran Aktif Informatika SMP Kelas IX — Pertemuan 1

**Bab I:** Berpikir Komputasional dalam Analisis Data  
**Topik pertemuan:** Mengorganisasi Data dengan Struktur Data *Tree* (Pohon)  
**Alokasi:** 2 JP / 80 menit (rancangan satu pertemuan dari saran 16 JP untuk keseluruhan Bab I)  
**Media:** Buku/catatan, kertas, pensil; komputer/HTML interaktif bersifat pilihan.  
**Rujukan:** Buku Siswa Informatika Kelas IX Edisi Revisi (2025) Bab I hlm. 1–9, dan Panduan Guru Bab I hlm. 44–59.

> **Catatan perencanaan:** Buku Guru menyarankan total 16 JP untuk Bab I, tetapi tidak menetapkan batas materi setiap pertemuan. Pembagian topik pengenalan *tree* ke pertemuan pertama dan alokasi 2 JP merupakan keputusan perancangan modul ini. Karena ini pertemuan pertama Kelas IX, soal pembuka mengambil prasyarat dari Kelas VIII sebagai asesmen diagnostik. Jadwal pengulangan berjarak dimulai setelah pertemuan ini.

## Tujuan pembelajaran dan indikator keberhasilan

Sesudah mengikuti kegiatan, siswa mampu:

1. Menjelaskan fungsi struktur data dan arti *tree* dengan kalimat sendiri.
2. Mengidentifikasi **root, parent, child, leaf**, serta hubungan bertingkat pada sebuah contoh.
3. Menelusuri jalur dari akar ke sebuah berkas dalam struktur folder.
4. Menyusun *tree* sederhana untuk mengelompokkan informasi sekolah dan menjelaskan alasannya.

**Kriteria cek diri:** Dapat memberi nama bagian *tree*, menemukan jalur berkas, serta memperbaiki satu contoh penempatan simpul yang keliru tanpa membaca kembali materi.

## ⏱️ 1. ENTRANCE TICKET — PENGUJIAN INGATAN AWAL (8 menit)

**Tutup buku dan catatan.** Jawab dulu berdasarkan ingatan. Ketiga pertanyaan ini menguji prasyarat dari kelas sebelumnya. Tidak perlu khawatir jika ada bagian yang terlupa.

1. Sebutkan **dua** dari empat unsur berpikir komputasional dan berikan contoh singkatnya.
2. Dalam struktur data **stack** (tumpukan), jika buku A diletakkan dulu dan buku B ditaruh di atasnya, buku mana yang diambil pertama bila kita hanya boleh mengambil dari atas? Jelaskan.
3. Ketika daftar nilai siswa disimpan dalam tabel, mengapa setiap nilai perlu ditempatkan pada baris dan kolom yang sesuai?

**Ruang jawaban singkat:**

1. ..............................................................................
2. ..............................................................................
3. ..............................................................................

## 🎯 2. PETA KONSEP DAN HUBUNGAN ANTARIDE (12 menit)

```text
BERPIKIR KOMPUTASIONAL UNTUK MENGATUR DATA
├── Pengetahuan dari kelas sebelumnya
│   ├── Dekomposisi → membagi masalah
│   ├── Abstraksi → memilih informasi penting
│   ├── Pengenalan pola → melihat hubungan yang berulang
│   └── Algoritma → urutan langkah menyelesaikan masalah
└── Struktur data → cara menyimpan dan mengatur informasi
    ├── List/stack → bentuk organisasi data yang sudah dikenal
    └── Tree (pembelajaran hari ini)
        ├── Root → simpul paling atas
        ├── Parent → simpul induk
        ├── Child → simpul anak
        └── Leaf → simpul tanpa anak
            ↓
        Berguna untuk hierarki folder, struktur organisasi, silsilah

LANJUTAN BAB I → Graph untuk hubungan jaringan → Visualisasi untuk analisis data
```

**Mengapa penting?** Bayangkan mencari berkas tugas di komputer dengan ribuan dokumen yang bercampur. Susunan folder bertingkat membantu kita mengetahui lokasi berkas, sedangkan struktur organisasi menjelaskan hubungan tanggung jawab antaranggota.

**Pertanyaan pemantik:** Mengapa folder `Kelas IX` sebaiknya berada di dalam folder `Akademik`, bukan diletakkan sembarang di antara berkas lain? Diskusikan dalam pasangan dan tuliskan alasannya.

## 📖 3. MATERI INTI DAN BRAIN DUMP (25 menit)

### A. Dari benda yang teratur menuju data yang teratur

Perhatikan rak di rumah. Piring, gelas, dan sendok umumnya disimpan di tempat berbeda agar mudah ditemukan. Komputer juga perlu mengatur informasi agar dapat dicari dan digunakan. **Struktur data** adalah cara mengorganisasi data dengan aturan tertentu.

Kita memilih struktur yang cocok dengan hubungan informasinya. Misalnya, data folder komputer dan struktur kepengurusan OSIS memiliki hubungan **bertingkat**, sehingga cocok digambarkan dengan *tree* atau struktur pohon.

### B. Kenali simpul pada tree

```text
SEKOLAH                             ← root (akar)
├── AKADEMIK                        ← parent bagi KELAS VIII & IX
│   ├── KELAS VIII                  ← leaf
│   └── KELAS IX                    ← parent bagi dua berkas
│       ├── Jadwal-IX.pdf           ← leaf
│       └── Nilai-IX.csv            ← leaf
└── KEGIATAN                        ← parent bagi OSIS
    └── OSIS                        ← leaf
```

**Simpul (*node*)** adalah satu unsur yang digambarkan dalam *tree*. **Root** ialah simpul teratas yang tidak memiliki induk. **Parent** ialah simpul yang memiliki anak, sedangkan **child** ialah simpul yang berada langsung di bawah induknya. **Leaf** ialah simpul yang tidak memiliki anak. Dalam *tree* berakar seperti contoh di atas, tiap simpul selain root memiliki tepat satu parent.

Satu simpul dapat memiliki dua peran. Misalnya, `KELAS IX` adalah **child** dari `AKADEMIK` sekaligus **parent** dari `Jadwal-IX.pdf` dan `Nilai-IX.csv`. Istilah tersebut menggambarkan **hubungan**, sehingga harus selalu dilihat dari posisi simpul yang dibandingkan.

### C. Menelusuri tree untuk mencari informasi

Untuk menemukan `Nilai-IX.csv`, ikuti jalur **SEKOLAH → AKADEMIK → KELAS IX → Nilai-IX.csv**. Tiap langkah mempersempit lokasi pencarian. Jika berkas disimpan pada cabang yang tidak sesuai, pengguna akan lebih sulit menemukannya.

**Coba langsung:** Buat satu *tree* untuk folder `KELAS` yang memiliki subfolder `TUGAS` dan `MATERI`, lalu tempatkan `latihan.txt` di dalam `TUGAS`. Tandai root, satu parent, dan satu leaf. Bandingkan hasilmu dengan teman.

### 🧠 Brain Dump — Baca, tutup, ingat (5 menit di dalam alokasi materi)

1. Baca bagian A–C selama **2 menit**, kemudian **tutup materi**.
2. Dalam **2 menit**, tuliskan dari ingatan **tiga ciri penting tree** dan sebuah jalur untuk menemukan `Nilai-IX.csv`.
3. Buka kembali materi selama **1 menit**. Cocokkan ingatan dengan contoh dan tuliskan satu hal yang perlu diperbaiki.

> Jika sulit mengingat tanpa melihat catatan, teruskan mencoba dengan usaha yang wajar. Periksa jawaban setelah selesai agar kesalahan segera diperbaiki.

## 🔀 4. LEMBAR LATIHAN TERACAK — INTERLEAVING (20 menit)

Kerjakan dengan urutan soal di bawah ini. **Empat soal membahas materi baru (80%)** dan **satu soal mengulang prasyarat Kelas VIII (20%)**.

1. **Analisis konsep (baru):** Pada contoh *tree* `SEKOLAH`, tentukan root, parent dari `KELAS IX`, dan dua leaf yang merupakan berkas. Jelaskan mengapa `KELAS IX` dapat menjadi parent sekaligus child.
2. **Studi kasus (baru):** Seorang siswa mencari `Jadwal-IX.pdf`. Tuliskan jalurnya dari root dan jelaskan mengapa mengikuti jalur tersebut lebih terarah daripada memeriksa setiap folder secara acak.
3. **Flashback Kelas VIII — stack (pengulangan):** Tiga map tugas A, B, dan C ditumpuk berurutan dari bawah ke atas. Jika hanya boleh mengambil map paling atas, urutan pengambilan yang benar bagaimana? Mengapa aturan ini berbeda dari mencari berkas menggunakan *tree*?
4. **Temukan kesalahan (baru):** Santi berkata, “Simpul `Nilai-IX.csv` adalah root karena berada di bagian paling bawah dan setiap leaf harus memiliki child.” Temukan **dua kesalahan** dalam pernyataan tersebut, lalu perbaiki.
5. **Rancang dan beri alasan (baru):** Buat *tree* untuk berkas kegiatan sekolah dengan root `SEKOLAH`, minimal dua subfolder, dan minimal tiga berkas. Tandai root, dua parent/child yang berhubungan, serta satu leaf. Jelaskan alasan penempatan berkas di cabangnya.

## 🚦 5. REFLEKSI METAKOGNITIF DAN EXIT TICKET (5 menit)

**Sebelum membuka kunci**, tandai warna yang sesuai dengan kemampuanmu **menjelaskan tanpa catatan**.

- 🟢 **Hijau:** Saya bisa menjelaskan root, parent, child, leaf, dan jalur pencarian berkas tanpa bantuan.
- 🟡 **Kuning:** Saya sudah memahami sebagian, tetapi masih ragu pada bagian: ____________________.
- 🔴 **Merah:** Saya belum bisa menjelaskan bagian berikut: ____________________.

**Exit Ticket — tanpa melihat catatan:**

1. Apa beda **root** dan **leaf**?
2. Tuliskan jalur menuju `Nilai-IX.csv`.
3. Kapan sebuah masalah cocok disajikan sebagai *tree*?

**Kalibrasi diri:** Setelah memeriksa pembahasan, saya dapat menjelaskan ____ dari 5 soal latihan beserta alasannya. Warna pemahaman saya sesudah pengecekan: _____. Satu tindakan perbaikan yang saya pilih: ____________________.

**Rencana *spaced review* setelah pertemuan 1:** Hari ke-3, jawab kembali soal nomor 1 tanpa catatan. Hari ke-7, gambar ulang *tree* folder sekolah dari ingatan. Hari ke-14, jelaskan perbedaan kegunaan struktur *stack* dan *tree* lewat contoh berbeda. Gunakan hari relatif dari tanggal pelaksanaan nyata.

## 💡 6. KUNCI, PEMBAHASAN, DAN UMPAN BALIK (10 menit)

### Entrance Ticket — cek setelah berusaha mengingat

1. Contoh jawaban: **dekomposisi** memecah tugas besar menjadi bagian kecil, **abstraksi** memilih informasi relevan, **pengenalan pola** menemukan kesamaan, **algoritma** menyusun langkah yang dapat diikuti. Dua jawaban tepat dengan contoh yang sesuai sudah cukup.
2. **B**, karena tumpukan mengikuti prinsip **LIFO** (*last in, first out*): item paling terakhir ditaruh akan diambil terlebih dahulu jika akses hanya melalui bagian atas.
3. Posisi baris dan kolom yang benar menjaga pasangan **nama siswa, mata pelajaran, dan nilainya**, sehingga data tidak tertukar saat dianalisis. Kesalahan umum ialah mengira data tetap bermakna meskipun labelnya dipindah-pindah.

### Lembar latihan — cek alasan, bukan hanya hasil

1. **Root:** `SEKOLAH`. **Parent dari KELAS IX:** `AKADEMIK`. **Dua leaf berupa berkas:** `Jadwal-IX.pdf` dan `Nilai-IX.csv`. `KELAS IX` adalah child dari `AKADEMIK` sekaligus parent untuk berkas di bawahnya. **Kekeliruan umum:** menganggap satu simpul hanya boleh berperan sebagai parent atau child.
2. **Jalur:** `SEKOLAH → AKADEMIK → KELAS IX → Jadwal-IX.pdf`. Penelusuran bertahap memakai informasi hierarki untuk menentukan cabang yang harus dibuka. **Kekeliruan umum:** melompati `KELAS IX` sehingga hubungan letak berkas menjadi keliru.
3. **Urutan:** C → B → A. *Stack* menentukan urutan akses dari bagian teratas, sedangkan *tree* mengorganisasi data melalui **hubungan parent–child** dan ditelusuri mengikuti cabang. **Kekeliruan umum:** mengira semua struktur data mengikuti aturan LIFO.
4. **Kesalahan pertama:** `Nilai-IX.csv` adalah **leaf**, sedangkan root-nya `SEKOLAH`. **Kesalahan kedua:** leaf **tidak memiliki child**. Letak gambar atas atau bawah saja tidak cukup untuk menetapkan root, yang penting adalah hubungan induknya.
5. **Contoh jawaban:**

   ```text
   SEKOLAH
   ├── AKADEMIK
   │   ├── jadwal.pdf
   │   └── materi.txt
   └── EKSTRAKURIKULER
       └── daftar-anggota.csv
   ```

   `SEKOLAH` ialah root, `AKADEMIK` ialah parent dari `jadwal.pdf`, `jadwal.pdf` ialah child sekaligus leaf. `EKSTRAKURIKULER` parent dari `daftar-anggota.csv`. Penempatan dapat berbeda sepanjang hubungan dan alasannya logis.

### Exit Ticket

1. Root ialah simpul paling atas yang tidak punya parent, sedangkan leaf ialah simpul tanpa child.
2. `SEKOLAH → AKADEMIK → KELAS IX → Nilai-IX.csv`.
3. Saat informasi memiliki **hubungan bertingkat** yang perlu disusun atau ditelusuri, seperti folder, silsilah, atau struktur organisasi.

**Umpan balik Brain Dump:** Cek tiga pokok ingatan — *tree* untuk hierarki, hubungan root/parent/child/leaf, serta jalur root menuju berkas. Jika ada yang terlewat, tutup materi dan coba ingat lagi setelah jeda singkat.

---

### Panduan singkat pelaksanaan untuk guru

| Tahap | Waktu | Aksi siswa | Bukti belajar |
| --- | ---: | --- | --- |
| Entrance Ticket | 8 menit | Mengingat konsep kelas sebelumnya | Tiga jawaban diagnostik |
| Peta konsep & apersepsi | 12 menit | Menghubungkan struktur data dengan contoh nyata | Alasan pengelompokan folder |
| Materi, contoh, Brain Dump | 25 menit | Membaca singkat, menutup materi, menggambar tree | Diagram dan tiga poin ingatan |
| Latihan teracak | 20 menit | Menganalisis, menelusuri, dan merancang tree | Lima jawaban beralasan |
| Metakognisi & Exit Ticket | 5 menit | Mengukur pemahaman berdasarkan ingatan | Tiga jawaban dan warna pemahaman |
| Umpan balik | 10 menit | Memeriksa alasan dan memperbaiki kesalahan | Koreksi diri |
| **Total** | **80 menit** | | |

**Penyesuaian akses:** Kegiatan dapat dikerjakan tanpa komputer dengan bagan di kertas. Guru dapat menggunakan berkas HTML interaktif pendamping saat perangkat tersedia.

**Jejak sumber:** Buku Siswa *Informatika untuk SMP/MTs Kelas IX* (Edisi Revisi, 2025), Bab I hlm. 1–9 memuat pengantar berpikir komputasional, analogi pengaturan benda, dan struktur data tree. *Panduan Guru Informatika Kelas IX* (Edisi Revisi, 2025), Bab I hlm. 44–59 memuat tujuan, alokasi total bab 16 JP, apersepsi, prasyarat, asesmen formatif awal, serta aktivitas pengenalan tree. Contoh folder dan pertanyaan pada modul ini dikembangkan untuk satu pertemuan.
