# Kunci Jawaban dan Rubrik Guru — Tugas Rumah Pertemuan 4

**Mata pelajaran:** Informatika  
**Kelas:** VII  
**Topik:** Representasi Data (Biner)  
**Tugas siswa:** `Informatika_Kelas_VII_Pertemuan_4_Tugas_Rumah.md`

## Tujuan dan rancangan tugas

Tugas ini memeriksa kemampuan siswa untuk membaca representasi dua keadaan, menjaga konsistensi posisi bit, menerapkan OR pada dua catatan, dan menyampaikan alasan. Tugas dapat dikerjakan di rumah tanpa perangkat digital.

| Kelompok soal | Nomor | Proporsi | Cakupan |
|---|---:|---:|---|
| Materi baru — representasi data biner | 1–6 | 75% | Membuat aturan bit, membaca kode, OR, analisis kesalahan, perubahan data, dan membuat contoh |
| Flashback — struktur data daftar | 7–8 | 25% | Fungsi daftar dan pentingnya urutan |

Proporsi flashback mengacu pada materi struktur data berupa daftar yang muncul sebelum representasi data dalam urutan Buku Guru. Pastikan topik daftar memang telah diajarkan di kelas. Jika belum, ganti soal 7–8 dengan pengulangan materi yang benar-benar sudah dipelajari.

## Kunci jawaban dan pembahasan

### Brain Dump

Jawaban dapat beragam. Gagasan inti yang diharapkan mencakup:

- Bit adalah satu digit biner dengan nilai `0` atau `1`.
- Arti `0` dan `1` harus ditetapkan sesuai konteks.
- Satu posisi bit mewakili satu data tertentu dan urutannya harus konsisten.
- OR bernilai `1` jika setidaknya satu input bernilai `1`. OR hanya bernilai `0` pada pasangan `0,0`.

### Soal 1 — Membuat kode dua keadaan

Jawaban bervariasi. Contoh:

- Pertanyaan: “Apakah lampu ruang belajar sedang menyala?”
- `1` = menyala.
- `0` = tidak menyala.
- Satu bit cukup karena pertanyaan memiliki dua kemungkinan jawaban yang sudah diberi kode.

Terima konteks lain selama pertanyaannya benar-benar memiliki dua jawaban dan arti bit dijelaskan secara konsisten.

### Soal 2 — Membaca deret bit

Kode `01011` dibaca berurutan dari A sampai E.

- Dipinjam: **Pensil (B), Penggaris (D), dan Rautan (E)**.
- Tidak dipinjam: **Buku tulis (A) dan Penghapus (C)**.

Penjelasan: bit pertama `0` merujuk A, bit kedua `1` merujuk B, dan seterusnya. Jangan membaca deret tanpa mencocokkan posisi dengan label barang.

### Soal 3 — Membandingkan peminjaman dua hari

| Posisi | Barang | Senin | Selasa | OR |
|:---:|---|:---:|:---:|:---:|
| A | Buku gambar | 1 | 0 | **1** |
| B | Penggaris | 0 | 0 | **0** |
| C | Gunting | 1 | 1 | **1** |
| D | Lem | 0 | 1 | **1** |
| E | Spidol | 1 | 0 | **1** |
| F | Penghapus | 0 | 0 | **0** |

- Deret OR: **`101110`**.
- Barang yang tidak dipinjam pada kedua hari: **Penggaris (B) dan Penghapus (F)**.
- Alasan: hanya pasangan `0,0` menghasilkan OR `0`. Posisi B dan F sama-sama memiliki `0` pada Senin dan Selasa.

### Soal 4 — Temukan kesalahan

Pernyataan Dina **tidak benar**. Hasil `1 OR 1` adalah **`1`**.

OR menjawab apakah kondisi “dipinjam” terjadi pada setidaknya satu hari. Operasi ini tidak menghitung berapa kali peminjaman terjadi. Jika yang ingin dihitung adalah frekuensi peminjaman, diperlukan cara pencatatan atau perhitungan yang berbeda.

### Soal 5 — Bagaimana jika data berubah?

Ketika bit Selasa pada posisi B berubah dari `0` menjadi `1`, pasangan B berubah dari `(0,0)` menjadi `(0,1)`.

- Deret OR baru: **`111110`**.
- Jumlah barang yang tidak dipinjam pada kedua hari: **1 barang**.
- Barang tersebut adalah **Penghapus (F)**.

Perubahan ini menghilangkan Penggaris dari daftar barang yang tidak pernah dipinjam karena pada Selasa barang itu sudah dipinjam.

### Soal 6 — Rancang catatan sendiri

Jawaban bervariasi. Contoh berikut dapat digunakan sebagai acuan.

