# Panduan Guru — Penelusuran Tree: Menulis Jalur dan Mengikuti Aturan

**Informatika SMP Kelas IX · Pertemuan 3 · Bab I Berpikir Komputasional dalam Analisis Data**

- [Modul belajar aktif](Informatika_Kelas_IX_Pertemuan_3_Modul_Aktif.md) memuat soal yang bisa dikerjakan dengan kertas dan pensil.
- [Penjelajah Tree](../../interaktif/kelas-ix/Informatika_IX_Pertemuan_3_Penelusuran_Tree%20(1).html) menyediakan contoh folder, simulasi labirin air, penelusuran aturan "boleh main", model pilah sampah, LKPD, dan kuis kilat. Bagikan satu berkas HTML. Siswa dapat membukanya di peramban tanpa internet dan mengunduh jawaban sebelum menutup laman. Pada perangkat bersama, minta siswa memuat ulang laman setelah mengunduh hasil.

Pembagian 2 JP (80 menit) adalah usulan. Pertemuan ini menerapkan pemahaman *tree* dari Pertemuan 1–2 (istilah, aturan, menyusun pohon) pada penelusuran: menulis jalur, menghitung waktu pada model labirin, dan mengikuti aturan keputusan — sebagai bekal menuju *graph* pada Pertemuan 4, tempat hubungan tidak lagi selalu bertingkat. Pertemuan ini mendukung elemen Berpikir Komputasional Fase D melalui pemodelan data berstruktur sederhana dalam persoalan sehari-hari.

## Tujuan dan bukti belajar

| Siswa mampu | Bukti yang diperiksa |
| --- | --- |
| Menuliskan jalur dari *root* menuju simpul tujuan | Menuliskan jalur dengan notasi panah tanpa melompati hubungan, pada contoh folder dan labirin. |
| Menentukan waktu pengisian dan menjelaskan pengisian bersamaan | Menyebut kelompok ruang yang penuh tiap jam dan menjelaskan bahwa waktu ditentukan panjang jalur terdalam. |
| Menelusuri pertanyaan "ya/tidak" sampai keputusan | Mencatat jawaban di setiap simpul hingga daun, serta menyebut data yang belum tersedia pada kasus Roni. |
| Menyusun *tree* keputusan sederhana | Membuat *tree* 2–3 pertanyaan dengan cabang berlabel dan menguji sedikitnya dua contoh secara konsisten. |

## Alur 80 menit

| Waktu | Kegiatan |
| --- | --- |
| 0–5 menit | Pembuka: tanyakan *root*, *child*, dan *leaf*; sampaikan tujuan dan manfaat pencatatan jejak. Jika siswa belum mengenali hubungan induk–anak, beri diagram tiga simpul. |
| 5–15 menit | Bagian Pahami: contoh folder; guru mencontohkan satu jalur; siswa menjelaskan mengapa tidak boleh melompat. Cek alasan berdasarkan ruas, bukan posisi gambar. |
| 15–35 menit | Labirin: prediksi individu, uji per jam berpasangan, catat kelompok ruang yang penuh bersamaan. Bedakan banyak ruang dari panjang jalur terdalam. |
| 35–60 menit | Aturan bermain: contoh penelusuran, lalu penelusuran individu Desi dan Amir, diskusi informasi Roni yang hilang. Minta siswa menyebut kondisi dan cabang sebelum keputusan. |
| 60–70 menit | Kelompok kecil menyusun *tree* sampah. Uji dua contoh dan perbaiki cabang yang belum jelas. |
| 70–80 menit | Lengkapi LKPD, bahas singkat jejak yang berbeda, dan refleksi. Jawaban misi dicatat selama simulasi; sesi akhir melengkapi dan memeriksa, bukan mulai menulis semua dari nol. |

**Kalimat penjelasan guru:** "Hari ini kita membuktikan jawaban dengan jejak. Pada labirin, telusuri induk sebelum anak. Pada aturan bermain, baca pertanyaannya, cek fakta, lalu ikuti cabang. Jika faktanya belum ada, jangan menebak. Tunjukkan informasi yang perlu ditanyakan."

## Jawaban acuan modul

**Tiket masuk.** *Leaf* adalah simpul yang tidak memiliki *child*; contoh *leaf* yang bukan berkas adalah folder kosong. *Parent* dari `KELAS IX` adalah `AKADEMIK`; *child* dari `AKADEMIK` adalah `KELAS VIII` dan `KELAS IX`.

