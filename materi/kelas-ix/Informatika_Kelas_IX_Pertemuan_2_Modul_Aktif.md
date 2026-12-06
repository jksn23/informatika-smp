# 📘 Modul Pembelajaran Aktif Informatika SMP Kelas IX — Pertemuan 2

**Bab I:** Berpikir Komputasional dalam Analisis Data
**Topik pertemuan:** Struktur Data *Tree* Lanjutan — Mengenal Simpul Daun dan Menyusun Pohon Data (Misi Pohon Data)
**Alokasi:** 2 JP / 80 menit (rancangan satu pertemuan dari saran 16 JP untuk keseluruhan Bab I)
**Media:** Buku/catatan, kertas, pensil; berkas HTML interaktif `Informatika_IX_Pertemuan_2_Struktur_Tree_Interaktif.html` bersifat pilihan.
**Rujukan:** Buku Siswa Informatika Kelas IX Edisi Revisi, Bab I Subbab A "Struktur Data Tree" hlm. 7–9, dan Panduan Guru Bab I hlm. 44–45 dan 59.

> **Catatan perencanaan:** Buku Guru menyarankan total 16 JP untuk Bab I, tetapi tidak menetapkan batas materi setiap pertemuan. Pembagian Subbab A ke Pertemuan 1 (pengenalan *tree*), Pertemuan 2 (simpul daun, aturan *tree*, dan menyusun pohon), dan Pertemuan 3 (penelusuran *tree*) beserta alokasi 2 JP tiap pertemuan merupakan keputusan perancangan modul ini. Cerita Naya, diagram folder tugas sekolah, dan pembagian waktu pada modul ini dikembangkan dari bahan interaktif pendamping dan kegiatan "Ayo, Mengamati!" di buku.

## Tujuan pembelajaran dan indikator keberhasilan

Sesudah mengikuti kegiatan, siswa mampu:

1. Menjelaskan tiga ciri penting *tree* (satu *root*, tiap simpul selain *root* tepat satu *parent*, tidak ada putaran) dengan kalimat sendiri.
2. Menentukan simpul daun (*leaf*) pada sebuah *tree* dan menjelaskan cirinya: simpul yang tidak memiliki *child*.
3. Menyusun *tree* sederhana dari sekumpulan berkas dengan dasar pengelompokan yang jelas dan menjelaskan satu jalur pencariannya.
4. Memberikan contoh data bertingkat lain dari kehidupan sehari-hari serta menjelaskan dampaknya jika data tersebut tidak disusun sebagai *tree*.

**Kriteria cek diri:** Dapat menunjukkan *root*, *parent*, *child*, dan *leaf* pada diagram apa pun, menjelaskan mengapa sebuah folder kosong tetap dapat menjadi *leaf*, serta menyusun *tree* empat berkas tanpa bantuan.

## ⏱️ 1. ENTRANCE TICKET — PENGUJIAN INGATAN AWAL (8 menit)

**Tutup buku dan catatan.** Jawab dulu berdasarkan ingatan. Tidak perlu khawatir jika ada bagian yang terlupa.

1. **Pengulangan Pertemuan 1:** Pada contoh *tree* `SEKOLAH` di pertemuan lalu, tuliskan jalur dari *root* menuju `Nilai-IX.csv`. Sebutkan juga *parent* dari `KELAS IX`.
2. **Pengulangan Kelas VIII — fungsi spreadsheet:** Pada *spreadsheet*, fungsi `MATCH` dipakai untuk apa? Berikan satu contoh singkat penggunaannya.

**Ruang jawaban singkat:**

1. ..............................................................................
2. ..............................................................................

## 🎯 2. PETA KONSEP DAN HUBUNGAN ANTARIDE (12 menit)

```text
BERPIKIR KOMPUTASIONAL UNTUK MENGATUR DATA
└── Struktur data tree (Pertemuan 1: pengenalan)
    ├── Root → simpul paling atas, tidak punya parent
    ├── Parent → simpul induk (hubungan LANGSUNG)
    ├── Child → simpul anak (hubungan LANGSUNG)
    ├── Leaf → simpul tanpa child  ← FOKUS HARI INI
    ├── Tiga aturan tree  ← FOKUS HARI INI
    │   ├── Satu root
    │   ├── Tiap simpul selain root tepat satu parent
    │   └── Tidak ada putaran, semua simpul terhubung ke root
    └── Menyusun tree sendiri (kasus Naya)  ← FOKUS HARI INI
        ↓
    LANJUTAN → Pertemuan 3: menelusuri jalur dan aturan pada tree
```

