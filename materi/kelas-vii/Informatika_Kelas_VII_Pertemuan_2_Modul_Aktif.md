# Optimasi Penjadwalan — Modul Belajar Aktif Informatika SMP Kelas VII

**Pertemuan 2 · Bab I Berpikir Komputasional · 2 JP**
**Nama siswa:** ____________________ **Kelas:** ______ **Tanggal:** __________

> **Konteks:** Modul ini mengikuti urutan topik pada Buku Guru, yaitu setelah pembahasan algoritma. Pertanyaan pengulangan tentang algoritma digunakan jika materi tersebut memang sudah diajarkan. Seluruh pertanyaan di sini merupakan latihan formatif, bukan tes tertutup.

## Tujuan belajar

Setelah kegiatan, kamu dapat:

1. **Menjelaskan** apa itu optimasi penjadwalan dengan bahasamu sendiri.
2. **Menyusun** jadwal kegiatan agar tidak ada waktu yang bertabrakan, dengan memperhatikan sumber daya yang terbatas.
3. **Menentukan** pekerjaan mana yang bisa dikerjakan bersamaan (paralel) dan mana yang harus menunggu pekerjaan lain selesai (ketergantungan).

**Alat:** kertas dan pensil. Kegiatan ini *unplugged* (tanpa komputer).

## 1. 🏁 Tiket masuk — ingat tanpa melihat catatan (5 menit)

Jawab dengan bahasamu sendiri. **Tutup catatan terlebih dahulu.**

1. Apa itu algoritma? Tuliskan satu contoh langkah terurut dari kehidupan sehari-hari. ___________________________________________________________
2. Tuliskan jadwalmu kemarin sore, dari pulang sekolah sampai tidur — kegiatan apa saja dan jam berapa? ___________________________________________________________

**Diskusi singkat:** Apakah ada dua kegiatanmu kemarin yang waktunya bertabrakan? Bagaimana kamu mengatasinya?

## 2. 🗺️ Peta konsep dan inti materi (15 menit)

```text
MASALAH NYATA: BANYAK KEGIATAN, WAKTU TERBATAS
                        │
                        ▼
              OPTIMASI PENJADWALAN
     menyusun urutan kegiatan supaya
     tidak bertabrakan dan selesai tepat waktu
                        │
         ┌──────────────┼──────────────┐
         ▼              ▼              ▼
 SUMBER DAYA       PARALEL        KETERGANTUNGAN
  TERBATAS      (bisa bersamaan)  (harus menunggu)
 satu ruang,         │                  │
 satu proyektor,     ▼                  ▼
 satu keran     hemat waktu        urutan tidak
                        │           bisa dibalik
                        └──────┬──────┘
                               ▼
                    JADWAL YANG OPTIMAL
                    efisien + efektif
```

### Apa itu optimasi penjadwalan?

Dalam kehidupan sehari-hari, terkadang kita perlu mengatur jadwal untuk berbagai kegiatan. Misalnya, dari pukul 07.00 sampai dengan pukul 12.00, kita sekolah. Setelah sekolah, ada beberapa kegiatan yang dapat kita lakukan, misalnya membaca buku, belajar musik, belajar memasak, bermain bersama teman, dan lainnya. Kita harus dapat memilih kegiatan mana saja yang akan kita lakukan pada hari tertentu, dan mengatur jadwal agar kegiatan-kegiatan tersebut **tidak bertabrakan waktunya**.

**Optimasi penjadwalan** berarti menyusun urutan dan waktu kegiatan dengan cara terbaik yang tersedia — memakai waktu dan sumber daya sehemat mungkin, tanpa ada yang bertabrakan.

### Sumber daya terbatas

Banyak kegiatan membutuhkan **sumber daya yang sama**. Jika hanya ada satu ruang, dua kegiatan tidak bisa memakai ruang itu pada waktu yang sama. Jika hanya ada satu proyektor, dua kelompok tidak bisa memakainya bersamaan. Jika hanya ada satu keran, dua ember tidak bisa diisi pada saat yang sama dari keran itu.

