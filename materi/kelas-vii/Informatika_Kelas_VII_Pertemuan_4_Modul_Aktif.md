# Representasi Data (Biner) — Modul Belajar Aktif Informatika SMP Kelas VII

**Pertemuan 4 · Bab I Berpikir Komputasional · 2 JP**  
**Nama siswa:** ____________________ **Kelas:** ______ **Tanggal:** __________

> **Konteks:** Modul ini mengikuti urutan topik pada Buku Guru, yaitu setelah pembahasan struktur data (*list*). Pertanyaan pengulangan tentang daftar digunakan jika materi tersebut memang sudah diajarkan. Seluruh pertanyaan di sini merupakan latihan formatif, bukan tes tertutup.

## Tujuan belajar

Setelah kegiatan, kamu dapat:

1. **Menjelaskan** cara mewakili dua keadaan dengan bit `0` dan `1`, sesuai arti yang disepakati.
2. **Membaca dan membandingkan** deret bit yang mewakili pemakaian ruang pada dua hari dengan posisi A–L yang sama.
3. **Menentukan dan menjelaskan** ruang yang tidak dipinjam pada kedua hari dengan memeriksa pasangan bit atau menggunakan aturan **OR**.

**Alat:** kertas dan pensil. Jika ada perangkat, buka `Informatika_Kelas_VII_Pertemuan_4_Interaktif.html`. Kegiatan tetap bisa diselesaikan tanpa komputer.

## 1. 🏁 Tiket masuk — ingat tanpa melihat catatan (5 menit)

Jawab dengan bahasamu sendiri. **Tutup catatan terlebih dahulu.**

1. Pada pelajaran daftar (*list*), apa kegunaan daftar saat kita harus mencatat beberapa barang atau nama? ___________________________________________________________
2. Mengapa urutan pada daftar giliran presentasi perlu diperhatikan? ___________________________________________________________

**Diskusi singkat:** Jika dua daftar mencatat ruang A sampai L, apa yang dapat salah ketika urutannya berbeda?

## 2. 🗺️ Peta konsep dan inti materi (15 menit)

```text
MASALAH NYATA: RUANG DIPINJAM ATAU TIDAK?
                        │
                        ▼
                 DUA KEADAAN
             0 = tidak dipinjam
               1 = dipinjam
                        │
                        ▼
              SATU BIT PER RUANG
     Ruang A, B, C, ... L (posisi tetap)
                        │
                        ▼
            DUA DERET BIT / DUA HARI
                    Senin + Selasa
                        │
            ┌───────────┴───────────┐
            ▼                       ▼
     BANDINGKAN PASANGAN       GABUNGKAN DENGAN OR
     0 dan 0 = kosong          0 OR 0 = 0
     pada kedua hari           lainnya = 1
            └───────────┬───────────┘
                        ▼
          HITUNG RUANG DENGAN HASIL 0
```

### Apa itu bit?

**Bit** adalah satu digit biner yang bernilai `0` atau `1`. Agar bermakna, kita **menentukan aturan lebih dahulu**. Dalam kasus peminjaman ruangan, `0` berarti **ruangan tidak dipinjam** dan `1` berarti **ruangan dipinjam**. Dalam kasus lain, artinya dapat disepakati berbeda, misalnya `1` = jawaban *ya* dan `0` = jawaban *tidak*.

Contoh pertanyaan yang punya dua kemungkinan jawaban adalah **“Apakah ruang musik sedang dipinjam?”**. Pertanyaan **“Apa kegiatan favoritmu?”** mempunyai banyak kemungkinan jawaban sehingga perlu diubah lebih dahulu menjadi pertanyaan ya/tidak jika hendak dicatat dengan satu bit.

### Mengapa urutan penting?

Deret `101` untuk ruang **A, B, C** berarti A dipinjam, B tidak dipinjam, C dipinjam. Jika ruang B dan C ditukar tetapi labelnya tidak diubah, informasi yang dibaca menjadi keliru. Setiap **posisi** harus selalu mewakili ruang yang sama.

### Menggabungkan dua hari dengan OR

**OR** menghasilkan `1` apabila setidaknya salah satu hari mencatat ruangan **dipinjam**. Hasil `0` hanya terjadi ketika **kedua hari sama-sama 0**.

