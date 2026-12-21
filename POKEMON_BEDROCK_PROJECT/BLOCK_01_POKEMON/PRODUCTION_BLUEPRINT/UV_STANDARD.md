# UV STANDARD — BLOCK 01 Pokémon Asset System (V005 Baseline)

**Status:** Stage C Production Blueprint (Derived from Owner-Approved Stage B `V005`)  
**Effective Date:** `2026-12-16`  
**Engine Reference:** `SHARED_TOOLS/BLENDER/pokemon_v2_engine.py` (`unwrap_with_highres_face`, `head_spherical_coords`, `dilate_uv_islands`)

---

## 1. Dual-Zone High-Res Face UV Layout (`unwrap_with_highres_face`)
Every Pokémon uses a single unified UV atlas per variety combining two zones:
1. **Dedicated Seamless Front-Face Island (`face_box`):**
   - Projected spherically from `head_center` (`head_spherical_coords`) onto the upper-left compact tile: **`U ∈ [0.02, 0.38]`, `V ∈ [0.62, 0.98]`** (`~184×184 px` on a `512×512` atlas, `~368×368 px` on `1024×1024`).
   - Provides ~4× higher facial texel density with **zero UV seam cuts** across eyes, brows, nostrils, cheeks, or mouth, and zero extra VRAM.
   - Kept compact (`36% × 36%`) so body, ears, tail, and paw islands retain maximum texel budget.
2. **Body & Appendage Smart-UV Islands:**
   - All remaining polygons (torso, limbs, tail, wings, ears, ruff, accessories) packed cleanly into the remaining atlas space with margin padding and zero overlapping islands.

## 2. Bedrock Normalized UV Convention
- Every exported `.geo.json` `poly_mesh` MUST set **`"normalized_uvs": true`**.
- All UV coordinates MUST stay within `[0.0, 1.0]` (`uvs` array in `poly_mesh`).
- `description.texture_width` and `description.texture_height` MUST match the actual PNG dimensions:
  - `512, 512` for standard production varieties (`19/20` approved `V005` species).
  - `1024, 1024` for approved high-detail ring exceptions (`umbreon`).

## 3. Seam & Bleed Prevention
- Run `dilate_uv_islands(..., iterations=5)` after painting so 5 pixels of edge color bleed outward past every UV island border, eliminating dark/white seam lines under Bedrock mipmapping.
- **No Averaged Cap UVs:** Never generate synthetic cap apexes that average UVs across disconnected UV islands (eliminated completely by `V005` articulated closed-solid modeling).
- **Crisp Non-Face Shapes:** Shapes outside `face_box` that need razor-sharp silhouettes (e.g., inner-ear triangles) MUST be sculpted as separate geometry (`ears_in`, `voxel_size=None`) rather than relying on low-texel painted borders.

## 4. Eye Projection Distortion Guard
- On species with protruding snouts, spherical eye projection centered on the skull stretches/pinches when eyes land on the concave skull-to-snout crease.
- Add a smooth brow-bridge blob and place `az_center` / `dz_center` slightly higher/wider onto the smooth upper brow before baking.
