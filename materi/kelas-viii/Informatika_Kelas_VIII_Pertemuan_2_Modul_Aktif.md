# 📘 Modul Belajar Aktif Informatika Kelas VIII — Pertemuan 2

**Bab I** — Analisis Data  
**Topik** — Mencari posisi dan mengambil informasi dengan MATCH, INDEX, dan CHOOSE  
**Alokasi rancangan** — 2 JP / 80 menit  
**Moda** — Lembar kerja komputer atau simulasi tabel di kertas  
**Sumber utama** — *Informatika untuk SMP/MTs Kelas VIII*, Buku Siswa Edisi Revisi, Bab I, bagian *Pencarian Data dengan Fungsi Reference* (hlm. 14–20) dan aktivitas AD-K8-02. Contoh mata pelajaran di bawah merupakan adaptasi latihan.

**Berkas pendamping** — [LKPD siswa](../../tugas/kelas-viii/Informatika_Kelas_VIII_Pertemuan_2_LKPD_Siswa.md) · [Panduan guru dan kunci](Informatika_Kelas_VIII_Pertemuan_2_Panduan_Guru.md)

## Tujuan pembelajaran

Setelah pertemuan ini, siswa dapat:

1. **Membedakan hasil** MATCH (posisi relatif), INDEX (isi sel), CHOOSE (pilihan berdasarkan nomor), dan VLOOKUP (informasi pasangan dari tabel).
2. **Menentukan hasil atau menyusun rumus** untuk mengambil informasi dari tabel dengan MATCH, INDEX, CHOOSE, serta gabungan INDEX + MATCH.
3. **Menjelaskan pengaruh perubahan urutan data** terhadap hasil rumus berdasarkan bukti baris atau kolom, lalu memperbaiki jawaban setelah umpan balik.

**Bukti keberhasilan** — Siswa dapat menyelesaikan sekurangnya empat dari lima misi LKPD dan menerangkan mengapa posisi relatif berbeda dari nomor baris lembar kerja.

## 1. 🏁 Tiket masuk — Ingat pertemuan 1 (8 menit)

**Kerjakan sendiri tanpa membuka catatan selama 3 menit.** Tuliskan jawaban dan satu alasan singkat. Setelah selesai, diskusikan hasil dengan pasangan dan periksa bersama guru.

1. Tabel kode mata pelajaran disusun **menurun** dengan kode di kolom paling kiri. Fungsi pencarian yang telah kamu pelajari adalah ... . Mengapa?
2. Jika kode-kode disusun **mendatar** pada baris teratas tabel, fungsi yang sesuai adalah ... . Mengapa?
3. Pada `=VLOOKUP("SEN",A2:C5,2,FALSE)`, apa arti `FALSE`? Jika kode `SEN` tidak ada, apa yang mungkin muncul?

Tuliskan satu hal yang masih kamu ingat tentang *sort* atau *filter* dari pertemuan sebelumnya.

## 2. 🗺️ Peta konsep — Kebutuhan menentukan fungsi (10 menit)

```text
                         TABEL DATA
                              │
                Apa yang ingin diketahui?
                              │
         ┌────────────────────┼─────────────────────┐
         │                    │                     │
   Informasi pasangan    Posisi suatu kode    Memilih dari daftar
         │                    │                     │
  VLOOKUP / HLOOKUP          MATCH                 CHOOSE
         │                    │                     │
  contoh: nama IPA      contoh: IPA urutan 2   contoh: pilihan ke-2
                              │
                              ▼
                     INDEX memakai posisi
                              │
                       mengambil isi sel
                              │
                  MATCH + INDEX bekerja sama
                cari posisi → ambil nilai terkait
```

| Fungsi | Pertanyaan yang dijawab | Jenis hasil |
| --- | --- | --- |
| `MATCH` | Kode ini berada pada urutan ke berapa di rentang? | **Nomor posisi relatif** |
| `INDEX` | Apa isi sel pada posisi baris dan kolom tertentu dalam rentang? | **Nilai/teks dari sel** |
| `CHOOSE` | Apa pilihan bernomor tertentu dari daftar yang ditulis? | **Isi pilihan** |
| `VLOOKUP` (kilas balik) | Apa informasi pasangan sebuah kode dari kolom lain? | **Nilai/teks pasangan** |

**Pertanyaan pasangan** — Jika `MATCH` menghasilkan angka `3`, bolehkah langsung kita simpulkan bahwa kode ada di baris ke-3 lembar kerja? Jelaskan menggunakan awal rentangnya.

## 3. 🧠 Materi inti, contoh, dan *Read & Recall* (18 menit)

