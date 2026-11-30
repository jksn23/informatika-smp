# 🏠 Tugas Rumah — Misi Kode Biner di Sekitar Kita

**Mata pelajaran:** Informatika  
**Kelas:** VII  
**Pertemuan:** 4  
**Bab:** I — Berpikir Komputasional untuk Penyelesaian Masalah  
**Topik:** Representasi Data (Biner)  
**Perkiraan waktu:** 25–35 menit  
**Nama:** __________________________________ **Kelas:** ______ **Tanggal:** __________

## 🎯 Misi belajarmu

Setelah mengerjakan tugas ini, kamu diharapkan mampu:

1. Menjelaskan bagaimana satu bit mewakili dua keadaan yang telah disepakati.
2. Membaca deret bit dan menggunakan operasi **OR** untuk membandingkan dua catatan.
3. Menentukan data yang bernilai `0` pada kedua catatan serta menjelaskan alasanmu.

## 📌 Petunjuk pengerjaan

- Kerjakan secara mandiri menggunakan kertas dan pensil. Kamu tidak memerlukan internet atau komputer.
- Bacalah setiap kasus dengan teliti. Perhatikan urutan huruf dan posisi bit.
- Tuliskan alasan pada soal yang meminta penjelasan. Jawaban angka saja belum menunjukkan cara berpikirmu.
- Kamu boleh membuka kembali modul Pertemuan 4 setelah menyelesaikan latihan mengingat pada bagian pertama.

## 1. 🧠 Tantangan ingatan — Brain Dump (2 menit)

**Tutup buku, modul, dan catatanmu.** Selama dua menit, tuliskan tiga hal yang masih kamu ingat tentang representasi data biner.

1. ______________________________________________________________________
2. ______________________________________________________________________
3. ______________________________________________________________________

Setelah selesai, buka kembali modul Pertemuan 4. Beri tanda ✓ pada hal yang sudah tepat dan perbaiki bagian yang masih keliru.

## 2. 🔎 Ingat aturan sebelum memulai

Pada tugas peminjaman barang berikut, gunakan kesepakatan ini.

- `0` = barang **tidak dipinjam**.
- `1` = barang **dipinjam**.
- Satu bit mewakili satu barang. Posisi A, B, C, dan seterusnya harus tetap sama pada setiap deret.
- Operasi **OR** bernilai `1` jika setidaknya satu keadaan bernilai `1`. Hasilnya `0` hanya jika kedua keadaan bernilai `0`.

| Senin | Selasa | Senin OR Selasa |
|:---:|:---:|:---:|
| 0 | 0 | **0** |
| 0 | 1 | **1** |
| 1 | 0 | **1** |
| 1 | 1 | **1** |

## 3. ✏️ Misi utama — 6 soal materi baru

### Soal 1 — Membuat kode dua keadaan

Buat satu pertanyaan tentang kegiatan atau benda di sekolah yang hanya memiliki dua kemungkinan jawaban, yaitu **ya** atau **tidak**.

- Pertanyaanmu: __________________________________________________________
- Arti bit `1`: ___________________________________________________________
- Arti bit `0`: ___________________________________________________________

Mengapa pertanyaan tersebut dapat dicatat menggunakan satu bit?

___________________________________________________________________________

### Soal 2 — Membaca deret bit

Petugas kelas mencatat barang yang dipinjam. Urutan barang sudah ditetapkan sebagai berikut.

| Posisi | A | B | C | D | E |
|---|---|---|---|---|---|
| Barang | Buku tulis | Pensil | Penghapus | Penggaris | Rautan |

Kode yang tercatat adalah **`01011`**. Ingat, `1` berarti dipinjam dan `0` berarti tidak dipinjam.

a. Barang apa saja yang dipinjam? _________________________________________

b. Barang apa saja yang tidak dipinjam? __________________________________

### Soal 3 — Membandingkan peminjaman dua hari

Perhatikan catatan peminjaman enam perlengkapan kelas berikut.

| Posisi | Barang | Senin | Selasa | Senin OR Selasa |
|:---:|---|:---:|:---:|:---:|
| A | Buku gambar | 1 | 0 | ____ |
| B | Penggaris | 0 | 0 | ____ |
| C | Gunting | 1 | 1 | ____ |
| D | Lem | 0 | 1 | ____ |
| E | Spidol | 1 | 0 | ____ |
| F | Penghapus | 0 | 0 | ____ |

a. Tuliskan deret hasil OR dari A sampai F. **`_ _ _ _ _ _`**

b. Barang apa saja yang tidak dipinjam pada Senin maupun Selasa?

___________________________________________________________________________

c. Jelaskan bagaimana kamu menemukan barang-barang tersebut.

___________________________________________________________________________

