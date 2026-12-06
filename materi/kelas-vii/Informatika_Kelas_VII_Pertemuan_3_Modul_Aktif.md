# Struktur Data — Daftar (List) — Modul Belajar Aktif Informatika SMP Kelas VII

**Pertemuan 3 · Bab I Berpikir Komputasional · 2 JP**
**Nama siswa:** ____________________ **Kelas:** ______ **Tanggal:** __________

> **Konteks:** Modul ini mengikuti urutan topik pada Buku Guru, yaitu setelah pembahasan algoritma dan optimasi penjadwalan. Pertanyaan pengulangan tentang kedua materi itu digunakan jika memang sudah diajarkan. Seluruh pertanyaan di sini merupakan latihan formatif, bukan tes tertutup.

## Tujuan belajar

Setelah kegiatan, kamu dapat:

1. **Menjelaskan** fungsi daftar (*list*) untuk mengelompokkan beberapa item.
2. **Memilih** informasi apa saja yang perlu disimpan dalam sebuah daftar.
3. **Membandingkan** daftar yang memperhatikan urutan dengan daftar yang tidak memperhatikan urutan.

**Alat:** kertas dan pensil. Kegiatan ini *unplugged* (tanpa komputer).

## 1. 🏁 Tiket masuk — ingat tanpa melihat catatan (5 menit)

Jawab dengan bahasamu sendiri. **Tutup catatan terlebih dahulu.**

1. Mengapa dua kegiatan yang membutuhkan ruang yang sama pada waktu bersamaan dapat menimbulkan masalah? ___________________________________________________________
2. Apa yang dimaksud algoritma? Berikan contoh tiga langkah sederhana dalam kehidupan sehari-hari. ___________________________________________________________

**Diskusi singkat:** Apa hubungan antara urutan langkah (algoritma) dan urutan item dalam sebuah daftar?

## 2. 🗺️ Peta konsep dan inti materi (15 menit)

```text
BERPIKIR KOMPUTASIONAL
├── Algoritma → langkah-langkah untuk menyelesaikan masalah
├── Optimasi penjadwalan → menentukan urutan kegiatan yang efisien
└── Struktur data → cara mengorganisasi informasi
    └── Daftar (list) → kumpulan beberapa item dalam satu kelompok
        ├── Item → nama barang, nama siswa, atau tugas
        ├── Urutan penting → antrean peminjaman buku
        ├── Urutan tidak penting → barang yang harus dibawa
        └── Perubahan → menambah, menghapus, atau menyusun item
```

**Hubungan konsep:** Algoritma memberikan langkah kerja. Daftar membantu menyimpan informasi yang dipakai saat menjalankan langkah tersebut. Pada penjadwalan, urutan kegiatan bisa menjadi bagian penting dari sebuah daftar.

**Bandingkan dua situasi.** Daftar perlengkapan olahraga berisi sepatu, botol air, dan handuk. Antrean pengambilan rapor berisi urutan siswa yang dilayani. Keduanya merupakan daftar, tetapi akibat menukar urutannya berbeda. Mengapa?

### Apa itu daftar?

Dalam Informatika, **daftar (*list*)** adalah cara mengelompokkan beberapa item sehingga mudah dicatat dan diperiksa. Contohnya daftar nama anggota kelompok, daftar tugas piket, dan daftar barang belanja. Setiap isi daftar disebut **item** atau **elemen**.

Sebuah daftar dapat berubah. Kita dapat menambahkan item yang terlupa atau menghapus item yang sudah tidak diperlukan. Saat membuat daftar, pikirkan **apa yang harus dicatat**, **apakah urutan berpengaruh**, dan **bagaimana perubahan dicatat**.

### Kapan urutan diperlukan?

Pada daftar barang yang perlu dibawa untuk berkemah, urutan penulisan biasanya tidak mengubah barang yang harus dibawa. Pada daftar giliran presentasi, mengubah posisi nama dapat mengubah giliran setiap kelompok. Karena itu, **tujuan penggunaan daftar menentukan apakah urutan harus dipertahankan**.

> **Aktivitas buku VII-BK-04-U: Kata Rahasia.** Pada aktivitas buku, daftar dipakai dalam bentuk yang lebih dalam: sebuah *linked list*. Setiap kartu berisi huruf dan penunjuk ke kartu berikutnya. Kartu yang hanya terdiri atas satu huruf adalah huruf pertama kata — kartu itu disebut **head** (kepala). Dari head, kamu menelusuri kartu demi kartu sampai kata rahasianya terbentuk. Pelajarannya: dalam *linked list*, **urutan kartu menentukan kata** — menukar urutan kartu akan merusak kata itu. (Penjelasan lengkap ada pada panduan guru.)

## 3. 🧠 Read & Recall — tutup materi selama 2 menit (5 menit)

1. Baca kembali penjelasan di atas selama dua menit.
2. **Tutup bacaan dan catatan.** Tulis tiga hal yang kamu ingat tentang daftar.
3. Buat satu contoh daftar dengan urutan penting dan satu contoh dengan urutan kurang penting.
4. Buka kembali materi. Tandai bagian yang sudah tepat dan perbaiki yang masih kurang.

**Catatan ingatanku:**

............................................................................................

............................................................................................

> Sulit mengingat beberapa hal itu wajar. Usaha mengingat, kemudian memeriksa dan memperbaiki jawaban, adalah bagian dari proses belajar.

## 4. 🔀 Lembar latihan teracak — 4 soal baru + 1 soal flashback (15 menit)