Dalam Informatika, penjadwalan dipakai ketika beberapa pekerjaan dapat diselesaikan lebih cepat karena pekerjaan itu **dibagikan ke beberapa CPU** untuk diproses: kita memilih CPU mana yang mengerjakan tugas tertentu dan menentukan durasinya. Aturan paling sederhana adalah **"first come, first served"** — pekerjaan yang datang terlebih dahulu, dikerjakan terlebih dahulu.

### Pekerjaan paralel

Terkadang, dua atau lebih pekerjaan dapat dilakukan **secara bersamaan (paralel)**. Misalnya, ketika kamu akan membaca buku, ibu meminta bantuanmu untuk mendidihkan air yang berada di sebuah panci besar. Kamu dapat menyalakan kompor dan menaruh panci berisi air di atas kompor tersebut. Kamu tidak perlu menunggu air sampai mendidih dulu baru mulai membaca buku — kamu dapat **membaca buku selagi menunggu air mendidih**. Namun, jangan keasyikan mengerjakan PR sampai air habis karena terlalu lama mendidih!

### Ketergantungan (prasyarat)

Ada pekerjaan yang **hanya bisa dilakukan setelah pekerjaan lain selesai**. Misalnya, jika ingin memasak mi instan, perlu mendidihkan air untuk merebus mi tersebut terlebih dahulu. Air yang belum mendidih tidak bisa dipakai merebus mi — urutannya tidak bisa dibalik. Pekerjaan seperti ini harus dijadwalkan berurutan, bukan paralel.

## 3. 🧠 Read & Recall — tutup materi selama 2 menit (5 menit)

1. Baca kembali arti optimasi penjadwalan, sumber daya terbatas, paralel, dan ketergantungan.
2. **Tutup buku dan layar.** Selama **2 menit**, tulis semua yang kamu ingat tentang keempat hal itu.
3. Buat satu contoh kegiatan paralel dan satu contoh kegiatan yang saling bergantung dari kehidupanmu.
4. Periksa kembali penjelasan. Lingkari konsep yang masih sulit dijelaskan tanpa melihat.

**Catatan ingatanku:**

............................................................................................

............................................................................................

> Sulit mengingat beberapa hal itu wajar. Usaha mengingat, kemudian memeriksa dan memperbaiki jawaban, adalah bagian dari proses belajar.

## 4. 🔀 LKPD Mengisi Ember — penyelidikan jadwal (25 menit)

**Konteks:** Ada tiga ember (A, B, C) yang harus diisi air. Setiap ember butuh **30 menit** untuk penuh jika diisi dari satu keran. Di halaman ini ada **2 keran** air. Tantangannya: isi ketiga ember secepat mungkin.

**Data latihan (contoh yang dibuat mengikuti prinsip aktivitas buku VII-BK-03-U: Mengisi Ember):**

```text
Ember A = 30 menit   Ember B = 30 menit   Ember C = 30 menit
Keran yang tersedia = 2 keran (masing-masing hanya bisa mengisi satu ember)
```

Kerjakan sendiri lebih dahulu, lalu bandingkan alasanmu dengan teman.

1. **Prediksi.** Berapa waktu tercepat untuk mengisi ketiga ember? ______ menit.
2. **Susun jadwal.** Lengkapi tabel berikut (tulis ember yang diisi tiap keran):

   | Waktu | Keran 1 | Keran 2 |
   |---|---|---|
   | 0–30 menit | | |
   | 30–60 menit | | |
3. **Jelaskan.** Mengapa mengisi ember satu per satu dengan satu keran (A penuh, lalu B, lalu C) **bukan** cara yang optimal? _________________________________________
4. **Buktikan.** Hitung selisih waktu antara cara satu keran dan cara dua keran. _________________________________________
5. **Coba perubahan.** Jika keran ke-2 rusak sehingga hanya ada **1 keran**, berapa waktu tercepat sekarang? Jelaskan. _________________________________________

