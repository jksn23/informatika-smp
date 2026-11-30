---
name: desain-web-pembelajaran-interaktif
description: Merancang, membangun, atau memperbaiki web pembelajaran interaktif SMP kelas VII-IX dengan visualisasi konsep, aktivitas siswa, simulasi, animasi bermakna, dan objek 3D bila relevan. Gunakan ketika guru meminta halaman atau aplikasi web belajar yang menarik secara visual, dapat dieksplorasi, dan membantu pemahaman siswa.
---

# Desain Web Pembelajaran Interaktif SMP

Ubah materi ajar menjadi pengalaman belajar web yang dapat digunakan siswa SMP. Utamakan **pemahaman konsep, tindakan siswa, dan bukti belajar**. Visual yang menarik harus memperjelas hubungan, proses, atau akibat tindakan. Gunakan Bahasa Indonesia yang sesuai usia siswa kecuali guru meminta bahasa lain.

## Hubungan dengan skill pembelajaran

- Saat bekerja dalam proyek guru, baca `AGENTS.md`, dokumen riset belajar, materi pertemuan, tujuan pembelajaran, sumber kurikulum, serta halaman web yang sudah ada jika relevan.
- Jika skill `desain-pembelajaran-smp` tersedia dan pengguna juga meminta menyusun isi materi, gunakan alur pedagogiknya untuk menetapkan tujuan, konsep, tugas, dan asesmen. Skill ini menangani **pengalaman web dan implementasinya** berdasarkan rancangan tersebut. Keduanya dapat digunakan dalam satu permintaan.
- Bila materi sudah tersedia, pertahankan akurasi isi, tingkat kelas, urutan prasyarat, dan maksud guru. Perbaiki redaksi seperlunya agar cocok untuk interaksi di layar. Jangan mengarang CP/TP/ATP, sumber, materi pelajaran sebelumnya, atau jawaban yang belum dapat diverifikasi.
- Gunakan riset pengguna sesuai konteks: retrieval practice, spaced repetition saat riwayat tersedia, interleaving setelah siswa memahami dasar, peta hubungan konsep, tantangan bertahap, feedback korektif, serta refleksi hijau/kuning/merah dengan bukti. Jangan memaksakan aktivitas yang tidak sesuai tujuan.

## Rancang pengalaman dari tujuan belajar

1. **Pahami konteks.** Tentukan kelas, mata pelajaran, topik/pertemuan, 1-3 tujuan teramati, pemahaman awal, perangkat siswa, sarana jaringan, waktu, serta bentuk hasil yang diminta (mockup, prototipe, atau aplikasi berjalan). Gunakan informasi yang ada; tulis asumsi berpengaruh jika diperlukan.
2. **Buat pemetaan internal.** Untuk setiap tujuan, tulis `konsep/miskonsepsi -> representasi visual -> tindakan siswa -> respons sistem -> bukti pemahaman`. Setiap visualisasi besar harus mendukung setidaknya satu tujuan. Rinciannya ada di [pola-aktivitas-belajar.md](references/pola-aktivitas-belajar.md).
3. **Pilih representasi.** Gunakan teks singkat, ilustrasi, bagan, grafik, animasi 2D, manipulatif, simulasi, atau 3D berdasarkan apa yang perlu dipahami siswa. Pakai 3D ketika sudut pandang, bentuk ruang, skala, posisi, atau manipulasi objek benar-benar menambah informasi. Baca [visual-3d-dan-motion.md](references/visual-3d-dan-motion.md) bila memerlukan animasi atau 3D.
4. **Susun alur.** Mulai dari orientasi atau pertanyaan prediksi, lanjutkan eksplorasi terbimbing, kesempatan mencoba dan menjelaskan, feedback setelah usaha siswa, uji pemahaman singkat, kemudian refleksi dan langkah lanjut. Sesuaikan dengan durasi dan materi. Beri kontrol untuk mengulang, mengatur kecepatan, atau mengembalikan keadaan simulasi saat relevan.
5. **Bentuk desain antarmuka.** Buat hierarki visual yang jelas, tipografi terbaca, ilustrasi yang konsisten, satu fokus utama per tahap, dan affordance yang mudah dikenali. Rancang tampilan mobile serta input sentuh dan keyboard. Baca [desain-ux-edukasi.md](references/desain-ux-edukasi.md) saat menyusun layout dan gaya visual.
6. **Bangun hasil nyata.** Periksa struktur proyek dan gunakan stack, komponen, konfigurasi, serta pola kode yang sudah ada. Bila membuat proyek baru, pilih stack sederhana yang cukup untuk kebutuhan. Gunakan Three.js atau React Three Fiber hanya bila kebutuhan 3D membenarkannya. Tulis interaksi yang berfungsi, termasuk keadaan awal, loading, salah/benar, retry, reset, dan fallback bila relevan. Jangan meninggalkan tombol atau objek yang tampak aktif tetapi tidak bekerja.
7. **Periksa di jalur normal.** Jalankan build/lint/test yang tersedia dan uji perilaku melalui halaman/aplikasi yang biasa dipakai pengguna. Periksa desktop dan mobile, sentuh/keyboard, alur latihan, serta tampilan tanpa WebGL atau dengan reduced motion bila fitur tersebut digunakan. Ikuti [uji-kualitas.md](references/uji-kualitas.md). Perbaiki kegagalan yang dapat ditangani sebelum menyerahkan.