Kerjakan tanpa melihat kunci. Lima soal berikut terdiri atas **empat soal topik hari ini (80%)** dan **satu soal pengulangan (20%)**.

1. **Analisis konsep — daftar:** Dini mencatat `pensil, penghapus, penggaris`. Jelaskan alasan catatan itu merupakan daftar dan sebutkan satu perubahan yang mungkin dilakukan.
2. **Studi kasus — urutan:** Perpustakaan mencatat antrean peminjaman `Ayu → Bima → Citra`. Apa akibatnya jika Bima dipindahkan ke urutan pertama? Mengapa urutan penting dalam kasus ini?
3. **🔁 Flashback — penjadwalan:** Dua kelompok ingin menggunakan satu proyektor pada pukul 09.00. Usulkan penyelesaian dan jelaskan prinsip penjadwalan yang dipakai.
4. **Temukan kesalahan — daftar:** Rio mengatakan, "Semua daftar harus disusun berdasarkan abjad. Kalau tidak, itu bukan daftar." Apakah pernyataannya benar? Jelaskan menggunakan contoh.
5. **Sintesis — pilih struktur informasi:** Panitia kelas mencatat (a) perlengkapan untuk lomba dan (b) giliran tampil peserta. Buat contoh daftar masing-masing minimal tiga item, lalu tandai daftar yang membutuhkan urutan tetap dan alasanmu.

## 5. 🚦 Cek kemampuan dan tiket keluar (10 menit)

**Sebelum melihat kunci**, pilih keadaanmu berdasarkan kemampuan menjawab dan menjelaskan, bukan berdasarkan rasa familier saat membaca.

- 🟢 **Hijau:** Saya dapat menjelaskan pengertian daftar dan membedakan penting-tidaknya urutan tanpa melihat catatan.
- 🟡 **Kuning:** Saya bisa menjawab sebagian, tetapi masih ragu tentang __________________.
- 🔴 **Merah:** Saya belum bisa menjelaskan __________________ tanpa bantuan.

**Setelah memeriksa kunci:** Dari lima soal, berapa yang dapat kamu jelaskan alasannya dengan benar? ____ / 5. Apakah warna pilihanmu sesuai dengan hasil? Apa satu langkah belajar berikutnya? __________________.

**Rencana pengulangan (disesuaikan jadwal guru):** Pada hari ke-3, jawab kembali soal nomor 2 tanpa catatan. Pada hari ke-7, jelaskan perbedaan daftar perlengkapan dan daftar antrean. Pada hari ke-14, buat contoh baru yang menggabungkan daftar dan penjadwalan.

## 6. 🔑 Kunci jawaban dan pembahasan — buka setelah mencoba

<details>
<summary><strong>Tampilkan pembahasan latihan mandiri dan tiket keluar</strong></summary>

**Tiket masuk:** (1) **Benturan penggunaan sumber daya.** Jika hanya ada satu ruang, dua kegiatan tidak bisa memakai ruang itu pada waktu yang sama. Keduanya perlu dijadwalkan bergantian atau dipindahkan ke ruang lain. (2) **Algoritma** adalah urutan langkah untuk menyelesaikan tugas. Contoh membuat teh: siapkan gelas, masukkan teh, lalu tuang air hangat. Jawaban lain dapat benar jika langkahnya jelas dan logis.

**Latihan teracak:**

1. **Termasuk daftar** karena beberapa barang dikelompokkan untuk satu tujuan. Misalnya menambah `buku` atau menghapus `penggaris`. Kesalahan umum adalah menganggap daftar harus berisi angka atau harus memiliki banyak sekali item.
2. **Bima akan dilayani lebih dahulu**, sedangkan Ayu bergeser ke giliran sesudahnya. Urutan menentukan keadilan dan proses pelayanan. Kekeliruan umum adalah memandang nama yang sama berarti hasil antreannya juga sama.
3. **Jadwalkan proyektor bergantian**, misalnya kelompok pertama pukul 09.00 dan kelompok kedua setelahnya. Ini mencegah dua kegiatan menggunakan sumber daya terbatas pada saat bersamaan. Jawaban dengan meminjam proyektor kedua juga masuk akal bila tersedia.
4. **Tidak benar.** Daftar belanja tidak harus alfabetis, sementara daftar giliran perlu mengikuti urutan pelayanan. Daftar ditentukan oleh kumpulan itemnya, bukan kewajiban mengurutkan berdasarkan abjad.
5. **Contoh:** (a) `spanduk, pita, meja`, (b) `Regu A → Regu B → Regu C`. Daftar perlengkapan tetap bermanfaat meski posisinya ditukar. Daftar giliran tampil memerlukan urutan yang disepakati agar peserta tahu kapan tampil. Jawaban dengan item berbeda tetap benar selama alasan mengenai urutannya sesuai.

**Umpan balik Brain Dump:** Tiga gagasan minimal yang diharapkan ialah daftar mengelompokkan item, daftar dapat diperbarui, dan pentingnya urutan tergantung kebutuhan. Jika ada yang belum muncul, coba ulangi Brain Dump beberapa menit kemudian.

</details>

---

**Sumber utama:** *Informatika untuk SMP/MTs Kelas VII* (Buku Siswa, PDF `BS_INFORMATIKA_VII.pdf`, **halaman PDF 25**, bagian 1.c Struktur Data) dan *Panduan Guru Informatika untuk SMP/MTs Kelas VII* (PDF `Panduan BG_INFORMATIKA_VII.pdf`, **halaman PDF 79–81**, topik Struktur Data dan aktivitas VII-BK-04-U). Contoh baru dan latihan pada modul ini merupakan pengembangan pembelajaran.