### A. Kenali tabel rujukan

Tabel dimulai dari kolom A sampai C. **Baris 1 adalah judul**, sehingga rentang data sebenarnya adalah `A2:C5`.

| Baris lembar kerja | A — Kode | B — Nama Mata Pelajaran | C — Kelompok |
| ---: | --- | --- | --- |
| **1** | **Kode** | **Nama** | **Kelompok** |
| 2 | MAT | Matematika | Numerasi |
| 3 | IPA | Ilmu Pengetahuan Alam | Sains |
| 4 | BIN | Bahasa Indonesia | Bahasa |
| 5 | IPS | Ilmu Pengetahuan Sosial | Sosial |

**Ingat dua jenis nomor.** Pada rentang `A2:A5`, `MAT` berada di **posisi relatif 1** walaupun terletak pada **baris lembar kerja 2**. `BIN` berada di **posisi relatif 3** walaupun terletak pada **baris lembar kerja 4**.

### B. MATCH — Menemukan posisi relatif

```text
=MATCH("BIN",$A$2:$A$5,0)
```

Hasilnya **`3`** karena BIN adalah data ketiga dalam `A2:A5`. Argumen `0` meminta **cocok persis**. Jika kode tidak ada dalam rentang, pencarian ini dapat menghasilkan `#N/A`.

### C. INDEX — Mengambil isi berdasarkan koordinat relatif

```text
=INDEX($A$2:$C$5,2,2)
```

Hasilnya **`Ilmu Pengetahuan Alam`**, yaitu isi baris relatif ke-2 dan kolom relatif ke-2 dalam rentang `A2:C5` (sel `B3`).

### D. CHOOSE — Memilih satu isi dari daftar

```text
=CHOOSE(2,"Rabu","Kamis","Jumat")
```

Hasilnya **`Kamis`**. Angka `2` mengambil nilai urutan kedua dari tiga pilihan yang ditulis di dalam rumus.

### E. MATCH + INDEX — Mencari posisi kemudian mengambil nama

```text
=INDEX($B$2:$B$5,MATCH("IPA",$A$2:$A$5,0))
```

Urutannya ialah **cari posisi IPA** di kolom A dengan MATCH (hasil `2`), kemudian **ambil nama ke-2** dari kolom B dengan INDEX. Hasil akhir **`Ilmu Pengetahuan Alam`**.

Tanda `$` menjaga rentang tetap ketika rumus disalin. Aplikasi lembar kerja bisa menggunakan titik koma `;` sebagai pemisah argumen, bergantung pengaturan bahasa atau wilayah. Gunakan rumus dengan pemisah yang sesuai perangkatmu.

**Baca → Tutup → Ingat → Cek**

1. **2 menit** — Amati tabel, peta konsep, serta empat contoh rumus di atas.
2. **2 menit** — Tutup modul. Pada kertas, tulis dari ingatan apa yang dihasilkan MATCH, INDEX, dan CHOOSE, lalu buat satu contoh alur MATCH → INDEX.
3. **1 menit** — Buka kembali modul. Lingkari bagian yang sudah benar dan perbaiki satu kekeliruan dengan tinta berbeda.

> Berusaha mengingat tanpa melihat catatan adalah bagian dari latihan. Jawaban yang belum tepat menunjukkan bagian yang perlu diperiksa ulang.

## 4. 🔀 LKPD, simulasi, dan diskusi (23 menit)

Kerjakan **[LKPD Pertemuan 2](../../tugas/kelas-viii/Informatika_Kelas_VIII_Pertemuan_2_LKPD_Siswa.md)** bersama pasangan. Tugasnya mencakup **lima misi campuran** yang meminta kalian memilih fungsi, menghitung hasil, dan memberikan alasan. Empat misi melatih konsep baru dan satu misi mengingat kembali VLOOKUP dari pertemuan 1.

**Pembagian kegiatan** — 15 menit misi, 5 menit diskusi, 3 menit koreksi.

**Diskusi utama** — Bagaimana jika baris-baris data diubah urutannya, tetapi setiap kode tetap berpasangan dengan nama yang benar? Apakah rumus yang menggunakan nomor posisi tetap dan rumus yang mencari posisi dengan MATCH akan memberi hasil yang sama? Jelaskan dengan tabel baru dalam LKPD.

**Bagi peran** — Siswa A membaca kode dan menelusuri posisi, siswa B mengecek pasangan nama dan menantang alasannya. Tukar peran sesudah misi ketiga. Diskusikan dengan bukti isi sel, bukan tebakan.