| Senin | Selasa | Senin OR Selasa | Makna |
|:---:|:---:|:---:|---|
| 0 | 0 | **0** | Tidak dipinjam pada kedua hari |
| 0 | 1 | **1** | Dipinjam pada Selasa |
| 1 | 0 | **1** | Dipinjam pada Senin |
| 1 | 1 | **1** | Dipinjam pada kedua hari |

**Ingat:** OR bukan penjumlahan biasa. `1 OR 1 = 1`, bukan `2`.

## 3. 🧠 Read & Recall — tutup materi selama 2 menit (5 menit)

1. Baca kembali arti `0`, `1`, posisi bit, dan aturan OR.
2. **Tutup buku dan layar.** Selama **2 menit**, tulis semua yang kamu ingat tentang keempat hal itu.
3. Buat contoh satu pasangan bit yang berarti **ruang kosong pada kedua hari**.
4. Periksa kembali penjelasan. Lingkari konsep yang masih sulit dijelaskan tanpa melihat.

**Catatan ingatanku:**

............................................................................................

............................................................................................

> Sulit mengingat beberapa hal itu wajar. Usaha mengingat, kemudian memeriksa dan memperbaiki jawaban, adalah bagian dari proses belajar.

## 4. 🔀 LKPD Peminjaman Ruang — penyelidikan data (25 menit)

**Konteks:** Sekolah memiliki ruang **A sampai L**. Kode disusun **berurutan dari A ke L**, satu digit untuk satu ruang. Angka `1` berarti dipinjam, `0` berarti tidak dipinjam.

**Data dari Buku Guru (aktivitas VII-BK-05-U):**

```text
Ruang   A B C D E F G H I J K L
Senin   1 0 1 0 0 1 0 0 1 0 1 0
Selasa  1 0 0 1 0 0 0 0 0 1 1 1
```

Kerjakan sendiri lebih dahulu, lalu bandingkan alasanmu dengan teman.

1. **Prediksi.** Berapa ruang yang tidak dipinjam pada **kedua hari**? ______ ruang.
2. **Teliti.** Lingkari ruang yang mempunyai pasangan bit `(0,0)`. Tulis huruf ruangnya: ____________________
3. **Buktikan.** Lengkapi deret **Senin OR Selasa** berikut sesuai posisi A–L: `_ _ _ _ _ _ _ _ _ _ _ _`.
4. **Jelaskan.** Mengapa menghitung seluruh angka `0` pada baris Senin saja belum cukup? ______________________________________________________
5. **Coba perubahan.** Jika ruang E pada Selasa berubah dari `0` menjadi `1`, apakah jumlah ruang kosong pada kedua hari bertambah, berkurang, atau tetap? Jelaskan. _________________________________________

**Simulasi interaktif:** Dalam halaman HTML, ubah status sebuah ruangan lalu prediksi dan bandingkan hasil. Setelah mencoba data asli, muat **skenario latihan** untuk menguji apakah aturan yang sama tetap berlaku.

### Latihan teracak — 4 soal baru + 1 soal flashback (15 menit)

Selesaikan **tanpa melihat kunci**. Jenis soalnya sengaja bervariasi agar kamu memilih cara berpikir yang tepat.

1. **Membaca kode.** Untuk ruang A–C, deret `010` berarti ruang mana yang dipinjam? Jelaskan.
2. **Membandingkan dua hari.** Untuk ruang A–C, Senin = `100` dan Selasa = `010`. Ruang mana yang tidak dipinjam pada kedua hari? Tuliskan alasan berdasarkan pasangan bit.
3. **🔁 Flashback: daftar.** Mengapa nama pada daftar giliran presentasi harus dijaga urutannya? Hubungkan dengan pentingnya urutan ruang A–L pada deret bit.
4. **Memeriksa aturan.** Seorang siswa menulis `1 OR 1 = 2` karena menjumlahkan dua hari. Apa kesalahannya, dan apa hasil yang benar?
5. **Memilih representasi.** Mana yang bisa dicatat memakai **satu bit per jawaban**: (a) “Apakah ruang komputer dipinjam?” atau (b) “Kegiatan ekstrakurikuler apa yang kamu ikuti?” Jelaskan pilihanmu.

## 5. 🚦 Cek kemampuan dan tiket keluar (10 menit)

**Sebelum melihat pembahasan**, prediksikan berapa dari lima soal latihan yang dapat kamu jelaskan dengan benar: **____ / 5**.