___________________________________________________________________________

### Soal 4 — Temukan kesalahan

Dina melihat sebuah barang dipinjam pada Senin dan Selasa. Ia menulis `1 OR 1 = 2` karena barang tersebut dipinjam dua kali.

a. Apakah jawaban Dina benar? ____________________________________________

b. Tuliskan hasil OR yang benar dan jelaskan alasannya.

___________________________________________________________________________

___________________________________________________________________________

### Soal 5 — Bagaimana jika data berubah?

Kembali ke tabel pada Soal 3. Ternyata pada hari Selasa, **penggaris (posisi B)** berubah dari `0` menjadi `1` karena dipinjam.

a. Tuliskan deret OR yang baru dari A sampai F. **`_ _ _ _ _ _`**

b. Berapa barang yang sekarang tidak dipinjam pada kedua hari? ______ barang.

c. Barang apa yang masih tidak dipinjam pada kedua hari? __________________

### Soal 6 — Rancang catatanmu sendiri

Buat contoh pencatatan peminjaman **empat barang** untuk dua hari. Kamu bebas memilih barang yang biasa ditemukan di rumah atau sekolah.

| Posisi | A | B | C | D |
|---|---|---|---|---|
| Nama barang | __________ | __________ | __________ | __________ |
| Hari pertama | ____ | ____ | ____ | ____ |
| Hari kedua | ____ | ____ | ____ | ____ |
| Hasil OR | ____ | ____ | ____ | ____ |

a. Tuliskan deret bit hari pertama: **`_ _ _ _`**

b. Tuliskan deret bit hari kedua: **`_ _ _ _`**

c. Barang apa yang tidak dipinjam pada kedua hari? ________________________

d. Jelaskan mengapa urutan barang harus tetap sama pada kedua hari.

___________________________________________________________________________

___________________________________________________________________________

## 4. 🔁 Flashback — mengingat materi daftar (*list*)

Dua soal berikut mengulang materi struktur data berupa daftar. Kerjakan berdasarkan materi daftar yang telah dipelajari di kelas.

### Soal 7 — Apakah urutan selalu penting?

Perhatikan dua daftar berikut.

- **Daftar perlengkapan:** buku, pensil, penghapus.
- **Daftar giliran presentasi:** Ayu, Bima, Citra.

a. Daftar mana yang urutannya dapat diubah tanpa mengubah tujuan utamanya? __________________

b. Daftar mana yang perlu mempertahankan urutan? __________________________

c. Jelaskan alasanmu.

___________________________________________________________________________

### Soal 8 — Hubungan daftar dan deret bit

Deret bit untuk ruang A sampai F harus selalu dibaca dengan urutan posisi yang sama.

Mengapa aturan ini mirip dengan daftar yang memiliki urutan, seperti daftar giliran presentasi? Apa akibatnya jika posisi bit ditukar tetapi label ruang tidak diperbarui?

___________________________________________________________________________

___________________________________________________________________________

___________________________________________________________________________

## 5. 🚦 Periksa pekerjaan dan refleksikan

Sebelum dikumpulkan, periksa kembali pekerjaanmu.

- [ ] Jumlah bit pada setiap deret sama dengan jumlah barang yang dicatat.
- [ ] Arti `0` dan `1` digunakan secara konsisten.
- [ ] Posisi barang tidak berubah antara hari pertama dan hari kedua.
- [ ] Saya menuliskan alasan pada soal yang meminta penjelasan.

Pilih refleksi yang paling sesuai dengan bukti dari jawabanmu.

- 🟢 **Hijau** — Saya dapat membaca deret bit, menghitung OR, dan menjelaskan alasannya tanpa bantuan.
- 🟡 **Kuning** — Saya memahami sebagian, tetapi masih perlu berlatih pada bagian __________________________.
- 🔴 **Merah** — Saya masih kesulitan pada bagian __________________________ dan membutuhkan contoh bertahap.

**Satu hal yang sudah saya kuasai:**

___________________________________________________________________________

**Satu hal yang akan saya tanyakan atau latih kembali:**

___________________________________________________________________________

**Cara mengumpulkan:** Serahkan lembar tugas ini atau jawaban di buku tulis pada pertemuan Informatika berikutnya.

> Tidak apa-apa jika beberapa soal terasa menantang. Cobalah mengingat, periksa posisi setiap bit, lalu perbaiki alasanmu. Proses mencoba dan memperbaiki adalah bagian penting dari belajar.

---

**Acuan materi:** Modul Belajar Aktif Informatika Kelas VII Pertemuan 4 — *Representasi Data (Biner)*. Soal dan contoh perlengkapan pada tugas rumah ini merupakan pengembangan latihan dari materi tersebut.