**Peta konsep dan pemantik.** Hubungan ditentukan oleh ruas yang menghubungkan simpul, bukan kedekatan posisinya. Letak gambar dapat berubah tanpa mengubah hubungan *tree*.

**Labirin air (model sembilan simpul).** Jalur A ke I adalah **A → D → H → I; I penuh pada jam ke-3**. Tiga hubungan dari sumber yang sudah penuh pada jam ke-0, masing-masing menambah 1 jam. Jam ke-1: B, C, D; jam ke-2: E, F, G, H; jam ke-3: I. Semua penuh pada jam ke-3; cabang berbeda terisi bersamaan. **F penuh pada jam ke-2** melalui A → B → F.

**Aturan "boleh main".** Peta aturan lengkap ada di Bagian C modul. Jejak tiga pernyataan dari buku:

| Pernyataan | Jejak | Keputusan |
| --- | --- | --- |
| Desi (izin, Minggu, hujan lebat) | libur = ya → cerah = tidak | **Tidak boleh main.** Data izin tidak perlu diperiksa karena jalur sudah berakhir pada cuaca. |
| Amir (libur, cerah, belum PR, sudah izin) | libur = ya → cerah = ya → PR selesai = tidak | **Tidak boleh main.** Tidak perlu melanjutkan ke izin. |
| Roni (Kamis sore, cerah, sudah PR) | libur = tidak → perlu data waktu istirahat | **Belum dapat diputuskan.** Narasi belum memastikan waktu istirahat dan izin orang tua. Jika istirahat = tidak, berakhir pada tidak boleh main. Jika istirahat = ya, lanjut cerah = ya → PR = ya → perlu data izin. |

**Latihan campuran**

| Soal | Jawaban dan alasan |
| --- | --- |
| 1 | Jalur A ke D: **A → B → D**. Jalur langsung A → D salah karena tidak ada ruas A–D; satu-satunya jalan adalah melalui B. |
| 2 | Salah. Semua ruang penuh pada **jam ke-3**, bukan jam ke-8. F penuh pada **jam ke-2** melalui A → B → F. |
| 3 | **Tidak boleh main.** Jejak: libur = ya → cerah = ya → PR selesai = ya → izin orang tua = tidak → tidak boleh main. |
| 4 | Fakta yang belum tersedia: **waktu istirahat dan izin orang tua**. Tanpa data waktu istirahat, jalur tidak dapat dilanjutkan karena libur = tidak. "Belum diketahui" berbeda dari "tidak". |
| 5 | Dua *leaf* (pilih dua): `Laporan energi`, `Fotosintesis`, `Pecahan`, `Puisi`. Ciri yang diperiksa: tidak memiliki *child*. |

**Tiket keluar.** Jalur dari A ke C adalah **A → B → C** karena langkah A ke B dan B ke C sama-sama mempunyai ruas. I penuh pada **jam ke-3** (tiga hubungan × 1 jam); bukan jam ke-8 karena cabang berbeda terisi bersamaan. Saat data belum tersedia: **berhenti dan minta datanya**, jangan menebak.

**Contoh *tree* sampah (usulan).** "Apakah daun/sisa makanan yang diterima komposter sekolah?" Ya → tempat organik/komposter yang tersedia. Tidak → "Apakah botol/kertas bersih yang diterima bank sampah?" Ya → pilah ke wadah daur ulang. Tidak → wadah residu sesuai aturan sekolah. Uji daun: cabang ya; uji botol bersih: tidak → ya. Jika fasilitas berbeda, terima tindakan yang jelas, masuk akal, dan sesuai kondisi.

**Refleksi.** Refleksi bersifat personal; nilai ketepatan identifikasi kesulitan dan langkah perbaikan, bukan panjang tulisan.

## Rubrik formatif usulan (0–12)

Empat aspek, masing-masing 0–3. Gunakan untuk umpan balik; sesuaikan dengan kriteria sekolah. Refleksi tidak diberi skor. Kontribusi pada tugas kelompok dicatat terpisah agar hasil individu tetap terlihat.

