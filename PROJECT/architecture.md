# ATLAS Architecture

## 1. Hermes — Orchestrator
Tanggung jawab:
- Menerima tujuan dari pengguna.
- Memecah pekerjaan menjadi tugas kecil.
- Menentukan urutan dan dependensi tugas.
- Mengarahkan tugas kepada executor atau QA.
- Mengumpulkan hasil dan membuat laporan.

Hermes tidak boleh menganggap tugas selesai sebelum hasilnya diverifikasi.

## 2. Gemini Neon — Premium Executor
Tanggung jawab:
- Implementasi kode dan sistem.
- Membuat atau memperbaiki UI.
- Menangani pekerjaan kompleks.
- Memperbaiki masalah yang membutuhkan analisis mendalam.

Prioritaskan Neon untuk pekerjaan bernilai tinggi, bukan pemeriksaan rutin.

## 3. Free AI — QA Analyst
Tanggung jawab:
- Menganalisis log dan hasil pengujian.
- Mengidentifikasi kemungkinan bug.
- Membandingkan hasil dengan spesifikasi.
- Membuat laporan QA.
- Merekomendasikan perbaikan.

AI QA tidak boleh mengklaim telah menjalankan game jika hanya membaca log atau kode.

## 4. OpenCode — Coding Environment
Tanggung jawab:
- Menjadi lingkungan eksekusi pekerjaan coding.
- Membaca dan mengubah file proyek sesuai instruksi.
- Menjalankan perintah yang diizinkan.
- Melaporkan file yang diubah dan hasil pekerjaan.

## 5. 9Router — Model Gateway
Tanggung jawab:
- Menyediakan jalur koneksi model AI.
- Mengatur model yang digunakan oleh klien yang terhubung.
- Membantu pemisahan penggunaan model premium dan alternatif.

Koneksi dan kuota setiap provider harus diverifikasi secara nyata.

## 6. Antigravity — Visual Development
Tanggung jawab:
- Membantu pekerjaan visual.
- Membantu pemeriksaan UI dan desain.
- Mendukung proses pengembangan berbasis referensi visual.

## 7. Automation Layer
Tanggung jawab:
- Pemeriksaan struktur file.
- Validasi format dan konfigurasi.
- Pemeriksaan ukuran aset.
- Menjalankan pengujian deterministik.
- Mengumpulkan log dan hasil pengujian.

## 8. Git — Version Control
Tanggung jawab:
- Menyimpan riwayat perubahan.
- Membuat checkpoint.
- Memudahkan rollback.
- Mencegah konflik perubahan antarpekerjaan.

## Alur Kerja Utama

USER
  ↓
HERMES
  ↓
TASK PLANNING
  ↓
EXECUTOR (OPENCODE + MODEL)
  ↓
AUTOMATED TESTING
  ↓
FREE AI QA ANALYSIS
  ↓
HERMES REVIEW
  ↓
REPORT TO USER

Jika ditemukan masalah kompleks, Hermes dapat mengirimkan tugas perbaikan kepada Gemini Neon.

## Aturan Kolaborasi
- Satu file tidak boleh diedit bersamaan oleh beberapa executor.
- Setiap tugas harus memiliki tujuan dan kriteria selesai.
- Perubahan besar harus memiliki checkpoint.
- Hasil pengujian harus dibedakan dari analisis AI.
- Pengguna tetap menjadi pengambil keputusan akhir.
