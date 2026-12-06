# 📘 Modul Pembelajaran Aktif Informatika SMP Kelas IX — Pertemuan 3

**Bab I:** Berpikir Komputasional dalam Analisis Data
**Topik pertemuan:** Penelusuran *Tree* — Menulis Jalur dan Mengikuti Aturan (Penjelajah Tree)
**Alokasi:** 2 JP / 80 menit (rancangan satu pertemuan dari saran 16 JP untuk keseluruhan Bab I)
**Media:** Buku/catatan, kertas, pensil; berkas HTML interaktif `Informatika_IX_Pertemuan_3_Penelusuran_Tree (1).html` bersifat pilihan.
**Rujukan:** Buku Siswa Informatika Kelas IX Edisi Revisi, Bab I Subbab A hlm. 10–14 (Aktivitas "Membuat Struktur Data Tree dari Kasus Sederhana" dan "Melakukan Penelusuran Aturan pada Struktur Data Tree"), dan Panduan Guru Bab I hlm. 58–63.

> **Catatan perencanaan:** Buku Guru menyarankan total 16 JP untuk Bab I, tetapi tidak menetapkan batas materi setiap pertemuan. Pembagian Subbab A ke Pertemuan 1 (pengenalan *tree*), Pertemuan 2 (simpul daun, aturan *tree*, menyusun pohon), dan Pertemuan 3 (penelusuran jalur dan aturan) beserta alokasi 2 JP tiap pertemuan merupakan keputusan perancangan modul ini. Model labirin air sembilan simpul pada modul ini adalah model sederhana yang dikembangkan dari prinsip Gambar 1.8–1.9 di buku, bukan salinan gambar tersebut — lihat "Jejak sumber" di akhir modul. Kasus Sari pada bahan interaktif diganti dengan kasus latihan baru yang kondisinya ditulis lengkap di modul ini.

## Tujuan pembelajaran dan indikator keberhasilan

Sesudah mengikuti kegiatan, siswa mampu:

1. Menuliskan jalur dari *root* menuju simpul tujuan dengan notasi panah (misalnya A → B → C) tanpa melompati hubungan.
2. Menentukan waktu pengisian tiap ruang pada model labirin air dan menjelaskan pengisian yang terjadi bersamaan pada cabang yang berbeda.
3. Menelusuri pertanyaan "ya/tidak" pada *tree* keputusan sampai ke daun dan membedakan "data belum diketahui" dari "tidak".
4. Menyusun *tree* keputusan sederhana (2–3 pertanyaan) untuk satu persoalan sehari-hari dan mengujinya dengan dua contoh.

**Kriteria cek diri:** Dapat menuliskan jalur apa pun dari *root* tanpa melompat, menghitung waktu labirin tanpa menjumlahkan semua ruang, serta menelusuri satu kasus "boleh main" sampai keputusan sambil menyebut kondisi yang diperiksa di tiap simpul.

## ⏱️ 1. ENTRANCE TICKET — PENGUJIAN INGATAN AWAL (8 menit)

**Tutup buku dan catatan.** Jawab dulu berdasarkan ingatan. Tidak perlu khawatir jika ada bagian yang terlupa.

1. **Pengulangan Pertemuan 2:** Apa ciri simpul daun (*leaf*) pada sebuah *tree*? Berikan satu contoh *leaf* yang bukan berkas.
2. **Pengulangan Pertemuan 1:** Pada contoh *tree* `SEKOLAH`, simpul mana yang menjadi *parent* dari `KELAS IX`, dan simpul mana yang menjadi *child* dari `AKADEMIK`?

**Ruang jawaban singkat:**

1. ..............................................................................
2. ..............................................................................

## 🎯 2. PETA KONSEP DAN HUBUNGAN ANTARIDE (12 menit)

