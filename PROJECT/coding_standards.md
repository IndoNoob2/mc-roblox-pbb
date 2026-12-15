# ATLAS Coding Standards

## General Rules
1. Gunakan kode modular dan mudah dipelihara.
2. Hindari duplikasi kode.
3. Jangan mengubah sistem yang tidak berkaitan dengan tugas.
4. Periksa struktur proyek sebelum mengimplementasikan fitur.
5. Jangan menghapus kode lama tanpa alasan yang jelas.

## Minecraft Bedrock
1. Gunakan Minecraft Bedrock Script API.
2. Utamakan JavaScript yang kompatibel dengan versi API proyek.
3. Gunakan API resmi Bedrock yang sesuai.
4. Hindari penggunaan Node.js API di dalam Script API Minecraft.
5. Jangan menggunakan setTimeout atau setInterval untuk menggantikan mekanisme scheduling game.
6. Gunakan waitTicks atau mekanisme scheduling yang sesuai jika diperlukan.
7. Hindari while-loop yang berpotensi berjalan tanpa batas.

## Architecture
1. Pisahkan sistem berdasarkan tanggung jawab.
2. Gunakan nama variabel dan fungsi yang jelas.
3. Hindari ketergantungan antarmodul yang tidak diperlukan.
4. Dokumentasikan API dan dependensi penting.

## Testing
1. Periksa sintaks sebelum menyelesaikan tugas.
2. Jalankan pengujian yang tersedia.
3. Jangan mengklaim pengujian berhasil jika belum dijalankan.
4. Laporkan error dan keterbatasan pengujian.

## AI Rules
1. Baca file terkait sebelum mengedit.
2. Jangan membuat asumsi tentang struktur proyek.
3. Laporkan seluruh file yang berubah.
4. Berikan ringkasan implementasi.
