# PHASE A — Storage & Performance Optimization Audit Report

**Tanggal Audit**: `2026-12-14T20:43:00+08:00`  
**Project Root**: `D:\POKEMON_BEDROCK_PROJECT`  
**Data Sumber**: Pengukuran aktual via `SHARED_TOOLS/PYTHON/storage_audit.py` (`phase_a_storage_audit.json`)  
**Status**: **PHASE A SELESAI — MENUNGGU PERSETUJUAN PENGGUNA** *(Belum ada file yang dihapus/dipindahkan dan belum masuk Phase B)*

---

## 1. Audit Penggunaan Storage Aktual Saat Ini (`D:\POKEMON_BEDROCK_PROJECT`)

Total aktual pada disk: **`99.15 MB`** (`415` file) | Sisa ruang Drive D: **`185.36 GB`**.

| Category | File Count | Actual Size (MB) | Catatan Aktual |
| :--- | ---: | ---: | :--- |
| **Master models** | 0 | `0.00 MB` | Belum masuk Stage B / pembuatan model Blender |
| **Game-ready models** | 0 | `0.00 MB` | Belum ada ekspor `.geo.json` |
| **Textures** | 0 | `0.00 MB` | Belum ada texture produksi |
| **Animations** | 0 | `0.00 MB` | Belum ada file animasi |
| **Rigs** | 0 | `0.00 MB` | Belum ada file rig |
| **Database** | 5 | `6.57 MB` | `species.json`, `pokemon.json`, `forms.json`, `evolution.json`, `database_index.json` |
| **Cache** | 190 | `80.33 MB` | `68.55 MB` raw PokéAPI JSON + `11.79 MB` cache gambar referensi |
| **Temporary files** | 0 | `0.00 MB` | `TEMP/` kosong |
| **Backups** | 0 | `0.00 MB` | `BACKUPS/` kosong |
| **Runtime package** | 0 | `0.00 MB` | Belum dibangun |
| *References (2D visual)* | 191 | `12.10 MB` | 186 PNG PokéAPI + 4 style direction + `REFERENCE_INDEX.json` |
| *Reports, Config, Scripts & Logs* | 29 | `0.14 MB` | Dokumentasi Stage A, config JSON, skrip Python |
| **TOTAL AKTUAL** | **415** | **`99.15 MB`** | **100% terverifikasi di Drive D** |

---

## 2. Temuan Duplikasi & Sumber Pemborosan Storage (Evidence-Based)

1. **Duplikasi 100% pada Reference Cache (`11.79 MB` terbuang saat ini -> potensi `~700 MB` jika full 1.351 variasi)**:
   - Audit SHA-256 mendeteksi **`186` grup file duplikat identik** karena `reference_collector.py` menyimpan salinan penuh di `CACHE/references/` sekaligus menyalinnya lagi ke `BLOCK_01_POKEMON/REFERENCES/`.
   - **Solusi**: Simpan referensi 2D di satu lokasi kanonik (`REFERENCES/`) dengan manifest hash, tanpa duplikasi di `CACHE/references/`.
2. **Raw PokéAPI Cache Tidak Terkompresi (`68.55 MB`, yaitu `69.1%` dari total proyek saat ini)**:
   - `CACHE/pokeapi/graphql_forms.json` (`34.50 MB`) dan `graphql_pokemon.json` (`31.95 MB`) disimpan sebagai JSON pretty-printed (`indent=2`).
   - **Solusi**: Kompres menjadi `.json.gz` (hemat **~92–95%**, dari `68.55 MB` menjadi `~3.5–5.0 MB`) tanpa kehilangan kemampuan rebuild offline.
3. **Pemisahan Two-Layer Architecture Belum Aktif**:
   - Struktur saat ini memakai `MODELS/`, `TEXTURES/`, `CONVERTED_ASSETS/`. Menambahkan pemisahan eksplisit `MASTER_ASSETS/` vs `GAME_READY_ASSETS/` + `RUNTIME_PACKAGE` mencegah file `.blend` master atau referensi 2D ikut terbawa ke paket runtime Bedrock.