Saat skill pendukung tersedia dalam lingkungan agen, gunakan secara selektif sesuai tugas. Skill UI/UX membantu desain dan aksesibilitas, skill Three.js membantu adegan, interaksi, animasi, serta optimasi 3D, dan skill frontend membantu implementasi sesuai framework. Baca hanya skill pendukung yang diperlukan pada pekerjaan tersebut; keputusan pedagogis tetap mengacu pada tujuan belajar dan panduan guru.

## Aturan pengalaman belajar

- **Interaksi harus menghasilkan keputusan.** Contoh: mengubah parameter, mengurutkan konsep, memprediksi hasil, membandingkan dua keadaan, mencari pola, memberi alasan, atau menguji hipotesis.
- **Feedback menjelaskan alasan.** Setelah siswa mencoba, tampilkan hasil dan alasan yang spesifik, beserta petunjuk perbaikan bila keliru. Latihan mandiri boleh menyediakan pembahasan setelah jawaban. Kunci untuk penilaian guru tetap dipisahkan sesuai kebutuhan.
- **Kurangi beban yang tidak perlu.** Sinkronkan label dengan objek yang dijelaskan. Perlihatkan informasi bertahap ketika kompleks. Jangan menampilkan gerakan, suara, teks panjang, dan kontrol sekaligus tanpa manfaat instruksional.
- **Berikan kendali kepada siswa.** Animasi pembelajaran dapat dijeda atau diulang. Fokus dan kontrol jelas. Jangan gunakan warna saja untuk benar/salah atau refleksi.
- **Pertimbangkan keterbatasan perangkat.** Optimalkan grafis dan aset sesuai konteks; sediakan alternatif 2D atau penjelasan statis bermakna bagi perangkat yang tidak dapat merender 3D. Pengalaman belajar inti tetap bisa diselesaikan.
- **Hormati konteks anak.** Hindari pengumpulan identitas atau penyimpanan jawaban siswa ke layanan luar kecuali pengguna memang memintanya dan sistem mendukungnya. Jangan menampilkan jawaban evaluasi tertutup di antarmuka siswa.

## Hasil akhir

Serahkan artefak yang diminta, lengkap dengan cara membuka/menjalankan bila diperlukan. Jelaskan singkat hubungan interaksi utama dengan tujuan pembelajaran serta hasil pemeriksaan yang benar-benar dijalankan. Jika pengguna hanya meminta desain, serahkan alur layar dan spesifikasi interaksi yang cukup untuk diimplementasikan. Simpan pada lokasi proyek yang diizinkan dan hindari berkas tambahan di luar kebutuhan tugas.
