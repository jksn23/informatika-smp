# 📊 Modul Belajar Aktif Informatika Kelas VIII — Pertemuan 3

**Bab I — Analisis Data**  
**Topik — Visualisasi Data: memilih grafik, membuatnya, dan membaca skala secara kritis**  
**Alokasi rancangan — 2 JP / 80 menit**  
**Sumber utama —** *Informatika untuk SMP/MTs Kelas VIII*, Buku Siswa Edisi Revisi, Bab I bagian B *Visualisasi Data* (hlm. 22–29), termasuk aktivitas AD-K8-03. Angka-angka perpustakaan pada modul ini merupakan **data simulasi khusus latihan**, bukan data dari buku.

**Berkas pendamping —** [LKPD Siswa](../../tugas/kelas-viii/Informatika_Kelas_VIII_Pertemuan_3_LKPD_Siswa.md) · [Panduan Guru dan Kunci](Informatika_Kelas_VIII_Pertemuan_3_Panduan_Guru.md) · [Web Pembelajaran Interaktif](../../interaktif/kelas-viii/Informatika_Kelas_VIII_Pertemuan_3_Interaktif.html)

## Tujuan belajar dan bukti

Setelah belajar, siswa mampu:

1. **Memilih** grafik kolom/batang, garis, atau lingkaran berdasarkan pertanyaan yang hendak dijawab, disertai alasan.
2. **Mengubah** sebuah tabel sederhana menjadi grafik berjudul, berlabel, dan berskala sesuai data, menggunakan spreadsheet atau kertas.
3. **Menafsirkan** grafik dengan membandingkan skala sumbu dan menyebutkan cara penyajian yang dapat menyesatkan.

**Bukti pencapaian —** LKPD lima misi, satu grafik buatan siswa, jawaban kuis, penjelasan dalam diskusi, dan refleksi berbasis hasil. Target awal adalah **minimal 4 dari 5 misi benar** serta alasan tepat tentang skala.

## 1. 🏁 Tiket masuk — Ingat kembali (8 menit)

Tutup catatan selama tiga menit. Tuliskan jawabanmu dahulu, lalu periksa bersama teman.

1. Apa beda **sort** dan **filter** pada tabel?
2. Pada rentang `A2:A5`, kode `MAT, IPA, BIN, IPS` berurutan. Berapa hasil `=MATCH("BIN",A2:A5,0)`? Jelaskan arti angkanya.
3. Mengapa kita memakai `INDEX` bersama `MATCH` untuk mengambil informasi yang berpasangan dengan kode?

**Penghubung —** Fungsi pencarian membantu menemukan isi tabel. Setelah menemukan data penting, bagaimana cara menceritakan pola data kepada orang lain secara cepat dan jelas?

## 2. 🗺️ Peta konsep — Pertanyaan menentukan grafik (10 menit)

```text
                          TABEL DATA
                              │
                   Apa yang ingin diketahui?
                              │
           ┌──────────────────┼──────────────────┐
           │                  │                  │
    Bandingkan kategori    Perubahan waktu   Bagian dari total
           │                  │                  │
     KOLOM / BATANG         GARIS             LINGKARAN
           │                  │                  │
    Tinggi atau panjang   Arah naik-turun   Proporsi / persen
           └──────────────────┼──────────────────┘
                              │
             Judul + label + satuan + skala jujur
                              │
                      BACA DAN PERIKSA
```

| Bentuk grafik | Paling tepat untuk | Pertanyaan contoh | Hal yang diperiksa |
| --- | --- | --- | --- |
| **Kolom** (tegak) / **batang** (mendatar) | Membandingkan kategori | Kelas mana meminjam buku paling banyak? | Titik awal sumbu nilai, satuan, urutan kategori |
| **Garis** | Menunjukkan tren selama waktu berurutan | Apakah peminjaman naik dari pekan ke pekan? | Urutan waktu, jarak titik, label kedua sumbu |
| **Lingkaran** | Menunjukkan bagian dari **satu total** | Berapa persen buku bertema sains? | Semua bagian membentuk **100%**, label mudah dibaca |

