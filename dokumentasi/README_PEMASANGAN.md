# Paket pemasangan skill untuk proyek `spekat`

Tujuan paket ini adalah memasang skill `desain-pembelajaran-smp` dan menyediakan hasil uji penyusunan materi pertemuan pertama Informatika kelas VIII.

## Isi paket

```text
spekat/
|-- .agents/
|   `-- skills/
|       `-- desain-pembelajaran-smp/
|           |-- SKILL.md
|           `-- references/
|               |-- prinsip-riset-pengguna.md
|               `-- pola-keluaran.md
`-- materi/
    `-- kelas-viii/
        `-- UJI_SKILL_Informatika_VIII_Pertemuan_1_Analisis_Data.md
```

## Pemasangan manual di komputer pengguna

1. Ekstrak arsip `spekat-skill-bundle.zip` ke lokasi sementara.
2. Salin folder `.agents` dari arsip ke `C:\Users\McCrazy\Documents\Materi\spekat\` sehingga skill berada di `.agents\skills\desain-pembelajaran-smp\SKILL.md`.
3. Salin berkas `materi\kelas-viii\UJI_SKILL_Informatika_VIII_Pertemuan_1_Analisis_Data.md` ke folder `materi/kelas-viii` pada proyek.
4. Muat ulang sesi Codex pada folder proyek agar penemuan skill lokal diperbarui.

Skill berisi instruksi utama dan dua referensi yang dibaca sesuai kebutuhan. Materi uji disimpan sebagai berkas terpisah agar modul pertemuan pertama yang sebelumnya sudah ada tidak tertimpa.

## Prompt pengujian lanjutan

> Gunakan skill `desain-pembelajaran-smp` untuk merancang LKPD Informatika kelas VIII Bab I Analisis Data berdasarkan Buku Siswa pada proyek ini. Buat aktivitas simulasi VLOOKUP dan HLOOKUP tanpa komputer dengan pertanyaan retrieval, pembahasan guru, dan refleksi metakognitif. Gunakan instruksi `AGENTS.md` serta panduan riset proyek.
