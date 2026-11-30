# Pemeriksaan Mutu Web Pembelajaran Interaktif

Gunakan ini sebelum menyerahkan prototipe atau aplikasi. Terapkan pemeriksaan yang sesuai lingkup dan alat proyek; nyatakan yang belum dapat diuji.

## A. Kebenaran pembelajaran

- Tujuan belajar dapat ditunjuk ke aktivitas dan bukti pemahaman yang jelas.
- Istilah, visual, soal, kunci, feedback, serta keluaran simulasi konsisten dengan sumber materi yang digunakan.
- Kesalahan siswa ditangani dengan feedback yang menjelaskan konsep, lalu kesempatan memperbaiki.
- Soal pengulangan hanya merujuk materi sebelumnya yang memang ditemukan. Refleksi menyertakan alasan/bukti.
- Animasi, 3D, dan dekorasi membantu tujuan, dengan instruksi yang tidak bergantung sepenuhnya pada efek tersebut.

## B. Kelengkapan interaksi

- Pengguna dapat mulai, mencoba, menerima hasil, mengulang, dan menyelesaikan satu alur tanpa bantuan pengembang.
- Tombol, tab, drag, slider, kontrol kamera, dan pemilih objek berfungsi sesuai label.
- Perhitungan skor/progres, state soal, reset, retry, dan feedback tetap konsisten setelah beberapa kali interaksi.
- State kosong, loading, selesai, kesalahan pemuatan aset, dan input tak valid ditangani bila dapat terjadi.
- Jika diminta bekerja offline, seluruh aset dan modul yang dibutuhkan tersedia lokal, bukan dependensi jaringan tersembunyi.

## C. Kualitas tampilan dan akses

- Hierarki visual terbaca pada mobile dan desktop, termasuk orientasi layar yang realistis.
- Teks, label, dan kontras memadai. Fokus keyboard terlihat dan urutan tab logis.
- Aktivitas penting dapat dilakukan dengan touch dan keyboard; status tidak hanya bergantung pada warna.
- Tampilan dan makna tetap tersedia saat reduced motion aktif.
- Untuk 3D, coba kamera, pemilihan komponen, reset, performa perangkat target, dan alternatif ketika WebGL gagal.

## D. Validasi teknis dan pelaporan

1. Jalankan perintah pemeriksaan proyek yang ada, seperti build, typecheck, lint, atau test, sesuai relevansi.
2. Buka entry point yang benar dan lakukan satu sesi lengkap dari awal hingga penutup, termasuk satu jawaban salah dan satu retry.
3. Periksa console atau error log yang tersedia serta potensi pemuatan aset gagal.
4. Amati ukuran layar sempit dan lebar, navigasi keyboard, dan reduced motion bila memungkinkan.
5. Laporkan hasil yang benar-benar diperiksa, keterbatasan lingkungan pengujian, dan cara menjalankan artefak untuk guru.

Jika konteks tugas hanya meminta mockup/desain, evaluasi konsistensi alur, label kontrol, dan kesesuaian dengan tujuan. Tidak perlu mengklaim fungsi kode atau uji runtime yang belum dibuat.
