# Memilih Visualisasi 3D, Simulasi, dan Animasi

Baca referensi ini untuk permintaan yang melibatkan animasi, objek 3D, atau eksperimen interaktif.

## Pilih dimensi berdasarkan konsep

| Kebutuhan belajar | Bentuk yang biasanya sesuai | Pertimbangan |
| --- | --- | --- |
| Kategori, urutan, relasi konsep, data | Diagram atau manipulatif 2D | Lebih mudah dibaca, ditandai, dan diuji |
| Perubahan kondisi dari waktu ke waktu | Animasi atau simulasi 2D | Gerakkan hanya variabel/objek yang bermakna |
| Bentuk ruang, orientasi, lapisan, rotasi, perspektif | Objek 3D interaktif | Tambahkan kontrol kamera dan label lokasi |
| Fenomena dengan beberapa variabel | Simulasi interaktif 2D atau 3D | Eksperimen harus menunjukkan hubungan yang dapat dijelaskan |

3D yang relevan dapat memakai model glTF/GLB, geometri prosedural, Three.js, atau React Three Fiber sesuai stack dan aset. Pilih teknologi berdasarkan kompatibilitas proyek, kebutuhan interaksi, kinerja perangkat siswa, dan kemudahan pemeliharaan. Hindari model berat ketika diagram sederhana sudah menjelaskan konsep.

## Interaksi objek yang mengajar

- Tawarkan gerakan kamera yang dapat dimengerti seperti putar, zoom, dan kembali ke tampilan awal. Batasi sudut/zoom bila pengguna bisa tersesat atau kehilangan objek.
- Sorot bagian penting saat dipilih dan munculkan label serta informasi fungsi/relasinya dekat objek atau dalam panel yang jelas.
- Untuk simulasi, tentukan parameter yang dapat diubah, keluaran yang dihitung, dan hubungan yang dibenarkan oleh materi. Pisahkan nilai input, hasil observasi, dan penjelasan.
- Sediakan pilihan bagian objek melalui daftar tombol yang juga dapat dipakai dengan keyboard. Jangan menggantungkan pembelajaran hanya pada picking di kanvas WebGL.
- Bila asset 3D belum ada, pertimbangkan geometri sederhana yang akurat untuk tujuan konsep. Jika memakai model eksternal, periksa lisensi dan berkas aset yang dibutuhkan.
- Gunakan frame time dan resolusi render adaptif bila diperlukan; hentikan render terus-menerus saat adegan statis bila arsitektur memungkinkan. Bersihkan event listener, tekstur, geometry, dan resource GPU saat komponen dilepas.

## Motion yang punya fungsi

Gunakan animasi untuk menunjukkan transformasi, tahapan proses, aliran, hubungan sebab-akibat, perpindahan perhatian, atau feedback. Tunjukkan perubahan dari keadaan A ke B agar siswa bisa mengikutinya. Berikan durasi cukup untuk diamati dan kontrol pause/replay/step untuk proses penting. Hindari parallax, gerakan latar, atau efek kamera yang mempersulit mengikuti penjelasan.

Untuk siswa dengan preferensi reduced motion, ganti perpindahan berlebih dengan perubahan status singkat atau representasi statis. Kegiatan inti harus tetap bisa diikuti.

## Fallback dan kualitas teknis

- Tangani kegagalan WebGL, konteks hilang, dan keterbatasan memori secara wajar. Tampilkan diagram 2D atau alternatif berbasis teks/gambar yang tetap memungkinkan tugas belajar selesai.
- Pastikan adegan memiliki loading state, kesalahan pemuatan, dan tombol coba lagi jika diperlukan. Ukuran aset, draw call, bayangan, pixel ratio, dan kompresi model diatur sesuai target perangkat.
- Periksa objek tetap dapat diputar dan dipilih dengan mouse/touch, tanpa merebut scroll halaman secara tidak perlu. Perhatikan orientasi layar dan ukuran canvas pada telepon.
- Jangan menggunakan simulasi sebagai sumber angka ilmiah presisi kecuali modelnya memang tervalidasi. Sebutkan bila simulasi menyederhanakan kondisi nyata sehingga siswa tidak salah menarik kesimpulan.
