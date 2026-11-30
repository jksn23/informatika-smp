# Uji Skill — Modul Pembelajaran Aktif Informatika Kelas VIII, Pertemuan 1

**Bab:** Analisis Data  
**Topik:** Memilih cara menemukan data — *sort*, *filter*, VLOOKUP, dan HLOOKUP  
**Waktu:** 2 JP / 80 menit sebagai asumsi rancangan yang dapat diubah guru  
**Model:** Diskusi singkat, demonstrasi, simulasi kartu tanpa komputer, dan latihan mandiri  
**Sumber isi:** Buku Siswa *Informatika untuk SMP/MTs Kelas VIII (Edisi Revisi)*, Bab I, khususnya hlm. 3–11 (pencarian data dan aktivitas AD-K8-01). Contoh data perpustakaan, pertanyaan, dan rubrik di bawah dirancang untuk modul ini.

> **Untuk guru:** Ini contoh hasil uji skill `desain-pembelajaran-smp`. Tujuan operasional di bawah diturunkan dari topik Buku Siswa, belum dipetakan ke ATP sekolah. Karena ini pertemuan pembuka kelas VIII dan riwayat pelajaran kelas tidak diketahui, tiket masuk memeriksa pengetahuan prasyarat. Pengulangan berjarak disiapkan untuk pertemuan berikutnya.

## A. Ringkasan pelaksanaan untuk guru

### Tujuan dan bukti belajar

Sesudah pembelajaran, siswa dapat:

1. **Memilih** *sort*, *filter*, atau *lookup* sesuai masalah pencarian data, dengan alasan yang tepat pada sedikitnya dua contoh.
2. **Menelusuri** pasangan kode–judul dalam tabel vertikal dan horizontal, serta menjelaskan perbedaan arah pencariannya.
3. **Mendiagnosis** pencarian yang gagal saat kode tidak tersedia dan menjelaskan arti pencocokan tepat (`FALSE`).

**Bukti belajar:** jawaban tiket masuk, lembar simulasi kelompok, latihan individu, dan tiket keluar.

### Alat dan jadwal

Sediakan kertas atau papan tulis, empat kartu kode buku (`B01`, `B02`, `B03`, `B04`), empat kartu judul, dan satu kartu kode penguji `B05`. Jika tersedia komputer, kegiatan bisa didemonstrasikan pada aplikasi pengolah lembar kerja. Semua aktivitas tetap bisa dikerjakan di kertas.

| Tahap | Durasi | Bukti yang diperiksa |
| --- | ---: | --- |
| Tiket masuk diagnostik | 7 menit | Dua jawaban prasyarat |
| Peta konsep dan pemantik | 11 menit | Penjelasan hubungan strategi |
| Penjelasan dan contoh terpandu | 14 menit | Prediksi hasil lookup |
| LKPD simulasi berpasangan/kelompok | 20 menit | Tabel hasil pencarian dan alasan |
| Baca–tutup–ingat–cek | 8 menit | Catatan ingatan dan koreksi |
| Latihan individu campuran | 10 menit | Lima jawaban beralasan |
| Tiket keluar dan refleksi | 5 menit | Tiga jawaban dan rencana belajar |
| Pembahasan korektif | 5 menit | Perbaikan satu kesalahan |
| **Total** | **80 menit** | |

## B. Lembar belajar siswa

### 1. Pemantik dan tiket masuk — 7 menit

Di perpustakaan sekolah, satu buku dapat dikenali dari **kode**. Bagaimana petugas menemukan judul buku dari kode tanpa membaca semua judul satu per satu?

**Tanpa melihat catatan**, tulis jawaban berdasarkan pengetahuanmu saat ini. Tidak apa-apa jika masih ragu.

1. Dalam daftar nilai siswa, bagaimana kamu menemukan nilai **terbesar** dengan lebih cepat?
2. Dalam tabel berisi banyak kelas, bagaimana kamu menampilkan **hanya** baris dari kelas VIII B?

Jawaban 1: ................................................................................

Jawaban 2: ................................................................................

**Prediksi diri:** Dari dua pertanyaan ini saya memperkirakan mampu menjelaskan dengan tepat ___ / 2.

### 2. Peta hubungan konsep — 11 menit

```text
                 ANALISIS DATA
                       |
             TABEL BERISI DATA
                       |
          Pertanyaannya apa?
             /      |       \
     Urutkan      Saring      Cari pasangan
       SORT        FILTER       LOOKUP
                                 /     \
                        Kunci di      Kunci di
                        kolom kiri    baris atas
                           |              |
                        VLOOKUP       HLOOKUP
                                 |
                         Periksa hasil
                     ditemukan / tidak ada
```

**Hubungan penting:**