**Mengapa penting?** Bayangkan Naya yang menyimpan berkas `Puisi`, `Laporan energi`, `Pecahan`, dan `Fotosintesis` dalam satu tempat yang sama. Besok ia harus mengumpulkan `Laporan energi`, tetapi berkas itu terselip di antara foto dan berkas lain. Jika berkas dikelompokkan ke folder mata pelajaran di bawah satu folder utama, Naya tahu persis cabang mana yang harus dibuka — dan ia juga tahu kapan sebuah folder sudah menjadi ujung pencarian.

**Pertanyaan pemantik:** Jika kamu menjadi Naya, apa yang akan kamu lakukan agar `Laporan energi` mudah ditemukan kembali besok? Diskusikan dalam pasangan dan tuliskan idemu.

## 📖 3. MATERI INTI DAN BRAIN DUMP (25 menit)

### A. Tiga aturan yang membuat sebuah gambar layak disebut *tree*

Tidak semua gambar bercabang adalah *tree*. Sebuah susunan disebut *tree* jika memenuhi tiga aturan berikut:

1. **Satu *root*.** Hanya ada satu simpul awal yang tidak memiliki *parent*. Pada contoh kita: `Tugas sekolah`.
2. **Tiap simpul selain *root* tepat satu *parent*.** Setiap simpul lain memiliki persis satu induk langsung. Tidak boleh tidak punya induk, tidak boleh punya dua induk.
3. **Tidak ada putaran dan semua simpul terhubung ke *root*.** Dari *root* kita dapat mencapai simpul mana pun dengan mengikuti garis, dan tidak ada jalan yang kembali ke simpul awal.

Tiga aturan ini juga berarti: hubungan pada *tree* selalu **bertingkat** dan selalu dapat ditelusuri dari atas ke bawah.

### B. Simpul daun (*leaf*): ujung pencarian

**Leaf adalah simpul yang tidak memiliki *child*.** Itu satu-satunya ciri yang perlu diperiksa. Perhatikan tiga hal yang sering membuat orang terkecoh:

- **Folder kosong dapat menjadi *leaf*.** Folder `Matematika` yang masih kosong tetap *leaf*, karena ia tidak memiliki *child*. *Leaf* tidak harus berupa berkas.
- ***Leaf* tidak harus berada di tingkat paling dalam.** Sebuah *leaf* dapat berada di tingkat yang lebih tinggi daripada simpul lain yang masih memiliki anak. Yang menentukan adalah ketiadaan *child*, bukan kedalaman posisinya.
- **Posisi gambar tidak menentukan hubungan.** *Tree* biasa digambar dengan *root* di atas, tetapi yang menentukan hubungan adalah **garis penghubungnya**, bukan letak titik pada gambar.

Pada Gambar 1.5 di buku, contoh simpul *leaf* adalah C, D, E, dan F — semuanya simpul tanpa *child*.

### C. Satu simpul dapat memiliki dua peran

`IPA` adalah *child* dari `Tugas sekolah`, sekaligus *parent* dari `Laporan energi`. Istilah *parent* dan *child* menggambarkan **hubungan langsung** antara dua simpul, bukan semua simpul yang berada di atas atau di bawahnya. Karena itu `Tugas sekolah` **bukan** *parent* langsung dari `Laporan energi` — di antara keduanya masih ada `IPA`.

### D. Menyusun pohon sendiri: kasus Naya

Naya memiliki empat berkas: `Laporan energi` dan `Fotosintesis` (tugas IPA), `Pecahan` (tugas Matematika), dan `Puisi` (tugas Bahasa Indonesia). Susunan yang membantunya:

```text
Tugas sekolah                        ← root
├── IPA                              ← parent bagi Laporan energi & Fotosintesis
│   ├── Laporan energi               ← leaf (berkas)
│   └── Fotosintesis                 ← leaf (berkas)
├── Matematika                       ← parent bagi Pecahan
│   └── Pecahan                      ← leaf (berkas)
└── Bahasa Indonesia                 ← parent bagi Puisi
    └── Puisi                        ← leaf (berkas)
```

**Catatan:** Pada susunan di atas, `Matematika` memiliki satu *child* (`Pecahan`) sehingga bukan *leaf*. Bandingkan dengan folder `Matematika` yang masih kosong pada contoh di Bagian B — folder yang sama dapat menjadi *leaf* atau bukan, tergantung apakah ia memiliki *child*.

Untuk menemukan `Laporan energi`, ikuti jalur **Tugas sekolah → IPA → Laporan energi**. Dasar pengelompokan pada kasus ini adalah mata pelajaran. Pada kasus lain dasarnya dapat berbeda, misalnya berdasarkan tanggal — yang penting konsisten dengan kebutuhan.

### E. Ayo, Mengamati! — contoh *tree* di sekitarmu

Buku mengajakmu mencari contoh penyimpanan data lain yang biasa disusun sebagai *tree*, lalu mengamati dampaknya jika data tersebut **tidak** disusun sebagai *tree*. Contoh yang sudah dibahas di buku: struktur folder komputer dan struktur organisasi OSIS — jika hubungan ketua OSIS dan kepala sekolah tidak disimpan bertingkat, kita kehilangan informasi tentang siapa yang memiliki tingkat tertinggi.

**Coba langsung:** Pilih satu contoh dari kehidupanmu (misalnya album foto kegiatan, perpustakaan kelas, atau silsilah keluarga). Tuliskan minimal tiga tingkatnya, tentukan *root*, satu hubungan *parent–child*, dan satu *leaf*. Lalu tuliskan: apa kesulitan yang mungkin muncul jika hubungan bertingkat itu dihilangkan?

### 🧠 Brain Dump — Baca, tutup, ingat (5 menit di dalam alokasi materi)

1. Baca bagian A–E selama **2 menit**, kemudian **tutup materi**.
2. Dalam **2 menit**, tuliskan dari ingatan **tiga ciri penting *tree*** dan **satu contoh *leaf* yang bukan berkas**.
3. Buka kembali materi selama **1 menit**. Cocokkan ingatan dengan contoh dan tuliskan satu hal yang perlu diperbaiki.

> Jika sulit mengingat tanpa melihat catatan, teruskan mencoba dengan usaha yang wajar. Merasa agak berat saat mengingat adalah tanda otakmu sedang membangun ingatan jangka panjang.

## 🔀 4. LEMBAR LATIHAN TERACAK — INTERLEAVING (20 menit)

Kerjakan dengan urutan soal di bawah ini. **Empat soal membahas materi baru (80%)** dan **satu soal mengulang Pertemuan 1 (20%)**.

1. **Analisis konsep (baru):** Pada *tree* kasus Naya di Bagian D, tentukan *root*, *parent* dari `Laporan energi`, dan semua *leaf*. Jelaskan mengapa `Puisi` adalah *leaf* tetapi `IPA` bukan.
2. **Temukan kesalahan (baru):** Dimas berkata, "Semua *leaf* berada di tingkat paling bawah dan harus berupa berkas. Selain itu, `Tugas sekolah` adalah *parent* langsung dari `Laporan energi`." Temukan **dua kesalahan** dalam pernyataan tersebut, lalu perbaiki.
3. **Rancang dan beri alasan (baru):** Buat *tree* untuk album foto kegiatan sekolah dengan *root* `Album foto`, minimal dua kategori, dan minimal tiga foto. Tandai *root*, satu hubungan *parent–child*, serta satu *leaf*. Jelaskan alasan pengelompokan yang kamu pilih.
4. **Analisis aturan (baru):** Perhatikan diagram berikut. Simpul D terhubung langsung ke B **dan** ke C, sedangkan B dan C sama-sama *child* dari A. Apakah diagram ini masih sebuah *tree*? Jelaskan aturan mana yang dilanggar.

   ```text
   A
   ├── B ── D
   └── C ── D
   ```