```text
BERPIKIR KOMPUTASIONAL UNTUK MENGATUR DATA
└── Struktur data tree (Pertemuan 1–2: istilah, aturan, menyusun pohon)
    └── PENELUSURAN TREE  ← FOKUS HARI INI
        ├── Jalur (path) → rangkaian simpul yang dihubungkan ruas
        │   ├── Ditulis dengan panah: A → B → C
        │   └── Satu jalur dari root ke tiap simpul
        ├── Tree jalur → menjawab "Lewat mana untuk sampai ke ...?"
        │   └── Contoh: mencari berkas, labirin air
        └── Tree keputusan → menjawab "Bolehkah ...?"
            ├── Simpul berisi pertanyaan, cabang berisi jawaban ya/tidak
            ├── Daun berisi keputusan
            └── Data belum diketahui ≠ tidak
                ↓
    LANJUTAN → Pertemuan 4: graph untuk hubungan yang tidak bertingkat
```

**Mengapa penting?** Bayangkan kamu mencari tugas pada folder komputer. Kamu membuka `Tugas → Informatika → Bab 1 → Catatan`. Urutan ini adalah sebuah **jalur**: rangkaian simpul yang dihubungkan oleh ruas. Kamu mengikuti hubungan yang tersedia agar sampai pada tujuan — dan jika satu aturan harus dicek sebelum memutuskan sesuatu, kamu juga mengikuti cabang demi cabang sampai keputusannya terbaca. Tanpa jejak yang tertulis, jawabanmu tidak dapat diperiksa orang lain.

**Pertanyaan pemantik:** Mengapa kita tidak boleh berpindah ke simpul lain hanya karena letaknya berdekatan pada gambar? Diskusikan dalam pasangan dan tuliskan alasanmu.

## 📖 3. MATERI INTI DAN BRAIN DUMP (25 menit)

### A. Menulis jalur: ikuti ruas, jangan melompat

Sebuah **jalur** adalah rangkaian simpul yang dihubungkan oleh ruas. Untuk menuliskan jalur dari A ke C pada pohon folder berikut, ikuti hubungan yang tersedia:

```text
A
├── B
│   ├── D
│   └── E
└── C
```

A terhubung ke B dan C; B terhubung ke D dan E. Jalur dari A ke E ditulis **A → B → E**. Jalur dari A ke C ditulis **A → C** — karena A terhubung langsung ke C, tidak perlu melewati B.

Cara menelusuri *tree* yang benar:

1. **Kenali tujuan.** Simpul apa yang dicari atau keputusan apa yang dibutuhkan?
2. **Mulai dari *root*.** Baca simpul dan informasi yang tersedia.
3. **Ikuti hubungan yang sah.** Untuk aturan keputusan, pilih cabang sesuai jawaban kondisinya.
4. **Catat jejak.** Tulis simpul yang dilewati dan alasan memilih cabang.
5. **Periksa titik berhenti.** Tujuan atau daun sudah tercapai? Jika informasi kurang, berhenti dan minta datanya.

Pada *tree* yang dipakai di pertemuan ini, **setiap simpul memiliki satu jalur dari *root***. Hubungan ditentukan oleh ruas yang menghubungkan simpul, **bukan** kedekatan posisinya pada gambar — letak gambar dapat berubah tanpa mengubah hubungan *tree*.

### B. Labirin air: cabang yang berbeda terisi bersamaan

Buku mengajak kita membuat *tree* dari kasus labirin air (Gambar 1.8–1.9): air dari sumber mengalir hanya ke ruangan kosong di sebelah ruangan yang sudah terisi, dan setiap ruangan membutuhkan **1 jam** untuk terisi penuh. Modul ini memakai model sederhana sembilan simpul yang dikembangkan dari prinsip tersebut:

```text
A (sumber air, penuh pada jam ke-0)
├── B ── E
│   └── F
├── C ── G
└── D ── H ── I
```

Hubungan lengkap: A→B, A→C, A→D, B→E, B→F, C→G, D→H, H→I. Satu hubungan dari induk ke anak menambah **1 jam** pada model ini.

**Jalur dari A ke I adalah A → D → H → I, dan I penuh pada jam ke-3** — tiga hubungan dari sumber, masing-masing 1 jam. Perhatikan pengisian bersamaan:

| Jam | Ruang yang baru penuh |
| --- | --- |
| Jam ke-0 | A (sumber) |
| Jam ke-1 | B, C, D |
| Jam ke-2 | E, F, G, H |
| Jam ke-3 | I |