- **Sort** mengubah urutan data, misalnya dari kode terkecil ke terbesar.
- **Filter** menampilkan data yang memenuhi syarat, misalnya buku yang berada di Rak C.
- **Lookup** mencari *kunci* seperti `B03` untuk mengambil informasi pasangannya, misalnya judul buku.
- **VLOOKUP** mencari kunci di **kolom paling kiri** dari rentang dan mengambil nilai dari kolom lain pada **baris yang sama**.
- **HLOOKUP** mencari kunci di **baris teratas** dari rentang dan mengambil nilai dari baris lain pada **kolom yang sama**.

**Diskusikan dengan teman:** Jika petugas ingin mengetahui judul dari kode `B03`, mengapa sekadar mengurutkan atau menyaring tabel belum langsung menjawab pertanyaan tentang *pasangan kode–judul*?

### 3. Materi inti dan contoh — 14 menit

Bayangkan petugas memiliki tabel seperti ini. Data buku di bawah adalah **contoh buatan untuk latihan**, bukan data perpustakaan yang sebenarnya.

**Tabel vertikal pada rentang `A2:C5`**

| Baris | A — Kode | B — Judul buku | C — Rak |
| ---: | --- | --- | --- |
| 2 | B01 | Atlas Indonesia | Rak A |
| 3 | B02 | Cerita Nusantara | Rak B |
| 4 | B03 | Eksperimen Sains | Rak C |
| 5 | B04 | Matematika Seru | Rak D |

Untuk mencari **judul** berkode `B03` secara manual, telusuri kolom A sampai menemukan `B03` pada baris 4. Kemudian bergerak ke kolom B di **baris yang sama**. Jawabannya **Eksperimen Sains**.

Contoh rumus dalam aplikasi lembar kerja:

```text
=VLOOKUP("B03",$A$2:$C$5,2,FALSE)
```

Artinya, cari `B03` pada kolom pertama dalam rentang `A2:C5`, ambil isi kolom ke-**2** pada baris yang cocok, lalu minta **kecocokan persis** (`FALSE`). Tanda `$` mengunci alamat rentang ketika rumus disalin. Pemisah argumen bisa berupa koma atau titik koma sesuai pengaturan aplikasi.

Sekarang informasi kode–judul yang sama disusun mendatar.

**Tabel horizontal pada rentang `E1:H2`**

| Baris | E | F | G | H |
| --- | --- | --- | --- | --- |
| 1 — Kode | B01 | B02 | B03 | B04 |
| 2 — Judul | Atlas Indonesia | Cerita Nusantara | Eksperimen Sains | Matematika Seru |

Untuk `B02`, temukan kodenya pada **baris atas** (kolom F), kemudian turun ke baris kedua dalam **kolom yang sama**. Hasilnya **Cerita Nusantara**.

```text
=HLOOKUP("B02",$E$1:$H$2,2,FALSE)
```

Pada HLOOKUP, angka `2` menunjukkan **baris kedua** dari rentang. Jika mencari `B05` dengan `FALSE`, kode tersebut tidak ditemukan dan aplikasi lembar kerja umumnya menampilkan **`#N/A`**. Periksa ketepatan kode dan isi tabel. Untuk pencarian *exact match* (`FALSE`), tabel **tidak harus diurutkan**, berbeda dari pencocokan mendekati (`TRUE`) yang memerlukan pengaturan pengurutan yang sesuai.

**Coba prediksi sebelum melihat jawabannya:** Dari tabel vertikal, apakah `=VLOOKUP("B04",$A$2:$C$5,3,FALSE)` mengembalikan judul atau rak? Jelaskan mengapa.

### 4. LKPD — Simulasi pencarian tanpa komputer, 20 menit

**Produk yang dikumpulkan:** tabel hasil pencarian, jawaban alasan, dan kesimpulan kelompok. Kerjakan dalam pasangan atau kelompok kecil. Bila ada tiga anggota, gunakan peran **penjaga data**, **pencari kode**, dan **pemeriksa alasan**. Tukar peran setelah dua pencarian.

1. Susun empat kartu kode menjadi **kolom kiri**, dengan kartu judul di **kolom kanan** dan setiap pasangan berada pada baris sama. Pilih anggota yang menyebutkan kode `B01`, `B03`, lalu `B05`.
2. Cari kode dari atas ke bawah. Jika ditemukan, tunjukkan judul pada baris sama. Jika tidak ditemukan, nyatakan hasilnya dengan jelas.
3. Ubah susunan kartu menjadi **baris kode** di atas dan **baris judul** di bawah. Lakukan pencarian `B02` dan `B04` dari kiri ke kanan.
4. Bersama-sama tentukan cara pencarian yang tepat pada tiap situasi dan tuliskan **alasan berdasarkan letak kode**.

