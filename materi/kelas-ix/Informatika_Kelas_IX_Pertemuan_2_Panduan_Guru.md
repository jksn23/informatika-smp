# Panduan Guru — Struktur Data Tree Lanjutan: Simpul Daun dan Menyusun Pohon Data

**Informatika SMP Kelas IX · Pertemuan 2 · Bab I Berpikir Komputasional dalam Analisis Data**

- [Modul belajar aktif](Informatika_Kelas_IX_Pertemuan_2_Modul_Aktif.md) memuat soal yang bisa dikerjakan dengan kertas dan pensil.
- [Misi Pohon Data](../../interaktif/kelas-ix/Informatika_IX_Pertemuan_2_Struktur_Tree_Interaktif.html) menyediakan pemantik kasus Naya, penjelajah *tree*, penyusun folder, kuis lima soal, dan LKPD. Bagikan satu berkas HTML. Siswa dapat membukanya di peramban tanpa internet dan mengunduh jawaban sebelum menutup laman. Pada perangkat bersama, minta siswa memuat ulang laman setelah mengunduh hasil.

Pembagian 2 JP (80 menit) adalah usulan. Pertemuan ini memperdalam pengenalan *tree* dari Pertemuan 1 (istilah *root/parent/child/leaf* dan jalur folder) menuju tiga aturan *tree*, ciri *leaf*, dan menyusun pohon sendiri, sebagai bekal penelusuran pada Pertemuan 3. Pertemuan ini mendukung elemen Berpikir Komputasional Fase D melalui pemodelan data berstruktur sederhana dalam persoalan sehari-hari.

## Tujuan dan bukti belajar

| Siswa mampu | Bukti yang diperiksa |
| --- | --- |
| Menjelaskan tiga aturan *tree* | Menyebut satu *root*, tepat satu *parent* tiap simpul lain, dan tidak ada putaran, pada contoh Naya atau contoh sendiri. |
| Menentukan simpul daun dan menjelaskan cirinya | Menunjukkan *leaf* pada diagram dan menjelaskan bahwa cirinya adalah ketiadaan *child*, termasuk folder kosong. |
| Menyusun *tree* dari sekumpulan berkas | Menempatkan empat berkas Naya pada folder mata pelajaran yang sesuai dan menuliskan satu jalur pencarian. |
| Memberikan contoh hierarki lain dan dampaknya | Menuliskan contoh tiga tingkat beserta *root*, satu hubungan *parent–child*, satu *leaf*, dan kesulitan jika hubungan bertingkat dihilangkan. |

## Alur 80 menit

| Waktu | Kegiatan |
| --- | --- |
| 0–8 menit | Tiket masuk sendiri tanpa catatan. Bahas jalur Pertemuan 1 dan fungsi `MATCH` dari Kelas VIII. |
| 8–20 menit | Pemantik kasus Naya. Siswa menuliskan ide pengelompokan; guru menghubungkan dengan pengelompokan data pada pertemuan awal. |
| 20–45 menit | Kenali istilah dan jelajahi *tree* berpasangan. Bergantian sebagai pengendali dan penjelas. Bahas tiga aturan *tree*, ciri *leaf* (termasuk folder kosong), dan dua peran satu simpul. |
| 45–65 menit | Susun berkas Naya secara individu; diskusikan alasan dengan pasangan. Siswa memperbaiki berdasarkan umpan balik. Lanjutkan dengan "Ayo, Mengamati!" — contoh *tree* dari kehidupan sehari-hari. |
| 65–75 menit | Latihan campuran mandiri dan koreksi langsung. Empat dari lima soal modul menguji materi baru dan satu mengulang Pertemuan 1. |
| 75–80 menit | Tiket keluar, pembahasan, dan refleksi dengan bukti. Siswa menyerahkan catatan atau mengunduh LKPD. |

## Jawaban acuan modul

**Tiket masuk.** Jalur `SEKOLAH → AKADEMIK → KELAS IX → Nilai-IX.csv`; *parent* dari `KELAS IX` adalah `AKADEMIK`. `MATCH` mencari posisi sebuah nilai di dalam satu baris atau kolom, misalnya `=MATCH("Rabu", A2:A5, 0)` menghasilkan 2 jika "Rabu" berada pada posisi kedua.

**Peta konsep dan pemantik.** Solusi yang diharapkan: buat folder utama "Tugas sekolah", lalu kelompokkan berkas ke folder mata pelajaran. `Laporan energi` dan `Fotosintesis` masuk ke IPA. Nama kategori yang jelas membantu memilih tempat mencari. Terima dasar pengelompokan lain yang konsisten, misalnya berdasarkan tanggal.

**Brain Dump.** Tiga pokok ingatan yang tepat: satu *root*; tiap simpul selain *root* tepat satu *parent*; *leaf* tidak memiliki *child*. Contoh *leaf* yang bukan berkas: folder `Matematika` yang masih kosong.

**Latihan campuran**