5. **Flashback Pertemuan 1 — jalur folder (pengulangan):** Pada contoh *tree* `SEKOLAH`, tuliskan jalur dari *root* menuju `Jadwal-IX.pdf`. Jelaskan mengapa mengikuti jalur tersebut lebih terarah daripada memeriksa setiap folder secara acak.

## 🚦 5. REFLEKSI METAKOGNITIF DAN EXIT TICKET (5 menit)

**Sebelum membuka kunci**, tandai warna yang sesuai dengan kemampuanmu **menjelaskan tanpa catatan**.

- 🟢 **Hijau:** Saya bisa menjelaskan ciri *leaf*, tiga aturan *tree*, dan menyusun *tree* sendiri tanpa bantuan.
- 🟡 **Kuning:** Saya sudah memahami sebagian, tetapi masih ragu pada bagian: ____________________.
- 🔴 **Merah:** Saya belum bisa menjelaskan bagian berikut: ____________________.

**Exit Ticket — tanpa melihat catatan:**

1. Apa ciri simpul daun (*leaf*) pada sebuah *tree*?
2. Mengapa folder kosong dapat disebut *leaf*?
3. Kapan sebuah kumpulan data cocok disusun sebagai *tree*?

**Kalibrasi diri:** Setelah memeriksa pembahasan, saya dapat menjelaskan ____ dari 5 soal latihan beserta alasannya. Warna pemahaman saya sesudah pengecekan: _____. Satu tindakan perbaikan yang saya pilih: ____________________.

**Rencana *spaced review* setelah pertemuan 2:** Hari ke-3, jawab kembali soal nomor 1 tanpa catatan. Hari ke-7, gambar ulang *tree* kasus Naya dari ingatan. Hari ke-14, jelaskan ciri *leaf* dengan contoh yang berbeda dari modul ini. Gunakan hari relatif dari tanggal pelaksanaan nyata.

## 💡 6. KUNCI, PEMBAHASAN, DAN UMPAN BALIK (10 menit)

### Entrance Ticket — cek setelah berusaha mengingat

1. **Jalur:** `SEKOLAH → AKADEMIK → KELAS IX → Nilai-IX.csv`. **Parent dari `KELAS IX`:** `AKADEMIK`. **Kekeliruan umum:** melompati `KELAS IX` atau menyebut `SEKOLAH` sebagai *parent* langsung dari `Nilai-IX.csv`.
2. `MATCH` dipakai untuk mencari **posisi** sebuah nilai di dalam satu baris atau kolom (misalnya `=MATCH("Rabu", A2:A5, 0)` menghasilkan 2 jika "Rabu" berada pada posisi kedua). **Kekeliruan umum:** mengira `MATCH` menghasilkan isi sel — yang menghasilkan isi adalah `INDEX`.

### Lembar latihan — cek alasan, bukan hanya hasil

1. **Root:** `Tugas sekolah`. **Parent dari `Laporan energi`:** `IPA`. **Semua *leaf*:** `Laporan energi`, `Fotosintesis`, `Pecahan`, `Puisi`. `Puisi` adalah *leaf* karena tidak memiliki *child*, sedangkan `IPA` memiliki dua *child* (`Laporan energi` dan `Fotosintesis`). **Kekeliruan umum:** menganggap folder `Matematika` sebagai *leaf* — pada susunan Bagian D ia memiliki *child* `Pecahan`, jadi bukan *leaf*.
2. **Kesalahan pertama:** *Leaf* tidak harus berada di tingkat paling bawah dan tidak harus berupa berkas — folder kosong pun dapat menjadi *leaf* karena cirinya hanya ketiadaan *child*. **Kesalahan kedua:** `Tugas sekolah` **bukan** *parent* langsung dari `Laporan energi`; *parent* langsungnya adalah `IPA`, karena *parent* berarti hubungan langsung. **Kekeliruan umum:** menilai *parent* dari jarak gambar, bukan dari garis penghubung.
3. **Contoh jawaban:**

   ```text
   Album foto
   ├── Lomba
   │   ├── foto-lomba-1.jpg
   │   └── foto-lomba-2.jpg
   └── Wisata
       └── foto-pantai.jpg
   ```

   `Album foto` ialah *root*, `Lomba` ialah *parent* dari `foto-lomba-1.jpg`, `foto-pantai.jpg` ialah *child* sekaligus *leaf*. Pengelompokan dapat berbeda (misalnya berdasarkan tanggal) sepanjang hubungan dan alasannya logis.