| Kode | Susunan tabel | Hasil pencarian | Cara/arah pencarian | Alasan singkat |
| --- | --- | --- | --- | --- |
| B01 | Vertikal | ........ | ........ | ........ |
| B03 | Vertikal | ........ | ........ | ........ |
| B05 | Vertikal | ........ | ........ | ........ |
| B02 | Horizontal | ........ | ........ | ........ |
| B04 | Horizontal | ........ | ........ | ........ |

**Diskusi kelompok:** Jika kartu kode dipindah ke kolom paling kanan, apakah contoh rumus VLOOKUP tadi masih dapat dipakai begitu saja untuk menemukan judul di sebelah kirinya? Bagian mana yang harus diperbaiki pada susunan tabel atau pendekatan pencarian?

**Kesimpulan kelompok:** Kami memilih VLOOKUP ketika .................... dan HLOOKUP ketika ....................

### 5. Baca – tutup – ingat – cek, 8 menit

1. **Baca 2 menit** bagian peta konsep dan contoh di atas.
2. **Tutup materi 3 menit.** Tanpa melihat catatan, tuliskan perbedaan *sort*, *filter*, dan *lookup*, serta langkah menemukan `B03` pada tabel vertikal.
3. **Periksa 2 menit** dengan membuka materi. Beri tanda ✓ untuk tepat, ~ untuk belum lengkap, dan ? untuk belum diingat.
4. **Perbaiki 1 menit** satu gagasan bertanda ~ atau ? dengan kalimat sendiri.

Tulisan ingatanku: ...........................................................................

Bagian yang perlu diperbaiki: ...........................................................

### 6. Latihan mandiri campuran, 10 menit

Tutup bagian contoh dan tuliskan **alasan**. Soal bercampur agar kamu belajar memilih strategi yang tepat.

1. Petugas ingin menampilkan **hanya** buku pada `Rak C`. Pilih *sort*, *filter*, atau *lookup*. Mengapa?
2. Dari tabel vertikal `A2:C5`, apa hasil `=VLOOKUP("B02",$A$2:$C$5,2,FALSE)`? Sebutkan posisi baris dan kolom hasilnya.
3. Rani ingin mengambil judul berkode `B04` dari tabel horizontal `E1:H2`. Fungsi mana yang sesuai? Jelaskan arah pencariannya.
4. Bima berkata, “Jika memakai `FALSE`, kode yang hampir sama boleh dianggap cocok.” Apakah tepat? Apa yang terjadi bila ia mencari `B05`?
5. Dalam daftar nilai siswa, guru ingin mengetahui **nilai tertinggi lebih dahulu** tanpa mencari pasangan kode dari tabel lain. Tindakan yang sesuai apa? Jelaskan bedanya dengan *lookup*.

**Prediksi skor sebelum memeriksa:** ___ / 5 jawaban akan tepat.

### 7. Tiket keluar dan refleksi, 5 menit

**Tanpa membuka materi**, jawab singkat.

1. Apa perbedaan arah penelusuran VLOOKUP dan HLOOKUP?
2. Apa arti `FALSE` dalam contoh rumus pencarian?
3. Jika hasil `#N/A` muncul saat mencari kode, apa dua hal yang perlu kamu periksa?

Sesudah mendapat umpan balik, tandai statusmu berdasarkan **bukti jawaban**.

- [ ] **Hijau.** Saya mampu menjelaskan dua arah *lookup* dan alasan jawabannya. Bukti saya adalah nomor ___ yang benar. Saya akan mencoba kasus baru.
- [ ] **Kuning.** Saya masih keliru pada nomor ___ karena ___. Saya akan memeriksa pembahasan dan mengerjakan ulang tanpa melihat jawaban.
- [ ] **Merah.** Saya kesulitan pada konsep ___. Saya akan meminta contoh lebih sederhana, kemudian mencoba lagi.

## C. Panduan guru — kunci, umpan balik, dan tindak lanjut

> **Gunakan bagian ini setelah siswa menyelesaikan percobaan pertama.** Jika modul dibagikan sebagai asesmen, pisahkan halaman guru dari halaman siswa.

### Kunci diagnostik dan prediksi contoh

- Tiket masuk 1. Mengurutkan nilai dari tertinggi ke terendah dengan *sort* adalah jawaban yang sesuai. Cara lain yang dapat dipertanggungjawabkan boleh didiskusikan.
- Tiket masuk 2. Gunakan *filter* dengan syarat kelas VIII B.
- Prediksi pada materi inti. Rumus VLOOKUP berkode `B04` dengan indeks kolom `3` menghasilkan **Rak D**, karena kolom ketiga adalah `Rak`.

### Kunci LKPD dan diskusi