| Aspek | 3 | 2 | 1 | 0 |
| --- | --- | --- | --- | --- |
| Jalur & waktu (latihan 1–2) | Jalur dan kelompok jam tepat; menjelaskan pengisian bersamaan. | Jalur/waktu utama tepat; rincian kelompok jam atau alasan belum lengkap. | Hanya sebagian simpul/urutan tepat; keliru menghitung cabang. | Tidak ada bukti benar/relevan. |
| Aturan keputusan (latihan 3) | Urutan, cabang, hasil tepat. | Sebagian besar tepat; satu langkah belum lengkap. | Ada kondisi benar, tetapi urutan/hasil belum benar. | Tidak ada bukti benar/relevan. |
| Kelengkapan data (latihan 4) | Menyebut waktu istirahat dan izin belum jelas, serta menjelaskan perlunya data sebelum memutuskan. | Menyebut satu data yang kurang dengan alasan tepat. | Menyadari data kurang tanpa menyebut data/alasan yang tepat. | Menebak semua kondisi atau tidak ada jawaban relevan. |
| *Tree* baru (Bagian D) | 2–3 pertanyaan, cabang dan hasil jelas; dua uji konsisten. | Struktur masuk akal, tetapi label atau salah satu uji belum lengkap. | Aturan sebagian relevan; hubungan/hasil uji tidak konsisten. | Tidak ada rancangan relevan. |

## Diferensiasi dan tindak lanjut

**Dukungan:** Gunakan 3–5 simpul dan kartu "ya/tidak"; guru mencontohkan satu langkah, lalu siswa melanjutkan sambil berbicara.

**Remedial jalur:** Siswa menunjuk setiap ruas A → D → H → I dan menuliskan induk setiap simpul sebelum menghitung waktu.

**Remedial keputusan:** Gunakan satu kasus lengkap, sorot fakta yang relevan, lalu minta penjelasan setiap pilihan cabang.

**Pengayaan:** Pada kasus buatan, ubah satu kondisi dan bandingkan jejak. Siswa menjelaskan data mana yang tidak perlu diperiksa ketika keputusan sudah tercapai.

**Tanpa komputer:** Gambar *tree* air di papan, letakkan kartu jam pada tiap simpul, dan telusuri aturan bermain dengan kartu pertanyaan. Siswa menjadi pembaca fakta, penelusur, dan pencatat secara bergantian.

**Miskonsepsi umum:** Menjumlahkan semua ruang menjadi total waktu; melompati simpul tengah; mengira kedekatan posisi pada gambar berarti ada hubungan; menganggap "belum diketahui" sama dengan "tidak"; mengira jawaban "ya" selalu berarti boleh; membaca keputusan sebelum sampai pada daun.

## Catatan sumber — tiga koreksi yang diterapkan

1. **Kondisi Roni (Buku Siswa hlm. 13):** Contoh daftar kondisi Pernyataan 1 menulis "Cuaca cerah: tidak", padahal cerita Roni menyebut cuaca cerah. Modul ini memakai fakta cerita (**cerah = ya**). "Kamis sore" juga belum cukup untuk memastikan waktu istirahat, dan izin orang tua tidak disebutkan.
2. **Model labirin (Buku Siswa hlm. 10–11, Gambar 1.8–1.9):** Model sembilan simpul pada modul ini dikembangkan dari prinsip gambar buku, bukan salinannya. Petunjuk di buku menyebut anak dari A adalah B, C, D, E, dan F serta anak dari C adalah H — guru yang memakai Gambar 1.8 asli akan memperoleh *tree* dan waktu pengisian yang berbeda. Pedoman jawaban modul ini hanya berlaku untuk model sembilan simpul.
3. **"Ayo, Bereksplorasi!" (Buku Siswa hlm. 14):** Bagian eksplorasi menyebut "struktur data graph", tetapi aktivitasnya menggunakan *tree* keputusan. Modul ini memperlakukannya sebagai *tree* keputusan, sesuai isi aktivitasnya.

## Rujukan

- *Informatika untuk SMP/MTs Kelas IX (Edisi Revisi, 2025)*, Buku Siswa, Bab I Subbab A hlm. cetak 10–14 untuk Aktivitas "Membuat Struktur Data Tree dari Kasus Sederhana" (labirin air, Gambar 1.8–1.9), Aktivitas "Melakukan Penelusuran Aturan pada Struktur Data Tree" (aturan "boleh main", Gambar 1.10–1.11, Pernyataan Roni, Desi, Amir), kegiatan "Ayo, Bereksplorasi!" tentang *tree* penanganan sampah sekolah, dan "Ayo, Refleksi!".
- *Panduan Guru Informatika untuk SMP/MTs Kelas IX (Edisi Revisi, 2025)*, Bab I hlm. cetak 58–63 untuk pengalaman memahami, mengaplikasi, dan merefleksi kedua aktivitas Subbab A.
- *Panduan Mata Pelajaran Informatika Fase D–F (2025)*, hlm. cetak 11 untuk Capaian Pembelajaran Berpikir Komputasional Fase D (dipahami sebagai rujukan umum, bukan target yang seluruhnya selesai dalam pertemuan ini).
