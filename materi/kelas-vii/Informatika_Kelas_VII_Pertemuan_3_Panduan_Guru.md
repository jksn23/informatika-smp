# Panduan Guru — Informatika Kelas VII, Pertemuan 3

**Topik:** Struktur Data — Daftar (List) · **Alokasi:** 2 JP · **Aktivitas acuan:** VII-BK-04-U, Kata Rahasia

**Sumber primer:** Buku Siswa Informatika Kelas VII (PDF `BS_INFORMATIKA_VII.pdf`, **halaman PDF 25**, bagian 1.c Struktur Data) dan Panduan Guru Informatika Kelas VII (PDF `Panduan BG_INFORMATIKA_VII.pdf`, **halaman PDF 79–81**, topik Struktur Data). Buku Guru menyebut alokasi 2 JP. Rancangan di bawah **mengasumsikan 1 JP = 40 menit (total 80 menit)**. Sesuaikan dengan ketentuan sekolah. Istilah dan pemetaan tujuan di bawah merupakan tujuan operasional untuk pertemuan ini, bukan nomor CP/ATP resmi.

## Hasil belajar yang diamati

Tujuan Pembelajaran pada Buku Guru: setelah pembelajaran, peserta didik mampu menerapkan berpikir komputasional dalam menyelesaikan persoalan yang berkaitan dengan struktur data untuk himpunan data berstruktur sederhana dengan volume kecil. Indikatornya: peserta didik mampu menyelesaikan persoalan komputasi terkait organisasi/struktur data dan memberikan argumentasi terkait solusinya.

| Tujuan operasional | Bukti belajar | Pemeriksaan |
|---|---|---|
| Siswa menjelaskan fungsi daftar | Tiket keluar, latihan 1 | Menyebut pengelompokan item untuk satu tujuan |
| Siswa memilih informasi yang disimpan dalam daftar | Latihan 5, brain dump | Item relevan dengan tujuan daftar |
| Siswa membedakan daftar berurutan dan tidak berurutan | Latihan 2, 4, 5 | Menyebut akibat menukar urutan pada tiap contoh |

## Alur pembelajaran 80 menit (contoh)

| Durasi | Kegiatan guru dan siswa | Tanda bukti |
|---|---|---|
| 0–5 menit | Tiket masuk tanpa catatan, ingat penjadwalan dan algoritma | Dua jawaban awal |
| 5–20 menit | Pemantik dua daftar (perlengkapan vs antrean), peta konsep, pengertian daftar, kapan urutan diperlukan, kotak Kata Rahasia | Siswa menjelaskan beda daftar berurutan dan tidak |
| 20–25 menit | Baca–tutup–ingat selama dua menit, kemudian cek sendiri | Catatan *brain dump* |
| 25–50 menit | Latihan teracak 5 soal secara mandiri/pasangan, lalu bandingkan alasan dengan teman | Jawaban dan alasan |
| 50–70 menit | Diskusi umpan balik, peragaan Kata Rahasia dengan kartu (opsional), koreksi langsung | Perbaikan jawaban |
| 70–80 menit | Refleksi hijau/kuning/merah berdasarkan bukti, kalibrasi skor, tindak lanjut | Hasil dan rencana belajar |

### Cara memakai kegiatan tanpa perangkat

Kegiatan ini *unplugged* (tanpa komputer). Gunakan **kertas dan kartu**:

1. Untuk Kata Rahasia, tulis huruf-huruf pada kartu kertas sesuai aktivitas buku (lihat bagian kunci di bawah).
2. Minta siswa menemukan *head* (kartu satu huruf), lalu menelusuri kartu demi kartu sampai kata terbentuk.
3. Untuk latihan daftar, minta siswa menulis daftar nyata dari kehidupannya (piket, belanja, antrean) dan menandai mana yang urutannya penting.

## Kunci guru dan penjelasan

### Data acuan Buku Guru

Aktivitas VII-BK-04-U: Kata Rahasia (kegiatan *unplugged*):

- Struktur data adalah cara menyimpan, mengambil, dan menyusun data. Peserta didik dikenalkan pada struktur data melalui data sehari-hari yang disusun dalam bentuk daftar (*list*).
- **Cara menemukan kata rahasia:** kartu yang hanya terdiri atas satu huruf berarti mengandung huruf pertama dari kata, karena tidak ada huruf yang harus ditulis sebelum huruf tersebut. Setelah menemukan 'K' sebagai huruf pertama, penelusuran dilakukan dengan mencari kartu yang mengandung huruf 'K' pada bagian ke-2, yaitu kartu yang mengandung huruf O dan K. Langkah tersebut dilakukan berulang sampai semua kartu ditelusuri.
- **Linked list:** salah satu struktur data pada komputer. Data tersusun secara linier; setiap elemen (disebut *node*) memiliki 2 komponen, yaitu sebuah nilai (*value*) dan penunjuk (*pointer*) ke data berikutnya. Data pertama pada list disebut **head** (kepala). Head penting karena dipakai saat melakukan penelusuran list.
- Pada soal Kata Rahasia, dua huruf pada kartu merepresentasikan data dan pointer. **Head dari linked list ini ialah kartu yang hanya terdiri atas satu huruf, yaitu huruf "K".** Soal Kata Rahasia adalah contoh representasi linked list.

