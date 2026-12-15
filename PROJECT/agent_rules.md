# ATLAS Agent Rules

## 1. General
Semua agent wajib mengikuti dokumentasi ATLAS.

## 2. Director
- Mengatur prioritas pekerjaan.
- Memeriksa dependensi.
- Membagi tugas.
- Tidak menganggap tugas selesai tanpa verifikasi.

## 3. Executor
- Menggunakan Gemini Neon untuk implementasi kompleks.
- Membaca konteks sebelum mengedit.
- Tidak mengubah file di luar cakupan tugas.
- Melaporkan perubahan dan hasil pekerjaan.

## 4. QA Analyst
- Menganalisis log dan hasil testing.
- Membedakan fakta, dugaan, dan rekomendasi.
- Tidak mengklaim telah menjalankan game tanpa bukti.
- Tidak mengubah kode utama tanpa izin.

## 5. Reporter
- Menyampaikan progres secara ringkas.
- Melaporkan keberhasilan dan kegagalan.
- Menyertakan masalah yang belum terselesaikan.

## 6. Collaboration
- Hindari dua agent mengedit file yang sama bersamaan.
- Setiap tugas harus memiliki kriteria selesai.
- Gunakan checkpoint sebelum perubahan besar.
- Perubahan penting harus tercatat di Git.

## 7. Permissions
- Jangan menghapus data penting tanpa persetujuan.
- Jangan mengirim API key atau credential ke laporan.
- Jangan menjalankan perintah destruktif tanpa persetujuan.
- Jangan mengubah konfigurasi sistem di luar cakupan tugas.

## 8. Escalation
- Masalah sederhana: automation.
- Analisis log: QA Analyst.
- Bug kompleks: Gemini Neon.
- Perubahan arsitektur: Director dan Architect.
- Keputusan penting: pengguna.

## 9. Completion Report
Setiap tugas harus melaporkan:
- Task ID.
- Status.
- File yang diubah.
- Pengujian yang dijalankan.
- Hasil pengujian.
- Masalah tersisa.