---

## 3. Profil Reuse Berdasarkan Database Aktual (Tanpa Double-Counting)

- **Species**: `1,025` | **Total Variasi**: `1,351` (`97` Mega, `60` Regional, `34` Gigantamax, `135` alternate lain) | **Evolution Chains**: `540`
- **Shiny Variants**: `1,347` -> **Total tampilan playable**: `2,698`
- **Aturan Reuse Wajib**:
  - **Shiny (`1,347`)**: `0` mesh baru, `0` rig baru, `0` animasi baru — hanya 1 texture `BASE_COLOR` (hemat **~50%** total storage & VRAM geometry).
  - **Regional & Alternate Forms**: Berbagi rig & animasi dasar saat anatomi kompatibel; berbagi base geometry jika hanya beda warna/aksesoris kecil (~15% dari alternate forms).
  - **Rig & Animation Archetypes**: `~12–18` template rig anatomis (biped, quadruped, winged-dragon, avian, serpentine, aquatic, insectoid, amorphous, dll.) + reusable animation library berbasis konvensi nama bone yang konsisten.

---

## 4. Evaluasi RAM / VRAM GPU vs Ukuran File Disk (Texture)

> **Penting**: PNG lossless memang kecil di disk, tetapi GPU Minecraft Bedrock mendekompresi texture menjadi bitmap **RGBA8 (4 byte/pixel)** + mipmap (`×1.33`).

| Resolusi Texture | Ukuran File PNG (Disk) | Memori GPU RGBA8 + Mipmap (1 map) | Jika Pakai Base + MER + Normal (3 map) | 100 Pokémon Aktif di VRAM |
| :--- | ---: | ---: | ---: | ---: |
| **`256 × 256`** | `~25 – 70 KB` | **`0.33 MB`** | `1.00 MB` | `33 – 100 MB` |
| **`512 × 512` (Default)** | `~100 – 280 KB` | **`1.33 MB`** | `4.00 MB` | **`133 – 267 MB`** *(1–2 map)* |
| **`1024 × 1024` (Kompleks)** | `~400 KB – 1.1 MB` | **`5.33 MB`** | `16.00 MB` | `533 MB – 1.60 GB` |
| **`2048 × 2048` (Hindari)** | `~1.5 – 4.0 MB` | **`21.33 MB`** | `64.00 MB` | `2.13 – 6.40 GB` *(Crash mobile)* |

**Kesimpulan VRAM**: Menjadikan **`512×512` sebagai default** (dan `1024×1024` hanya untuk ~15% Pokémon kompleks/Mega/besar, tanpa Normal/MER jika tidak memberi nilai visual nyata) menghemat **4× hingga 16× VRAM** dibanding pipeline 1K/2K PBR penuh.

---

## 5. Prediksi Storage — 3 Skenario (1.025 Spesies & 1.351+ Variasi)

Semua perhitungan di bawah **tidak menghitung ulang shared assets** (Shiny = texture only; rig/animasi dibagi per arketipe).

### A. Perbandingan 3 Skenario (Total Proyek di Drive D)