| Kode | Susunan | Hasil | Cara |
| --- | --- | --- | --- |
| B01 | Vertikal | Atlas Indonesia | Telusuri kolom kode, lalu ambil judul pada baris sama |
| B03 | Vertikal | Eksperimen Sains | Telusuri kolom kode, lalu ambil judul pada baris sama |
| B05 | Vertikal | Tidak ditemukan | Tidak ada kunci `B05` pada tabel |
| B02 | Horizontal | Cerita Nusantara | Telusuri baris kode, lalu ambil judul pada kolom sama |
| B04 | Horizontal | Matematika Seru | Telusuri baris kode, lalu ambil judul pada kolom sama |

**Diskusi pemindahan kolom kode:** VLOOKUP standar membutuhkan kunci pada kolom paling kiri dari rentang. Siswa dapat memindahkan kolom kode ke kiri, mengubah struktur data, atau memakai pendekatan lain pada pembelajaran lanjutan. Terima alasan yang menjelaskan mengapa posisi kunci menentukan cara kerja fungsi.

### Kunci latihan mandiri

1. **Filter**, karena kebutuhan petugas adalah menampilkan baris yang memenuhi satu syarat (`Rak C`), tanpa mengambil nilai pasangan dari kode lain.
2. **Cerita Nusantara**, yakni pada **baris 3 kolom B**. Kode `B02` berada pada baris 3 kolom A dan hasil diambil dari kolom kedua rentang.
3. **HLOOKUP**. Temukan `B04` pada baris pertama di kolom H, lalu ambil judul pada baris kedua kolom H, yaitu **Matematika Seru**.
4. **Tidak tepat**. `FALSE` berarti cocok persis. `B05` tidak ada, sehingga hasil pada aplikasi lembar kerja umumnya `#N/A`. Jangan menganggap `B04` sebagai pasangan dari `B05`.
5. **Sort**, yakni mengurutkan nilai dari terbesar ke terkecil. *Lookup* mengambil informasi pasangan berdasarkan kunci, bukan mengurutkan nilai.

**Kunci tiket keluar:** (1) VLOOKUP mencari di kolom paling kiri, sedangkan HLOOKUP mencari di baris teratas. (2) `FALSE` meminta kecocokan persis. (3) Periksa ejaan/format kode dan keberadaan kode pada tabel rujukan.

### Rubrik ringkas pemeriksaan kerja kelompok

| Aspek | 2 — Tercapai | 1 — Mulai tercapai | 0 — Perlu pendampingan |
| --- | --- | --- | --- |
| Ketepatan pasangan | Hasil ditemukan/tidak ditemukan benar seluruhnya | Sebagian benar | Mayoritas salah atau kosong |
| Alasan arah pencarian | Menyebut kolom/baris kunci dan posisi hasil secara tepat | Alasan masih sebagian | Belum bisa menjelaskan |
| Kesimpulan dan koreksi | Membedakan VLOOKUP/HLOOKUP serta memperbaiki kesalahan | Dapat membedakan dengan bantuan | Belum membedakan |

Skor maksimum **6**, digunakan sebagai umpan balik formatif. Untuk siswa yang masih keliru, gunakan hanya dua pasangan kartu dan minta tunjukkan baris/kolom yang sama sebelum kembali ke rumus. Untuk siswa yang sudah siap, minta mereka membuat tabel kode lain dan menguji kasus “tidak ditemukan”.

### Rencana pengulangan berjarak

- **Pertemuan berikutnya:** Mulai dengan dua pertanyaan tanpa catatan tentang beda *filter* dan *lookup* serta posisi kunci pada VLOOKUP.
- **Sekitar hari ke-3 atau ke-7:** Minta siswa menggambar ulang satu tabel vertikal dan horizontal dari ingatan, lalu memeriksa hasilnya.
- **Sekitar hari ke-14:** Campurkan pertanyaan *sort/filter/lookup* dengan topik Analisis Data yang sudah diajarkan pada saat itu. Sesuaikan jadwal dengan kalender kelas sebenarnya.

**Catatan pemeriksaan sumber:** Buku Siswa Kelas VIII Edisi Revisi, Bab I hlm. 3–11 menjelaskan data mentah, *sort/filter*, pencarian vertikal/horizontal, parameter `FALSE`, hasil `#N/A`, dan simulasi *unplugged* AD-K8-01. Rancangan contoh perpustakaan, alokasi waktu, asesmen, dan aktivitas refleksi dibuat khusus sebagai pengujian skill berdasarkan `AGENTS.md`, `../pedagogi/AI_LEARNING_AGENT_FRAMEWORK.md`, dan pedoman riset pengguna. Verifikasi kesesuaian dengan ATP dan kebutuhan siswa dilakukan oleh guru.