**Diskusi:** Dalam aktivitas buku, mengisi ember 1 dan ember 2 hingga penuh lalu dilanjutkan dengan ember ke-3 bukanlah solusi yang optimal. Kita perlu **memecah pekerjaan menjadi beberapa bagian** dan memilih dengan saksama cara mengatur penugasan agar tercapai optimasi. Prinsip yang sama berlaku pada LKPD di atas: pekerjaan yang tidak saling bergantung bisa dikerjakan **paralel**.

### Latihan teracak — 4 soal baru + 1 soal flashback (15 menit)

Selesaikan **tanpa melihat kunci**. Jenis soalnya sengaja bervariasi agar kamu memilih cara berpikir yang tepat.

1. **Menganalisis benturan.** Dua kelompok ingin menggunakan satu proyektor pada pukul 09.00. Apa masalahnya? Prinsip penjadwalan apa yang dilanggar?
2. **Menemukan kesalahan jadwal.** Perhatikan jadwal berikut: 13.00–14.00 membaca buku; 13.30–14.30 belajar musik; 14.00–15.00 memasak. Di mana letak bentrokannya? Perbaiki jadwal itu.
3. **🔁 Flashback: algoritma.** Tuliskan algoritma 3 langkah untuk menyiapkan tas sekolah. Apakah urutannya penting? Jelaskan.
4. **Menyusun jadwal.** Kamu punya waktu 16.00–19.00 untuk: PR Matematika 45 menit, latihan basket 60 menit, makan malam 30 menit. Syarat: makan malam harus **setelah** basket. Buat jadwal tanpa bentrokan.
5. **Menilai paralel.** Apakah mendidihkan air sambil membaca buku termasuk kerja paralel? Jelaskan syaratnya — kapan dua kegiatan **tidak** bisa diparalelkan?

## 5. 🚦 Cek kemampuan dan tiket keluar (10 menit)

**Sebelum melihat pembahasan**, prediksikan berapa dari lima soal latihan yang dapat kamu jelaskan dengan benar: **____ / 5**.

Jawab tiga tiket keluar berikut tanpa catatan.

1. Apa itu optimasi penjadwalan? _____________________________
2. Kapan dua kegiatan bisa dikerjakan secara paralel? _____________________________
3. Beri satu contoh ketergantungan (prasyarat) dalam jadwalmu sendiri. _____________________________

**Tandai satu keadaan yang paling cocok dengan bukti jawabanmu:**

- 🟢 **Hijau** — Saya dapat menjelaskan penjadwalan, paralel, dan ketergantungan serta menyusun jadwal tanpa bentrokan.
- 🟡 **Kuning** — Saya memahami contoh, tetapi masih perlu mencoba kembali bagian __________________.
- 🔴 **Merah** — Saya belum dapat menjelaskan __________________ tanpa bantuan.

**Setelah memeriksa jawaban**, hitung skor latihan yang sebenarnya: **____ / 5**. Apakah sesuai prediksimu? Tuliskan **satu bukti konkret** dari jawaban yang benar atau belum benar dan **satu langkah perbaikan**.

**Bukti:** ____________________________________________________________________
**Langkah selanjutnya:** _______________________________________________________

**Rencana latihan berjarak (disesuaikan jadwal guru):** Coba lagi menyusun jadwal sore tanpa catatan setelah 3 hari, jelaskan beda paralel dan ketergantungan dengan contoh baru setelah 7 hari, lalu gabungkan penjadwalan dan algoritma dalam tantangan baru setelah 14 hari.

## 6. 🔑 Kunci jawaban dan pembahasan — buka setelah mencoba

<details>
<summary><strong>Tampilkan pembahasan latihan mandiri dan tiket keluar</strong></summary>