4. **Bukan *tree*.** Simpul D memiliki **dua *parent*** (B dan C), sehingga melanggar aturan "tiap simpul selain *root* tepat satu *parent*". Pada *tree*, setiap simpul hanya boleh dihubungkan ke satu induk langsung. **Kekeliruan umum:** mengira yang penting hanya bentuknya bercabang, padahal aturan satu *parent* adalah syarat *tree*.
5. **Jalur:** `SEKOLAH → AKADEMIK → KELAS IX → Jadwal-IX.pdf`. Penelusuran bertahap memakai informasi hierarki untuk menentukan cabang yang harus dibuka, sehingga tidak perlu memeriksa folder lain. **Kekeliruan umum:** memeriksa folder secara acak tanpa mengikuti hubungan *parent–child*.

### Exit Ticket

1. *Leaf* adalah simpul yang **tidak memiliki *child***.
2. Karena ciri *leaf* hanya ketiadaan *child* — folder kosong tidak memiliki *child*, sehingga ia *leaf* meskipun bukan berkas.
3. Saat data memiliki **hubungan bertingkat** yang perlu disusun atau ditelusuri, seperti folder, silsilah, atau struktur organisasi.

**Umpan balik Brain Dump:** Cek tiga pokok ingatan — satu *root*, tiap simpul selain *root* tepat satu *parent*, serta *leaf* tanpa *child* — ditambah satu contoh *leaf* yang bukan berkas. Jika ada yang terlewat, tutup materi dan coba ingat lagi setelah jeda singkat.

---

### Panduan singkat pelaksanaan untuk guru

| Tahap | Waktu | Aksi siswa | Bukti belajar |
| --- | --- | --- | --- |
| Entrance Ticket | 8 menit | Mengingat jalur Pertemuan 1 dan fungsi `MATCH` | Dua jawaban diagnostik |
| Peta konsep & apersepsi | 12 menit | Menghubungkan *tree* dengan kasus Naya | Ide pengelompokan berkas |
| Materi, contoh, Brain Dump | 25 menit | Membaca singkat, menutup materi, mengingat tiga aturan dan ciri *leaf* | Tiga poin ingatan dan contoh *leaf* |
| Latihan teracak | 20 menit | Menganalisis, menemukan kesalahan, dan merancang *tree* | Lima jawaban beralasan |
| Metakognisi & Exit Ticket | 5 menit | Mengukur pemahaman berdasarkan ingatan | Tiga jawaban dan warna pemahaman |
| Umpan balik | 10 menit | Memeriksa alasan dan memperbaiki kesalahan | Koreksi diri |
| **Total** | **80 menit** | | |

**Penyesuaian akses:** Kegiatan dapat dikerjakan tanpa komputer dengan bagan di kertas. Guru dapat menggunakan berkas HTML interaktif pendamping saat perangkat tersedia (misi "Detektif simpul", "Ikuti jalur", "Arsitek folder", dan "Cek pemahaman").

**Jejak sumber:** Buku Siswa *Informatika untuk SMP/MTs Kelas IX* (Edisi Revisi, 2025), Bab I Subbab A hlm. 7–9 memuat pengertian *tree* sebagai pohon terbalik, Gambar 1.5 (B *parent* dari E; *leaf* C, D, E, F), Gambar 1.6 folder komputer, Gambar 1.7 struktur organisasi OSIS, dan kegiatan "Ayo, Mengamati!" tentang contoh *tree* dan dampaknya jika data tidak disusun sebagai *tree*. *Panduan Guru Informatika Kelas IX* (Edisi Revisi, 2025), Bab I hlm. 44–45 memuat tujuan pembelajaran Bab I dan hlm. 59 memuat petunjuk kegiatan "Ayo, Mengamati!". Cerita Naya, diagram folder tugas sekolah, soal latihan, dan pembagian waktu adalah pengembangan dari bahan interaktif pendamping Pertemuan 2.
