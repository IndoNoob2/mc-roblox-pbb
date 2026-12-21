# EXPORT STANDARD — BLOCK 01 Pokémon Asset System (V005 Baseline)

**Status:** Stage C Production Blueprint (Derived from Owner-Approved Stage B `V005`)  
**Effective Date:** `2026-12-16`  
**Tools:** Blender `5.3.0` headless CLI + `SHARED_TOOLS/PYTHON/package_bedrock_rp.py` + `SHARED_TOOLS/PYTHON/composite_previews.py`

---

## 1. Headless Blender Build & Export Command
Never launch Blender GUI without explicit owner permission. All builds execute headlessly:
```bash
"D:/Code/Blender/blender.exe" --background --python "D:/POKEMON_BEDROCK_PROJECT/SHARED_TOOLS/BLENDER/<builder>.py" -- --v005 [--only <species>]
```
Every species builder MUST accept the active version flag (`--v005`, etc.) and emit:
1. Editable Blender master: `MASTER_ASSETS/MODELS/<id>_V###.blend`
2. Bedrock geometry: `GAME_READY_ASSETS/MODELS/<id>.geo.json`
3. Bedrock animations: `GAME_READY_ASSETS/ANIMATIONS/<id>.animation.json`
4. Textures: `GAME_READY_ASSETS/TEXTURES/<id>.png`, `<id>_shiny.png`, and (if applicable) `<id>_mer.png` + `<id>.texture_set.json` + `<id>_shiny.texture_set.json`
5. Client entity & render controller: `GAME_READY_ASSETS/ENTITIES/<id>.entity.json`, `GAME_READY_ASSETS/RENDER_CONTROLLERS/<id>.render_controllers.json`
6. Preview renders & manifest: `PROTOTYPES/.../V###/PREVIEWS/_raw_<id>_*.png` + `*_manifest.json`

## 2. Geometry Export Rules (`.geo.json`)
- **Format Version:** `"1.12.0"`
- **Mesh Representation:** `poly_mesh` per bone with `"normalized_uvs": true`, `positions`, `normals`, `uvs`, and `polys` (`0` cubes).
- **Rigid Weight Enforcement:** Exported directly from articulated closed solids (`articulated_rigid=True`) with `open_edges == 0` and `bad_indices == 0`.
- **Coordinate System Conversion:** Convert Blender Z-up (`-Y` front) cleanly to Bedrock Y-up (`16` Bedrock units = `1.0` meter) with `root` pivot at `[0, 0, 0]`.
- **Bounding Box:** Compute tight `visible_bounds_width`, `visible_bounds_height`, and `visible_bounds_offset` from mesh bounds so Bedrock frustum culling never clips creatures.

## 3. Preview Compositing & `.mcpack` Packaging
Use `py -3.12` for Pillow scripts (default `python3` may lack `PIL`):
```bash
py -3.12 "D:/POKEMON_BEDROCK_PROJECT/SHARED_TOOLS/PYTHON/composite_previews.py" "<manifest_1.json>" "<manifest_2.json>"
py -3.12 "D:/POKEMON_BEDROCK_PROJECT/SHARED_TOOLS/PYTHON/package_bedrock_rp.py"
```
- Always pass explicit `*_manifest.json` paths to `composite_previews.py` (no-arg calls silently skip).
- `package_bedrock_rp.py` mirrors `GAME_READY_ASSETS/` -> `RUNTIME_PACKAGE/resource_pack/`, writes `manifest.json` with `"capabilities": ["pbr"]`, and zips `CONVERTED_ASSETS/pokemon_block01_prototypes_rp.mcpack` (`8.40 MB`, `147` files for 20 species = `~430 KB` compressed / species).

## 4. Measured Extrapolation for Mass Production
- `20` approved `V005` species = `12.89 MB` uncompressed RP / `8.40 MB` compressed `.mcpack` (`~430 KB` compressed per variety).
- Linear estimate for `1,351` varieties (excluding micro-expression decals & audio): **`~581 MB`** compressed `.mcpack` (`~872 MB` uncompressed RP) — fits comfortably on mobile/desktop Bedrock when partitioned cleanly into regional/generation packs if needed.
