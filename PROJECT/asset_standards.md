# ATLAS Asset Standards

## Visual Direction
Target visual:
- Smooth and polished.
- Stylized 3D.
- Not excessively high-poly.
- Visual quality inspired by games such as Loomian Legacy.
- Avoid unnecessarily blocky or primitive-looking models.

## Model Optimization
1. Gunakan kompleksitas geometri sesuai kebutuhan visual.
2. Hindari polygon yang tidak memberikan kontribusi visual.
3. Perhatikan ukuran file setiap model.
4. Gunakan struktur model yang konsisten.
5. Hindari duplikasi mesh dan material yang tidak diperlukan.

## Texture Standards
1. Gunakan resolusi tekstur yang proporsional.
2. Hindari tekstur beresolusi tinggi tanpa alasan.
3. Gunakan format dan kompresi yang kompatibel.
4. Periksa ukuran tekstur sebelum integrasi.

## Animation Standards
1. Animasi harus memiliki gerakan yang natural.
2. Hindari keyframe berlebihan.
3. Gunakan struktur animasi yang konsisten.
4. Periksa kompatibilitas animasi dengan Minecraft Bedrock.

## Asset Pipeline
Every asset must pass:
1. Model validation.
2. Texture validation.
3. Animation validation when applicable.
4. File size inspection.
5. Minecraft Bedrock compatibility check.

## Asset Catalog
Setiap aset harus memiliki:
- Unique ID.
- Nama.
- Kategori.
- Versi.
- Format.
- Ukuran file.
- Status validasi.

## Storage Philosophy
Target proyek dapat memiliki 1000+ model.
Prioritaskan pipeline yang efisien, reusable, dan hemat penyimpanan.
Jangan mengorbankan kualitas visual secara berlebihan demi ukuran file.