Semua ruang penuh pada **jam ke-3**, bukan jam ke-8. Kesalahan yang paling umum adalah menjumlahkan semua ruang (8 ruang selain A menjadi 8 jam) — padahal ruang pada cabang yang berbeda terisi **bersamaan**. Yang menentukan waktu adalah **panjang jalur terdalam**, bukan banyaknya ruang. Sebagai contoh lain, F penuh pada jam ke-2 melalui jalur A → B → F.

### C. Tree keputusan: "Bolehkah bermain?"

*Tree* juga dapat menyimpan **aturan**. Pada *tree* keputusan, simpul berisi pertanyaan, cabangnya berisi jawaban, dan daunnya berisi keputusan. Buku memakai aturan "boleh main" (Gambar 1.10–1.11):

```text
Apakah hari libur?
├── Ya → Apakah cuaca cerah?
│   ├── Tidak → TIDAK BOLEH MAIN
│   └── Ya → Sudah mengerjakan pekerjaan rumah?
│       ├── Tidak → TIDAK BOLEH MAIN
│       └── Ya → Sudah mendapat izin orang tua?
│           ├── Tidak → TIDAK BOLEH MAIN
│           └── Ya → BOLEH MAIN
└── Tidak → Apakah waktu istirahat?
    ├── Tidak → TIDAK BOLEH MAIN
    └── Ya → Apakah cuaca cerah?
        ├── Tidak → TIDAK BOLEH MAIN
        └── Ya → Sudah mengerjakan pekerjaan rumah?
            ├── Tidak → TIDAK BOLEH MAIN
            └── Ya → Sudah mendapat izin orang tua?
                ├── Tidak → TIDAK BOLEH MAIN
                └── Ya → BOLEH MAIN
```

**Dua hal yang tidak boleh tertukar:**

- **"Ya" tidak selalu berarti boleh.** Jawaban "ya" hanya berarti kondisi pada pertanyaan itu terpenuhi. Keputusan baru dibaca setelah sampai pada daun.
- **"Data belum diketahui" berbeda dari "tidak".** Jika fakta yang dibutuhkan belum tersedia, berhenti dan minta datanya — jangan menebak.

**Telusuri tiga pernyataan dari buku:**

- **Desi** — sudah meminta izin, hari Minggu, hujan lebat. Libur = ya → cerah = tidak → **tidak boleh main**. Data izin tidak perlu diperiksa karena jalur sudah berakhir pada cuaca.
- **Amir** — hari libur yang cerah, orang tua sudah mengizinkan, belum mengerjakan PR. Libur = ya → cerah = ya → PR selesai = tidak → **tidak boleh main**. Tidak perlu melanjutkan ke izin.
- **Roni** — Kamis sore, cuaca cerah, sudah pulang sekolah dan sudah mengerjakan tugas. Libur = tidak → perlu data **waktu istirahat**. Cerita belum memastikan waktu istirahat dan izin orang tua. Jika istirahat = tidak, berakhir pada tidak boleh main. Jika istirahat = ya, lanjut cerah = ya → PR = ya → perlu data izin. Jadi Roni **belum dapat diputuskan** — dan itu jawaban yang benar, bukan tebakan.

> **Catatan kejujuran sumber:** Pada contoh daftar kondisi Pernyataan 1 di buku (hlm. 13) tertulis "Cuaca cerah: tidak", padahal cerita Roni menyebut cuaca cerah. Modul ini memakai fakta cerita (**cerah = ya**), sesuai koreksi pada bahan interaktif pendamping.

### D. Membuat tree keputusan sendiri: pilah sampah

Buku mengajak kita mengembangkan *tree* serupa untuk menentukan cara terbaik menangani sampah sekolah agar ramah lingkungan (hlm. 14). Contoh aturan dari buku:

1. Apakah sampahnya organik? Ya → Apakah bisa dijadikan kompos? Ya → Masukkan ke komposter. Tidak → Buang ke tempat sampah organik. Tidak → lanjut ke pertanyaan berikutnya.
2. Apakah sampahnya anorganik? Ya → Apakah bisa didaur ulang (plastik, kertas, logam)? Ya → Pisahkan untuk didaur ulang. Tidak → Masukkan ke tempat sampah anorganik.
3. Apakah sampah berbahaya (baterai, obat kedaluwarsa)? Ya → Simpan di wadah khusus dan bawa ke tempat penampungan limbah B3. Tidak → Buang sesuai jenisnya.

**Coba langsung (kelompok kecil):** Buat *tree* kecil dengan 2–3 pertanyaan dan cabang berlabel ya/tidak. Gunakan contoh daun kering, botol plastik bersih yang diterima bank sampah, dan bungkus makanan berminyak yang tidak diterima daur ulang — sesuaikan dengan fasilitas sekolahmu. Uji sedikitnya dua contoh dan jelaskan hasilnya. Jika memakai contoh baterai bekas, cukup laporkan kepada guru agar ditangani orang dewasa.

### 🧠 Brain Dump — Baca, tutup, ingat (5 menit di dalam alokasi materi)

1. Baca bagian A–D selama **2 menit**, kemudian **tutup materi**.
2. Dalam **2 menit**, tuliskan dari ingatan **urutan penelusuran** (lima langkah di Bagian A) dan **beda akar dan daun**.
3. Buka kembali materi selama **1 menit**. Cocokkan ingatan dengan contoh dan tuliskan satu hal yang perlu diperbaiki.

> Jika sulit mengingat tanpa melihat catatan, teruskan mencoba dengan usaha yang wajar. Merasa perlu berpikir keras saat mengingat itu wajar — otakmu sedang membangun ingatan jangka panjang.

## 🔀 4. LEMBAR LATIHAN TERACAK — INTERLEAVING (20 menit)

Kerjakan dengan urutan soal di bawah ini. **Empat soal membahas materi baru (80%)** dan **satu soal mengulang Pertemuan 2 (20%)**. Sebelum menjawab tiap soal, perkirakan berapa dari lima soal yang bisa kamu jawab tepat tanpa catatan.

1. **Analisis jalur (baru):** Pada pohon folder Bagian A (A terhubung ke B dan C; B terhubung ke D dan E), tuliskan jalur dari A ke D. Jelaskan mengapa jalur A → D **langsung** (tanpa melewati B) adalah salah.
2. **Studi kasus labirin (baru):** Temanmu berkata, "Semua ruang labirin butuh 8 jam untuk penuh karena ada 8 ruang selain A." Benar atau salah? Jelaskan dengan kelompok jam pada Bagian B, dan tuliskan jalur serta waktu penuhnya ruang F.
3. **Penerapan keputusan (baru):** Kasus latihan — Hari ini hari libur, cuaca cerah, pekerjaan rumah sudah selesai, tetapi kamu belum meminta izin orang tua. Telusuri aturan "boleh main" pada Bagian C sampai ke daun dan tuliskan kondisi yang kamu periksa di tiap simpul. Bolehkah bermain?
4. **Data yang hilang (baru):** Pada kasus Roni di Bagian C, fakta apa saja yang belum tersedia? Mengapa kita tidak boleh langsung menyimpulkan "boleh main" dari fakta bahwa Roni sudah mengerjakan tugas dan cuaca sedang cerah?
5. **Flashback Pertemuan 2 — simpul daun (pengulangan):** Pada *tree* kasus Naya (Tugas sekolah → IPA → Laporan energi/Fotosintesis; Tugas sekolah → Matematika → Pecahan; Tugas sekolah → Bahasa Indonesia → Puisi), sebutkan dua simpul daun dan ciri yang kamu periksa untuk menentukannya.

## 🚦 5. REFLEKSI METAKOGNITIF DAN EXIT TICKET (5 menit)

**Sebelum membuka kunci**, tandai warna yang sesuai dengan kemampuanmu **menjelaskan tanpa catatan**.

- 🟢 **Hijau:** Saya bisa menuliskan jalur apa pun, menghitung waktu labirin, dan menelusuri aturan sampai keputusan tanpa bantuan.
- 🟡 **Kuning:** Saya sudah memahami sebagian, tetapi masih ragu pada bagian: ____________________.
- 🔴 **Merah:** Saya belum bisa menjelaskan bagian berikut: ____________________.