| Soal | Jawaban dan alasan |
| --- | --- |
| 1 | *Root:* `Tugas sekolah`. *Parent* dari `Laporan energi`: `IPA`. *Leaf:* `Laporan energi`, `Fotosintesis`, `Pecahan`, `Puisi`. `Puisi` *leaf* karena tidak punya *child*; `IPA` bukan *leaf* karena punya dua *child*. Perhatian: pada susunan Bagian D, `Matematika` bukan *leaf* karena memiliki *child* `Pecahan`. |
| 2 | Kesalahan pertama: *leaf* tidak harus di tingkat paling bawah dan tidak harus berupa berkas — cirinya hanya ketiadaan *child*. Kesalahan kedua: `Tugas sekolah` bukan *parent* langsung dari `Laporan energi`; *parent* langsungnya adalah `IPA`. |
| 3 | Terima susunan apa pun yang memenuhi syarat: satu *root*, minimal dua kategori, minimal tiga foto, dengan *root*, satu hubungan *parent–child*, dan satu *leaf* yang ditandai. Nilai alasan pengelompokan, bukan hanya bentuk diagram. |
| 4 | Bukan *tree*. Simpul D memiliki dua *parent* (B dan C), melanggar aturan "tiap simpul selain *root* tepat satu *parent*". |
| 5 | Jalur `SEKOLAH → AKADEMIK → KELAS IX → Jadwal-IX.pdf`. Penelusuran bertahap memakai hierarki untuk menentukan cabang yang dibuka. |

**Tiket keluar.** *Leaf* adalah simpul yang tidak memiliki *child*. Folder kosong dapat disebut *leaf* karena cirinya hanya ketiadaan *child*. Data cocok disusun sebagai *tree* saat memiliki hubungan bertingkat, seperti folder, silsilah, atau struktur organisasi.

**Refleksi.** Minta siswa menunjukkan satu jawaban atau bagian gambar sebagai bukti. Jika siswa masih mengira *leaf* harus berupa berkas, tunjukkan folder kosong pada diagram dan tanyakan apakah ia memiliki *child*. Jika siswa masih mengira *parent* berarti semua simpul di atasnya, minta ia menunjuk garis penghubung langsung. Pada Pertemuan 3, ajukan penelusuran jalur pada *tree* yang sama (kasus Naya) sebelum masuk ke labirin air.

## Rubrik formatif usulan (0–6)

Tiga aspek, masing-masing 0–2. Gunakan untuk umpan balik; sesuaikan dengan kriteria sekolah. Refleksi tidak diberi skor.

| Aspek | 2 · Mandiri dan tepat | 1 · Masih sebagian | 0 · Perlu pendampingan |
| --- | --- | --- | --- |
| Istilah dan hubungan | *Root, parent, child, leaf* tepat. | Ada 1–2 kekeliruan istilah. | Belum dapat menunjukkan hubungan. |
| Menyusun hierarki | 4 berkas pada folder yang sesuai. | 2–3 berkas sesuai. | 0–1 berkas sesuai. |
| Alasan dan contoh baru | Contoh tiga tingkat masuk akal serta dampak dijelaskan. | Contoh atau alasan belum lengkap. | Contoh dan alasan belum sesuai. |

Jika ada aspek bernilai 0, berikan pendampingan pada aspek itu; gunakan pertimbangan guru untuk tindak lanjut.

## Diferensiasi dan tindak lanjut

**Dukungan:** Mulai dengan satu *root*, dua kategori, dan dua berkas. Gunakan kartu kertas berwarna. Minta siswa mengucapkan "X adalah *child* langsung dari Y" sambil menunjuk garis.

**Pengayaan:** Tambahkan satu subfolder dan satu folder kosong. Minta siswa menjelaskan mengapa *leaf* tidak harus berada pada tingkat terdalam atau berupa berkas.

**Tanpa perangkat:** Gambar folder utama di papan, bagikan kartu nama berkas, lalu siswa menempelkan kartu di bawah kategori yang sesuai. Hubungkan dengan garis. Lakukan kuis secara lisan atau dari hasil cetak.

**Miskonsepsi umum:** *Root* juga *node*; satu *node* dapat menjadi *parent* sekaligus *child*; *leaf* ditentukan oleh ketiadaan *child*; "Tugas sekolah" bukan *parent* langsung dari "Laporan energi"; posisi gambar tidak menentukan hubungan — yang menentukan adalah garis penghubung.

**Ayo, Mengamati! (Buku Siswa hlm. 9; Panduan Guru hlm. 59):** (a) Guru menjelaskan materi dasar *tree* dan meminta siswa memahami materi pendahuluan di Buku Siswa. (b) Guru mengajak siswa mencari contoh data lain yang dapat disajikan sebagai *tree* dan membayangkan dampaknya jika data tidak disajikan sebagai *tree*. (c) Siswa berdiskusi dengan teman di sampingnya dan menuliskan contoh di buku jurnal.

## Rujukan

- *Informatika untuk SMP/MTs Kelas IX (Edisi Revisi, 2025)*, Buku Siswa, Bab I Subbab A hlm. cetak 7–9 untuk pengertian *tree*, Gambar 1.5, Gambar 1.6 folder komputer, Gambar 1.7 struktur organisasi OSIS, dan kegiatan "Ayo, Mengamati!".
- *Panduan Guru Informatika untuk SMP/MTs Kelas IX (Edisi Revisi, 2025)*, Bab I hlm. cetak 44–45 untuk tujuan pembelajaran Bab I dan hlm. cetak 59 untuk petunjuk kegiatan "Ayo, Mengamati!".
- *Panduan Mata Pelajaran Informatika Fase D–F (2025)*, hlm. cetak 11 untuk Capaian Pembelajaran Berpikir Komputasional Fase D (dipahami sebagai rujukan umum, bukan target yang seluruhnya selesai dalam pertemuan ini).