**Tambahan dari buku —** Grafik *area* menggambarkan besaran yang terisi sepanjang waktu. Grafik batang cocok saat label kategori panjang. Pada grafik dengan beberapa seri, gunakan legenda. Kita mendalami tiga jenis utama dahulu sebelum berlatih variasi.

## 3. 🧠 Materi inti dan latihan ingat aktif (17 menit)

### A. Tiga set data simulasi

**Data 1 — Peminjaman buku menurut kelas dalam satu kegiatan**

| Kelas | VIII A | VIII B | VIII C | VIII D |
| --- | ---: | ---: | ---: | ---: |
| Banyak peminjaman (buku) | 28 | 32 | 30 | 35 |

Untuk membandingkan empat kelas, buat **grafik kolom**. Tinggi kolom VIII D (35) harus lebih besar daripada VIII A (28). Selisihnya **7 buku**.

**Data 2 — Peminjaman buku dari pekan ke pekan**

| Pekan | 1 | 2 | 3 | 4 |
| --- | ---: | ---: | ---: | ---: |
| Buku dipinjam | 12 | 16 | 14 | 21 |

Gunakan **grafik garis** karena waktu memiliki urutan. Dari pekan 2 ke 3 terjadi **penurunan 2 buku**. Dari pekan 1 ke 4 terjadi **kenaikan bersih 9 buku**.

**Data 3 — Tema buku yang dipinjam dalam satu kegiatan**

| Tema | Cerita | Sains | Sejarah | Seni | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Banyak buku | 18 | 12 | 6 | 4 | **40** |

Gunakan **grafik lingkaran**. Bagian cerita adalah `18 ÷ 40 × 100% = 45%`, sains **30%**, sejarah **15%**, seni **10%**. Total persentase **100%**. Pilih hanya beberapa kategori yang mudah dibedakan. Hindari efek lingkaran 3D yang mengubah kesan ukuran irisan.

### B. Membuat grafik yang bisa dipercaya

1. Tentukan **pertanyaan** dahulu, kemudian pilih data dan bentuk grafik.
2. Beri **judul** yang menjelaskan data dan waktu/konteksnya.
3. Beri **label kategori, satuan, dan legenda** bila ada lebih dari satu seri.
4. Untuk kolom/batang, mulailah sumbu nilai dari **nol**, agar panjang kolom proporsional terhadap nilainya.
5. Periksa apakah grafik memberi kesan yang sama dengan **angka pada tabel**.

**Percobaan skala —** Bandingkan grafik kolom untuk angka 28 dan 35. Pada sumbu **0–40**, selisih 7 terlihat sewajarnya. Pada sumbu **25–40**, bagian kolom yang terlihat mulai dari 25, sehingga 35 dapat tampak lebih dari tiga kali setinggi 28. **Selisih sebenarnya tetap 7 buku.** Grafik kolom dengan dasar terpotong berisiko membesar-besarkan perbedaan. Uji secara langsung pada web interaktif.

### C. Membuat grafik di aplikasi spreadsheet

1. Masukkan **Data 1** dengan judul kolom `Kelas` dan `Buku Dipinjam` pada dua kolom, empat baris data.
2. Pilih seluruh tabel beserta kepala kolom, lalu gunakan **Sisipkan/Insert → Chart/Grafik → Column/Kolom** (nama menu bisa bervariasi menurut aplikasi).
3. Ubah judul menjadi `Peminjaman Buku Menurut Kelas`. Tampilkan nama kelas pada sumbu mendatar dan `Buku dipinjam` pada sumbu nilai. Pastikan sumbu nilai mulai dari **0**.
4. Bandingkan dengan tabel. Coba cara serupa dengan Data 2 untuk **garis** dan Data 3 untuk **lingkaran**. Jika tanpa perangkat, gambar pada kertas berpetak.

**Read & Recall —** Baca selama dua menit, **tutup materi selama dua menit**, lalu tuliskan dari ingatan (a) kapan memakai kolom/garis/lingkaran, (b) dua unsur grafik yang baik, (c) mengapa sumbu nol penting. Buka kembali dan koreksi satu hal yang belum tepat. Kesulitan mengingat adalah kesempatan untuk memperkuat pemahaman.