**Exit Ticket — tanpa melihat catatan:**

1. Dalam pohon folder, A terhubung ke B dan B terhubung ke C. Bagaimana kamu menuliskan jalur dari A ke C?
2. Pada labirin air Bagian B, kapan ruang I penuh? Mengapa bukan jam ke-8?
3. Apa yang harus kamu lakukan saat data yang dibutuhkan untuk memutuskan belum tersedia?

**Kalibrasi diri:** Bandingkan perkiraan jumlah jawaban benar sebelum latihan dengan hasil setelah memeriksa pembahasan. Saya memperkirakan ____ dari 5 soal, hasil sebenarnya ____. Warna pemahaman saya sesudah pengecekan: _____. Satu tindakan perbaikan yang saya pilih: ____________________.

**Rencana *spaced review* setelah pertemuan 3:** Hari ke-3, tuliskan jalur A → I tanpa catatan. Hari ke-7, telusuri satu kasus "boleh main" baru sampai keputusan. Hari ke-14, jelaskan perbedaan *tree* jalur dan *tree* keputusan dengan contoh berbeda. Gunakan hari relatif dari tanggal pelaksanaan nyata.

## 💡 6. KUNCI, PEMBAHASAN, DAN UMPAN BALIK (10 menit)

### Entrance Ticket — cek setelah berusaha mengingat

1. *Leaf* adalah simpul yang **tidak memiliki *child***. Contoh *leaf* yang bukan berkas: folder kosong (misalnya folder `Matematika` yang masih kosong pada Pertemuan 2).
2. *Parent* dari `KELAS IX` adalah `AKADEMIK`; *child* dari `AKADEMIK` adalah `KELAS VIII` dan `KELAS IX`. **Kekeliruan umum:** menyebut `SEKOLAH` sebagai *parent* langsung dari `KELAS IX` — *parent* berarti hubungan langsung.

### Lembar latihan — cek alasan, bukan hanya hasil

1. **Jalur A ke D: A → B → D.** Jalur langsung A → D salah karena A tidak terhubung langsung ke D — tidak ada ruas A–D. Satu-satunya jalan adalah melalui B. **Kekeliruan umum:** melompati simpul tengah karena letaknya tampak berdekatan pada gambar.
2. **Salah.** Semua ruang penuh pada **jam ke-3**, bukan jam ke-8. Jam ke-1: B, C, D. Jam ke-2: E, F, G, H. Jam ke-3: I. Cabang yang berbeda terisi bersamaan, jadi yang menentukan waktu adalah panjang jalur terdalam (3 hubungan), bukan banyaknya ruang. **F penuh pada jam ke-2** melalui jalur A → B → F. **Kekeliruan umum:** menjumlahkan semua ruang menjadi 8 jam.
3. **Tidak boleh main.** Jejak: libur = ya → cerah = ya → PR selesai = ya → izin orang tua = tidak → **tidak boleh main**. **Kekeliruan umum:** berhenti pada PR dan menyimpulkan boleh main tanpa memeriksa izin — keputusan baru dibaca setelah sampai pada daun.
4. **Fakta yang belum tersedia: waktu istirahat dan izin orang tua.** Cerita hanya memastikan hari Kamis sore, cuaca cerah, dan PR sudah selesai. Karena libur = tidak, simpul berikutnya adalah waktu istirahat — tanpa data itu jalur tidak dapat dilanjutkan. "Sudah mengerjakan tugas" dan "cuaca cerah" saja tidak cukup, karena keduanya berada pada cabang yang baru diperiksa setelah waktu istirahat diketahui. **Kekeliruan umum:** menganggap "belum diketahui" sama dengan "tidak" — padahal keduanya berbeda: yang satu menuntut data, yang satu menutup jalur.
5. **Dua *leaf* (pilih dua):** `Laporan energi`, `Fotosintesis`, `Pecahan`, atau `Puisi`. Ciri yang diperiksa: simpul tersebut **tidak memiliki *child***. `IPA` bukan *leaf* karena memiliki dua *child*; `Matematika` pada susunan ini bukan *leaf* karena memiliki *child* `Pecahan`.