**Tanpa komputer** — Gambar tabel di kertas dan hitung urutan relatif mulai dari sel kiri-atas rentang. **Dengan komputer** — Ketik tabel di A1:C5, uji rumus pada sel kosong, lalu bandingkan dengan prediksi awal.

## 5. ✍️ Kuis formatif campuran (11 menit)

**Tutup catatan.** Pilih satu jawaban terbaik dan tulis alasan singkat pada setiap soal. Nilaimu membantu menentukan latihan berikutnya.

**1.** Untuk tabel pada bagian 3, hasil `=MATCH("BIN",A2:A5,0)` adalah ...

A. `3`  
B. `4`  
C. `Bahasa Indonesia`

Alasan: ....................................................................

**2.** Hasil `=VLOOKUP("IPA",A2:C5,2,FALSE)` adalah ...

A. `Sains`  
B. `Ilmu Pengetahuan Alam`  
C. `2`

Alasan: ....................................................................

**3.** Hasil `=INDEX(A2:C5,4,2)` adalah ...

A. `Ilmu Pengetahuan Alam`  
B. `Sosial`  
C. `Ilmu Pengetahuan Sosial`

Alasan: ....................................................................

**4.** Hasil `=CHOOSE(2,"Rabu","Kamis","Jumat")` adalah ...

A. `Kamis`  
B. `Rabu`  
C. `Jumat`

Alasan: ....................................................................

**5.** Bagaimana hasil `=INDEX(B2:B5,MATCH("SEN",A2:A5,0))` ketika kode `SEN` tidak tercantum dalam tabel?

A. Nama pada posisi terdekat akan otomatis diambil.  
B. `#N/A`. Periksa ketepatan kode atau keberadaan data rujukan.  
C. `0` karena tidak ada nama mata pelajaran.

Alasan: ....................................................................

**Sebelum dikoreksi**, prediksi jumlah jawabanmu yang benar dari lima soal: ...... / 5.

## 6. 🚦 Tiket keluar dan kalibrasi diri (6 menit)

Jawab **tanpa melihat modul** dengan satu kalimat untuk tiap nomor.

1. Mengapa posisi `BIN` menurut MATCH adalah `3`, sedangkan BIN terlihat pada baris lembar kerja `4`?
2. Apa yang dikembalikan oleh INDEX ketika diberi posisi baris dan kolom yang valid?
3. Apa perbedaan cara CHOOSE memilih nilai dibandingkan INDEX?

Setelah guru membahas kuis, catat **skor nyata** ...... / 5 dan bandingkan dengan prediksimu ...... / 5.

Pilih tanda berdasarkan **bukti jawaban**.

- 🟢 **Hijau** — Saya dapat menjelaskan posisi relatif dan mengambil nilai dengan tepat. Bukti soal yang berhasil: ......
- 🟡 **Kuning** — Saya memahami sebagian, tetapi salah pada langkah ...... . Satu hal yang akan saya coba ulang: ......
- 🔴 **Merah** — Saya masih memerlukan contoh bertahap untuk fungsi ...... . Pertanyaan saya kepada guru: ......

## 7. 🔑 Koreksi, umpan balik, dan latihan berjarak (4 menit)

Bandingkan jawaban dengan pembahasan guru **setelah** mencoba secara mandiri. Untuk tiap kesalahan, tulis **dugaan awal → hasil yang benar → alasan perbaikannya**. Cek empat contoh pada bagian 3 sebagai pembahasan langsung tentang posisi, nilai sel, pilihan, dan gabungan fungsi. Kunci lengkap LKPD dan kuis tersedia di **panduan guru** untuk dibagikan saat sesi koreksi.

**Tantangan kilas balik setelah pertemuan** — Tanpa membuka modul, jawab lagi pertanyaan singkat berikut pada **hari ke-3, ke-7, dan ke-14** (guru dapat menyesuaikan jadwal).

1. Jika kode ada di kolom pertama sebuah tabel menurun, kapan VLOOKUP cocok digunakan? *(Pertemuan 1)*
2. Apa yang dihasilkan `MATCH("IPS",A2:A5,0)` untuk tabel saat ini? *(Pertemuan 2)*
3. Mengapa INDEX membutuhkan informasi posisi? *(Pertemuan 2)*

**Catatan untuk guru** — Pembagian 80 menit serta penekanan fungsi merupakan rancangan operasional. Sesuaikan dengan jadwal JP, kesiapan siswa, dan urutan pembelajaran sekolah. Buku Siswa menjadi dasar konsep fungsi, sedangkan data contoh, pertanyaan, dan kuis dibuat untuk kebutuhan modul ini.