## 4. 🔀 LKPD dan diskusi — Coba, buktikan, perbaiki (24 menit)

Kerjakan [LKPD Pertemuan 3](../../tugas/kelas-viii/Informatika_Kelas_VIII_Pertemuan_3_LKPD_Siswa.md) secara berpasangan. Alokasikan **15 menit untuk lima misi**, **6 menit diskusi**, dan **3 menit memeriksa jawaban**. Misi 1–4 memakai konsep grafik baru dan misi 5 mengulas `INDEX + MATCH` dari pertemuan 2 (**20% ulasan**).

**Pertanyaan diskusi —** Dua poster menunjukkan angka peminjaman VIII A = 28 dan VIII D = 35. Poster pertama memakai sumbu dari 0. Poster kedua mulai dari 25. Keduanya memakai data yang sama. Poster mana lebih jujur untuk membandingkan panjang kolom? Bagaimana membuktikannya dengan angka?

**Peran —** Siswa A menjadi perancang grafik, siswa B menjadi pemeriksa data dan skala. Tukar peran setelah misi 3. Tuliskan keputusan bersama beserta alasannya.

## 5. ✍️ Kuis formatif mandiri (11 menit)

Tutup catatan, tulis **perkiraan skor** dari 5 sebelum menjawab. Pilih jawaban dan tulis satu alasan per nomor. Guru memberikan pembahasan sesudah siswa mencoba.

1. Data jumlah peminjaman empat kelas hendak **dibandingkan**. Pilih **A kolom**, **B garis**, atau **C lingkaran**.
2. Data peminjaman **pekan 1 sampai 4** hendak dilihat perubahannya. Pilih **A lingkaran**, **B garis**, atau **C batang**.
3. Dari 40 buku, 12 bertema sains. Berapa persentase irisan sains? **A 12%**, **B 30%**, atau **C 40%**.
4. Data 28 dan 35 digambar pada sumbu dimulai dari 0, lalu dari 25. Selisih datanya ... **A tetap 7**, **B berubah 10**, atau **C menjadi tiga kali lipat**.
5. **Kilas balik pertemuan 2.** Pada `A2:A5` berisi `MAT, IPA, BIN, IPS`, hasil `=MATCH("BIN",A2:A5,0)` adalah ... **A 4**, **B 3**, atau **C BIN**.

**Kunci dan pembahasan guru** ada di berkas panduan guru. Pada **web interaktif**, latihan formatif memberi umpan balik setelah siswa mengirim jawaban.

## 6. 🚦 Tiket keluar dan refleksi (6 menit)

Jawab tanpa melihat catatan.

1. Jika ingin melihat **tren empat pekan**, pilih grafik apa dan mengapa?
2. Apa yang harus diperiksa pada **sumbu nilai grafik kolom**?
3. Bagaimana menghitung bagian **12 dari 40** dalam persen?

Lingkari tingkat pemahamanmu, kemudian sebutkan **bukti jawaban** dan satu tindak lanjut.

- 🟢 **Hijau** — Bisa memilih grafik dan menerangkan alasan tanpa catatan.
- 🟡 **Kuning** — Memahami sebagian, perlu menguji ulang satu konsep.
- 🔴 **Merah** — Masih sulit menjelaskan; perlu mencoba contoh yang lebih sederhana bersama teman/guru.

## 7. 🔑 Umpan balik korektif (4 menit)

Guru membahas alasan jawaban kuis, meminta siswa membandingkan skor prediksi dengan hasil, lalu membimbing perbaikan satu jawaban. **Ulangi mandiri** konsep pilihan grafik dan skala pada hari ke-3, ke-7, serta ke-14 dengan pertanyaan baru.

> **Catatan penerapan:** Satuan `2 JP = 80 menit` mengikuti pola dua pertemuan sebelumnya dan perlu disesuaikan dengan jadwal sekolah. Semua data latihan adalah simulasi. Web HTML dapat dibuka tanpa internet; siswa juga dapat memakai tabel dan kertas.