### Exit Ticket

1. **A → B → C**, karena langkah A ke B dan B ke C sama-sama mempunyai ruas.
2. I penuh pada **jam ke-3** (A → D → H → I, tiga hubungan × 1 jam). Bukan jam ke-8 karena cabang yang berbeda terisi bersamaan.
3. **Berhenti dan minta datanya** — jangan menebak. Tuliskan informasi apa yang kurang sebelum memutuskan.

**Umpan balik Brain Dump:** Cek dua pokok ingatan — urutan penelusuran (kenali tujuan → mulai dari *root* → ikuti hubungan yang sah → catat jejak → periksa titik berhenti) dan beda akar (*root*, simpul awal tanpa *parent*) dengan daun (*leaf*, simpul tanpa *child*). Jika ada yang terlewat, tutup materi dan coba ingat lagi setelah jeda singkat.

---

### Panduan singkat pelaksanaan untuk guru

| Tahap | Waktu | Aksi siswa | Bukti belajar |
| --- | --- | --- | --- |
| Entrance Ticket | 8 menit | Mengingat ciri *leaf* dan hubungan *parent–child* | Dua jawaban diagnostik |
| Peta konsep & apersepsi | 12 menit | Menghubungkan jalur dengan pencarian berkas | Alasan mengapa tidak boleh melompat |
| Materi, contoh, Brain Dump | 25 menit | Membaca singkat, menutup materi, mengingat urutan penelusuran | Urutan penelusuran dan beda akar–daun |
| Latihan teracak | 20 menit | Menulis jalur, menghitung waktu labirin, menelusuri aturan | Lima jawaban beralasan |
| Metakognisi & Exit Ticket | 5 menit | Mengukur pemahaman berdasarkan ingatan | Tiga jawaban dan warna pemahaman |
| Umpan balik | 10 menit | Memeriksa alasan dan memperbaiki kesalahan | Koreksi diri |
| **Total** | **80 menit** | | |

**Penyesuaian akses:** Kegiatan dapat dikerjakan tanpa komputer dengan gambar *tree* di kertas dan kartu "ya/tidak". Guru dapat menggunakan berkas HTML interaktif pendamping saat perangkat tersedia (simulasi labirin air, penelusuran aturan "boleh main", dan model pilah sampah).

**Jejak sumber:** Buku Siswa *Informatika untuk SMP/MTs Kelas IX* (Edisi Revisi, 2025), Bab I Subbab A hlm. 10–11 memuat Aktivitas "Membuat Struktur Data Tree dari Kasus Sederhana" (labirin air, Gambar 1.8–1.9, dan pertanyaan: buat *tree* aliran air, berapa lama semua ruang terisi, ruang mana paling terakhir, dan jalur agar labirin B3 terisi penuh) dan hlm. 12–14 memuat Aktivitas "Melakukan Penelusuran Aturan pada Struktur Data Tree" (aturan "boleh main", Gambar 1.10–1.11, Pernyataan Roni, Desi, dan Amir), kegiatan "Ayo, Bereksplorasi!" tentang *tree* penanganan sampah sekolah, dan "Ayo, Refleksi!". *Panduan Guru Informatika Kelas IX* (Edisi Revisi, 2025), Bab I hlm. 58–63 memuat pengalaman memahami, mengaplikasi, dan merefleksi untuk kedua aktivitas tersebut. Model labirin sembilan simpul (A→B, C, D; B→E, F; C→G; D→H; H→I) adalah model sederhana yang dikembangkan dari prinsip Gambar 1.8 di buku, bukan salinan gambar itu — petunjuk di buku sendiri menyebut anak dari A adalah B, C, D, E, dan F serta anak dari C adalah H, sehingga guru yang memakai Gambar 1.8 asli akan memperoleh *tree* dan waktu pengisian yang berbeda dari model modul ini. Kasus latihan soal nomor 3 dan kasus Sari pada bahan interaktif adalah pengembangan baru; kondisi kasus latihan ditulis lengkap di modul ini.