| Metrik | Skenario 1: High Quality | Skenario 2: Balanced *(Rekomendasi)* | Skenario 3: Storage Efficient |
| :--- | :---: | :---: | :---: |
| **Target Polygon** | `5,000 – 8,000` tris | **`2,000 – 6,000` tris** *(hingga 8k utk Mega/kompleks)* | `2,000 – 4,500` tris |
| **Texture Default** | `1024×1024` + full MER & Normal | **`512×512`** *(1024 hanya ~15% kompleks)* + selective MER | `512×512` / `256×256` kecil + Base & Emissive only |
| **Master Library (`1,351` variasi)** | `~13.8 GB` | **`~6.0 GB`** | `~3.5 GB` |
| **Game-Ready / Runtime (`1,351` + `1,347` shiny)** | `~6.1 GB` | **`~1.9 GB`** | `~1.0 GB` |
| **References (dedup) + Gzip Cache + Backups** | `~4.5 GB` | **`~2.3 GB`** | `~1.5 GB` |
| **Estimasi Total — `1,025` Spesies** | **`~18.5 GB`** | **`~8.1 GB`** | **`~4.8 GB`** |
| **Estimasi Total — `1,351+` Variasi (+ Shiny)** | **`~24.4 GB`** | **`~10.2 GB`** | **`~6.0 GB`** |
| **Sisa Ruang Drive D (`185.46 GB` free)** | `~161 GB` | **`~175 GB`** | `~179 GB` |
| **VRAM per Creature Aktif** | `~10.7 – 16.0 MB` | **`~1.33 – 2.67 MB`** | `~0.33 – 1.33 MB` |

### B. Rata-Rata per Unit (Skenario Balanced — Rekomendasi)

| Unit | Master + Refs/Backup | Game-Ready / Runtime | Total Proyek |
| :--- | ---: | ---: | ---: |
| **Per Spesies (`1,025`)** | `~6.5 MB` | `~1.4 MB` | **`~7.9 MB`** |
| **Per Variasi (`1,351`)** | `~6.1 MB` | `~1.4 MB` | **`~7.5 MB`** |
| **Per Tampilan Playable incl. Shiny (`2,698`)** | `~3.1 MB` | `~0.7 MB` | **`~3.8 MB`** |
| **Per Evolution Family (`540`)** | `~15.4 MB` | `~3.5 MB` | **`~18.9 MB`** |

### C. Potensi Penghematan (Naive Pipeline vs Balanced Optimized Pipeline)
- **Pipeline Naive** (tanpa reuse Shiny/rig/anim, `1024–2048px` full PBR, duplikasi cache/export): **`~65 – 120 GB`** disk & `~16–64 MB` VRAM/creature.
- **Pipeline Balanced Stylized Smooth 3D**: **`~10.2 GB`** disk & **`~1.33–2.67 MB`** VRAM/creature.
- **Penghematan Total**: **~84–91% penghematan storage disk** dan **~75–92% penghematan VRAM GPU** tanpa menurunkan kualitas siluet stylized smooth 3D.

---

## 6. Rekomendasi Teknis (Menuju Phase B)

1. **Aktifkan Two-Layer Architecture**: Tambahkan `MASTER_ASSETS/`, `GAME_READY_ASSETS/`, dan paket `RUNTIME_PACKAGE` terpisah agar file `.blend` tidak pernah masuk ke Resource Pack Bedrock.
2. **Hapus Duplikasi Cache Sekarang (Dengan Izin)**:
   - Ubah `reference_collector.py` agar menyimpan referensi hanya di `REFERENCES/` (hemat `11.79 MB` sekarang, `~700 MB` di masa depan).
   - Kompres `CACHE/pokeapi/graphql_*.json` menjadi `.json.gz` (hemat `~64 MB` sekarang).
3. **Validasi Bedrock di Phase B (3 Prototype Families — Charizard, Eevee, Meowth)**:
   - Uji `poly_mesh` smooth geometry (`2k–8k` tris), texture `512×512` (vs `1024×1024` pada Mega Charizard), shared shiny texture swap, dan shared rig/animasi langsung pada prototipe dan verifikasi di Minecraft Bedrock sebelum mengunci `OPTIMIZATION_BLUEPRINT` (Phase D).
4. **Runtime Loading Discipline**:
   - Di Minecraft Bedrock, pemisahan folder tidak otomatis menghemat RAM—optimasi runtime akan diuji melalui entity render controller reuse, shared geometry/animation identifiers, dan pengujian performa spawn massal di Bedrock.