**Tiket masuk:** (1) Algoritma adalah langkah-langkah terstruktur untuk melakukan suatu pekerjaan; contoh jawaban beragam, yang penting langkahnya terurut. (2) Jadwal kemarin sore beragam; yang dinilai adalah kesadaran bahwa kegiatan punya waktu masing-masing dan bisa bertabrakan.

**Read & Recall:** Hal inti yang perlu muncul ialah optimasi penjadwalan menyusun kegiatan agar tidak bertabrakan dan selesai tepat waktu; sumber daya terbatas (satu ruang/proyektor/keran) tidak bisa dipakai dua kegiatan sekaligus; pekerjaan paralel dikerjakan bersamaan; pekerjaan yang bergantung harus menunggu prasyaratnya selesai.

**LKPD:** (1) **60 menit**. (2) Contoh jadwal: 0–30 menit keran 1 mengisi A dan keran 2 mengisi B; 30–60 menit keran 1 mengisi C (keran 2 menganggur). (3) Cara satu keran mengisi satu per satu memakan 90 menit, padahal ada keran kedua yang menganggur — pekerjaan yang tidak saling bergantung seharusnya dikerjakan paralel. (4) Selisih **30 menit** (90 − 60). (5) **90 menit**, karena satu keran hanya bisa mengisi satu ember dalam satu waktu: A 0–30, B 30–60, C 60–90.

**Latihan teracak:**

1. **Benturan sumber daya.** Hanya ada satu proyektor, dua kelompok tidak bisa memakainya pada waktu yang sama. Mereka harus dijadwalkan bergantian atau salah satu memakai proyektor lain.
2. **Bentrokan:** 13.30–14.00 membaca buku bertabrakan dengan belajar musik; 14.00–14.30 belajar musik bertabrakan dengan memasak. Perbaikan (salah satu yang benar, durasi tiap kegiatan tetap 60 menit): 13.00–14.00 membaca buku, 14.00–15.00 belajar musik, 15.00–16.00 memasak — atau urutan lain tanpa tumpang tindih.
3. Algoritma 3 langkah misalnya: masukkan buku → masukkan alat tulis → tutup dan letakkan di dekat pintu. Urutan penting karena langkah yang terlewat (misalnya buku tertinggal) baru ketahuan belakangan.
4. Contoh jadwal yang benar: 16.00–16.45 PR Matematika, 16.45–17.45 latihan basket, 17.45–18.15 makan malam (selesai sebelum 19.00, makan setelah basket). Jadwal lain yang memenuhi syarat dan tanpa bentrokan juga benar.
5. **Ya, termasuk paralel**, karena membaca buku tidak memakai kompor dan mendidihkan air tidak butuh perhatian penuh setiap saat. Dua kegiatan **tidak** bisa diparalelkan jika memakai sumber daya yang sama atau saling bergantung (misalnya merebus mi sebelum air mendidih).

**Tiket keluar:** (1) Menyusun urutan dan waktu kegiatan dengan cara terbaik agar tidak bertabrakan dan selesai tepat waktu. (2) Jika kedua kegiatan tidak memakai sumber daya yang sama dan tidak saling bergantung. (3) Jawaban beragam, misalnya harus mandi dulu sebelum memakai seragam, atau harus menyiapkan bahan dulu sebelum memasak.

</details>

---

**Sumber utama:** *Informatika untuk SMP/MTs Kelas VII* (Buku Siswa, PDF `BS_INFORMATIKA_VII.pdf`, **halaman PDF 24**, bagian 1.b Optimasi Penjadwalan) dan *Panduan Guru Informatika untuk SMP/MTs Kelas VII* (PDF `Panduan BG_INFORMATIKA_VII.pdf`, **halaman PDF 77–79**, topik Optimasi Penjadwalan dan aktivitas VII-BK-03-U). Angka ember pada LKPD adalah contoh latihan yang dibuat mengikuti prinsip aktivitas buku (memecah pekerjaan dan kerja paralel), bukan teks soal buku. Contoh baru dan latihan pada modul ini merupakan pengembangan pembelajaran.