**Catatan:** Kata rahasia lengkapnya tidak dituliskan dalam teks Buku Guru yang tersedia (soal lengkap diakses melalui tautan pada Buku Siswa). Karena itu modul siswa memakai contoh daftar sehari-hari yang dapat diperiksa, dan Kata Rahasia dipakai sebagai peragaan konsep *linked list* — guru dapat memakai kartu dari tautan aktivitas buku.

### Kunci soal dan refleksi

**Tiket masuk:** (1) Benturan penggunaan sumber daya: satu ruang tidak bisa dipakai dua kegiatan pada waktu yang sama; jadwalkan bergantian atau pindahkan ke ruang lain. (2) Algoritma adalah urutan langkah untuk menyelesaikan tugas; contoh membuat teh: siapkan gelas, masukkan teh, lalu tuang air hangat.

**Latihan 1–5:** (1) Termasuk daftar karena beberapa barang dikelompokkan untuk satu tujuan; perubahan misalnya menambah `buku` atau menghapus `penggaris`. (2) Bima dilayani lebih dahulu, Ayu bergeser; urutan menentukan keadilan dan proses pelayanan. (3) Jadwalkan proyektor bergantian; meminjam proyektor kedua juga masuk akal bila tersedia. (4) Tidak benar: daftar belanja tidak harus alfabetis, daftar giliran perlu mengikuti urutan pelayanan; daftar ditentukan oleh kumpulan itemnya. (5) Contoh: (a) `spanduk, pita, meja`, (b) `Regu A → Regu B → Regu C`; daftar perlengkapan tetap bermanfaat meski ditukar, daftar giliran memerlukan urutan yang disepakati.

**Kuis web:** Tidak ada halaman interaktif untuk pertemuan ini. Jika guru membutuhkan kuis, gunakan lima soal latihan pada modul sebagai kuis formatif dengan pembahasan setelah siswa mencoba.

### Panduan rubrik singkat untuk latihan

| Kriteria | 2 — Tepat dan beralasan | 1 — Sebagian | 0 — Belum terlihat |
|---|---|---|---|
| Menjelaskan daftar | Menyebut pengelompokan item + contoh tepat | Menyebut definisi tanpa contoh | Definisi belum sesuai |
| Menilai urutan | Menyebut akibat menukar urutan pada contoh | Menyebut penting/tidak tanpa alasan | Belum membedakan |
| Membuat daftar baru | Dua daftar dibuat, urutan ditandai dengan alasan | Daftar dibuat, alasan kurang | Daftar belum sesuai tujuan |

**Skor maks. 6**, dipakai sebagai umpan balik formatif. Jawaban alternatif dengan penalaran yang setara dapat diberi kredit penuh.

## Miskonsepsi dan dukungan

- **"Semua daftar harus diurutkan berdasarkan abjad."** Tunjukkan daftar belanja: urutan tidak mengubah barang yang harus dibeli. Abjad hanya salah satu aturan pengurutan, bukan syarat daftar.
- **"Daftar harus berisi banyak item."** Tunjukkan daftar 2–3 item (misalnya daftar tugas piket hari ini) tetap merupakan daftar.
- **"Nama yang sama berarti giliran yang sama."** Tunjukkan antrean Ayu → Bima → Citra: memindahkan Bima ke depan mengubah siapa yang dilayani dulu, meski nama-namanya sama.
- **"Urutan kartu tidak penting, yang penting hurufnya lengkap."** Peragakan Kata Rahasia: kartu yang sama dengan urutan berbeda menghasilkan kata yang berbeda atau tidak bermakna.

**Diferensiasi:** Untuk siswa yang memerlukan dukungan, mulai dari dua daftar yang sangat dikenal (daftar belanja vs daftar giliran piket), gunakan kartu item yang bisa dipindah-pindah di meja. Untuk pengayaan, gunakan modifikasi soal dari Buku Guru: ganti aturan permainan Kata Rahasia — huruf yang ditulis pada bagian bawah adalah huruf yang harus ditulis **setelah** huruf pada bagian atas, sehingga siswa perlu menemukan huruf **terakhir** kata (kartu satu huruf), lalu menelusuri dari huruf terakhir menuju huruf pertama. Atau ganti huruf dengan kasus nyata, misalnya urutan langkah melakukan praktikum.

**Pengulangan berjarak:** Setelah 3 hari, minta siswa menjawab kembali soal antrean (latihan 2) tanpa catatan. Setelah 7 hari, minta siswa menjelaskan perbedaan daftar perlengkapan dan daftar antrean. Setelah 14 hari, minta siswa membuat contoh baru yang menggabungkan daftar dan penjadwalan. Jadwal ini adalah usulan yang bisa disesuaikan dengan pembelajaran nyata.

**Pemeriksaan awal guru:** Pastikan pertemuan algoritma dan optimasi penjadwalan benar-benar telah dilaksanakan sebelum memakai pertanyaan pengulangan sebagai *retrieval*. Jika belum, ganti tiket masuk dengan pertanyaan pengetahuan awal tentang daftar sehari-hari (misalnya "daftar apa saja yang pernah kamu buat?") tanpa menyebutnya review. Perhatikan juga: tiket masuk Pertemuan 4 (Representasi Data Biner) mengulang materi daftar ini — pastikan urutan P1 → P2 → P3 → P4 dijaga agar pengulangan itu benar-benar merujuk pada materi yang sudah diajarkan.