Jawab tiga tiket keluar berikut tanpa catatan.

1. Apa makna bit `0` dalam kasus peminjaman ruang ini? ______________________
2. Kapan hasil `Senin OR Selasa` bernilai `0`? _____________________________
3. Mengapa posisi A–L harus konsisten di kedua hari? _______________________

**Tandai satu keadaan yang paling cocok dengan bukti jawabanmu:**

- 🟢 **Hijau** — Saya dapat menjelaskan arti bit dan OR serta menentukan ruang kosong tanpa catatan.
- 🟡 **Kuning** — Saya memahami contoh, tetapi masih perlu mencoba kembali bagian __________________.
- 🔴 **Merah** — Saya belum dapat menjelaskan __________________ tanpa bantuan.

**Setelah memeriksa jawaban**, hitung skor latihan yang sebenarnya: **____ / 5**. Apakah sesuai prediksimu? Tuliskan **satu bukti konkret** dari jawaban yang benar atau belum benar dan **satu langkah perbaikan**.

**Bukti:** ____________________________________________________________________  
**Langkah selanjutnya:** _______________________________________________________

**Rencana latihan berjarak (disesuaikan jadwal guru):** Coba lagi pasangan OR tanpa catatan setelah 3 hari, jelaskan data peminjaman dengan contoh baru setelah 7 hari, lalu gabungkan kode biner dan daftar dalam tantangan baru setelah 14 hari.

## 6. 🔑 Kunci jawaban dan pembahasan — buka setelah mencoba

<details>
<summary><strong>Tampilkan pembahasan latihan mandiri dan tiket keluar</strong></summary>

**Tiket masuk:** (1) Daftar mengelompokkan beberapa item agar mudah dicatat, dibaca, atau dikelola. (2) Urutan menentukan giliran, sehingga perubahan urutan dapat mengubah siapa yang maju terlebih dahulu. Dua daftar ruang harus mempertahankan posisi label yang sama.

**Read & Recall:** Hal inti yang perlu muncul ialah bit memiliki dua nilai, arti nilainya harus disepakati, tiap posisi berhubungan dengan satu ruang, dan OR menghasilkan 0 hanya bila kedua input bernilai 0.

**LKPD:** (1) **4 ruang**. (2) **B, E, G, H**, karena pada masing-masing ruang Senin dan Selasa sama-sama `0`. (3) `101101001111`. (4) Baris Senin belum menunjukkan apakah ruang yang tidak dipakai Senin ternyata dipakai Selasa. (5) **Berkurang menjadi 3 ruang**, karena E tidak lagi kosong pada kedua hari.

**Latihan teracak:**

1. **B saja**. `0` pada A dan C berarti tidak dipinjam, `1` pada B berarti dipinjam.
2. **C**. A memiliki `(1,0)`, B `(0,1)`, dan C `(0,0)`.
3. Urutan menentukan giliran peserta. Pada deret bit, urutan menentukan ruang mana yang diwakili setiap digit. Mengubah urutan tanpa mengganti label akan menyesatkan pembacaan.
4. **`1 OR 1 = 1`**. OR menyatakan **apakah pernah dipinjam**, bukan jumlah berapa kali dipinjam.
5. **(a)**. Pertanyaan (a) memiliki jawaban ya/tidak. Pertanyaan (b) membuka lebih dari dua kemungkinan dan perlu diubah menjadi pertanyaan ya/tidak yang lebih spesifik jika ingin memakai satu bit.

**Tiket keluar:** (1) Tidak dipinjam. (2) Ketika Senin dan Selasa sama-sama `0`. (3) Agar pasangan bit yang dibandingkan merujuk ke ruang yang sama.

</details>

---

**Sumber utama:** *Informatika untuk SMP/MTs Kelas VII* (Buku Siswa, PDF `referensi/buku/kelas-vii/buku-siswa/BS_INFORMATIKA_VII.pdf`, **halaman PDF 26**, bagian d. Representasi Data) dan *Panduan Guru Informatika untuk SMP/MTs Kelas VII* (PDF `referensi/buku/kelas-vii/panduan-guru/Panduan BG_INFORMATIKA_VII.pdf`, **halaman PDF 81–83**, topik Representasi Data Biner dan aktivitas VII-BK-05-U). Contoh baru dan latihan pada modul ini merupakan pengembangan pembelajaran.