| Posisi | A | B | C | D |
|---|---|---|---|---|
| Nama barang | Buku | Pensil | Penghapus | Penggaris |
| Hari pertama | 1 | 0 | 0 | 1 |
| Hari kedua | 0 | 0 | 1 | 1 |
| Hasil OR | 1 | 0 | 1 | 1 |

- Hari pertama: `1001`.
- Hari kedua: `0011`.
- Hasil OR: `1011`.
- Barang yang tidak dipinjam pada kedua hari: **Pensil (B)**.

Nilai penuh diberikan untuk contoh apa pun yang memiliki empat barang berbeda, memakai urutan A–D yang konsisten, menerapkan arti bit dengan benar, dan menghitung OR serta kesimpulan secara tepat.

### Soal 7 — Apakah urutan selalu penting?

- Daftar perlengkapan dapat diubah urutannya tanpa mengubah barang yang perlu disiapkan.
- Daftar giliran presentasi perlu mempertahankan urutan karena posisi nama menentukan giliran tampil.

Terima penjelasan lain yang setara selama siswa dapat membedakan daftar yang hanya mengelompokkan item dan daftar yang urutannya menentukan hasil.

### Soal 8 — Hubungan daftar dan deret bit

Urutan daftar giliran dan posisi bit sama-sama menentukan informasi yang dirujuk oleh setiap posisi. Jika posisi bit ditukar tetapi label ruang tidak diperbarui, kode dapat dibaca sebagai ruang yang salah. Akibatnya, kesimpulan tentang ruang yang dipinjam atau tidak dipinjam menjadi keliru.

## Rubrik penilaian formatif

Gunakan rubrik berikut sebagai umpan balik. Skor membantu melihat bagian yang sudah dikuasai dan bagian yang perlu diajarkan kembali.

| Nomor | Kriteria | Skor maksimum |
|---:|---|---:|
| 1 | Membuat pertanyaan dua keadaan dan menetapkan arti `0` serta `1` dengan jelas | 2 |
| 2 | Membaca kode sesuai urutan dan mengidentifikasi barang dipinjam/tidak dipinjam | 2 |
| 3 | Mengisi OR dengan benar, menemukan B dan F, serta memberi alasan pasangan `(0,0)` | 3 |
| 4 | Mengoreksi `1 OR 1` dan menjelaskan makna OR | 2 |
| 5 | Menghitung hasil OR setelah perubahan dan menentukan sisa barang yang tidak dipinjam | 2 |
| 6 | Menyusun data empat barang dengan urutan konsisten, kode benar, dan kesimpulan OR benar | 3 |
| 7 | Membedakan daftar yang urutannya fleksibel dan daftar yang perlu urutan tetap | 2 |
| 8 | Menghubungkan konsistensi posisi daftar dengan posisi bit serta menjelaskan akibat perubahan posisi | 2 |
|  | **Total** | **18** |

Untuk soal terbuka, berikan skor berdasarkan ketepatan konsep dan kualitas alasan. Jawaban dengan contoh berbeda tetap dapat memperoleh skor penuh.

## Tindak lanjut berdasarkan hasil

- **Siswa masih keliru membaca posisi bit:** gunakan tiga barang berlabel A–C. Minta siswa memasangkan satu digit dengan satu label sebelum membaca seluruh deret.
- **Siswa menganggap `1 OR 1 = 2`:** kembali ke pertanyaan “Apakah barang pernah dipinjam?” dan bedakan hasil logika dengan hitungan frekuensi.
- **Siswa hanya menghitung angka nol pada satu hari:** minta siswa membandingkan pasangan bit pada posisi yang sama di dua hari.
- **Siswa sudah menguasai semua soal:** tantang siswa menambah jumlah barang atau hari, lalu menjelaskan bagaimana urutan label dipertahankan.

## Catatan guru

1. Tugas ini dirancang untuk sekitar 25–35 menit dan dapat dikumpulkan pada pertemuan berikutnya.
2. Dua soal flashback membahas daftar (*list*). Pertahankan jika siswa sudah mempelajari topik tersebut sebelum Pertemuan 4.
3. Refleksi hijau/kuning/merah digunakan untuk menentukan bantuan atau tantangan berikutnya, bukan sebagai label kemampuan tetap.

## Sumber acuan

- *Informatika untuk SMP/MTs Kelas VII (Edisi Revisi)*, Buku Siswa, halaman PDF 26, bagian “Representasi Data”.
- *Panduan Guru Informatika untuk SMP/MTs Kelas VII*, halaman PDF 81–83, tujuan pembelajaran, aktivitas unplugged “Peminjaman Ruangan”, pemodelan bit, dan operasi OR.
- Modul Belajar Aktif Informatika Kelas VII Pertemuan 4 dan panduan pedagogis proyek `AGENTS.md`.
