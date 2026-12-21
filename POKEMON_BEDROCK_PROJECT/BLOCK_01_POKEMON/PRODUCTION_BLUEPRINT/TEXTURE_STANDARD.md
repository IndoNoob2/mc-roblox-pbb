# TEXTURE STANDARD — BLOCK 01 Pokémon Asset System (V005 Baseline)

**Status:** Stage C Production Blueprint (Derived from Owner-Approved Stage B `V005`)  
**Effective Date:** `2026-12-16`  
**Engine Reference:** `SHARED_TOOLS/BLENDER/pokemon_v2_engine.py` (`paint_mesh_uv_from_3d`, `paint_anime_eye_sdf`, `_apply_stylized_depth_pass`)

---

## 1. Resolution & Format Policy (Owner Decision)
- **Format:** 8-bit PNG (RGB/RGBA), lossless compressed.
- **Default Production Resolution:** **`512x512`** (19/20 approved `V005` species) — keeps `.mcpack` lightweight for mobile/low-end Bedrock devices while maintaining crisp faces via compact `face_box` UV allocation.
- **Selective `1024x1024` Exception:** Permitted ONLY when a species' signature markings are narrow high-contrast rings/patterns that alias at `512px` (currently `umbreon`: `1024x1024` base, shiny, and MER).
- **Average Measured Texture Size (`V005`):** `~104.5 KB` per PNG (`6.48 MB` total across `65` texture files for `20` species + `20` Shinies + `13` MER maps + `12` `.texture_set.json`).

## 2. Procedural 3D-to-UV Painting Rules
All textures are painted in 3D world space and baked directly to UV via `paint_mesh_uv_from_3d(...)`:
1. **Smooth Anti-Aliased SDF Masks:** Never threshold color regions (caps, paw cuffs, tail tips, rings, stripes) with raw hard boolean inequalities (`Z > z0 & abs_x > x0`) or sharp normal cutoffs (`|NX| > 0.35`). Always use `_sdf_alpha(dist, aa=0.06)` and smooth normal-fade ramps (`np.clip((|NX| - t0) / w, 0, 1)`).
2. **NaN Guard on Fractional Powers:** Always clamp `np.maximum(np.sin(...), 0.0) ** p` to prevent `-1e-16 ** p -> NaN` corruption in `uint8` casts.
3. **Island Dilation:** Run `dilate_uv_islands(rgba, mask, iterations=5)` to eliminate mipmap seam bleeding at UV borders.

## 3. Stylized 3D Depth Pass (`_apply_stylized_depth_pass`)
Replace flat `NZ` gradients with real geometric depth:
- Compute per-vertex **3D BVH hemispherical raycast AO** (`_compute_vertex_ao_and_curvature`, `n_rays=16`, `ao_dist=0.28`) + Laplacian concavity/convexity curvature with 1-pass neighbor smoothing (prevents triangle faceting).
- Apply cool-tinted shadow hue-shifting in recesses (under chin, ruff folds, armpits, inner ears, limb junctions), subtle warm convex ridge lift, and seamless 3D-space micro-grain.
- **Strict Protection Masks:** Protect glossy eyes (`roughness <= 75`) and emissive zones (`emissive > 16`) from darkening/desaturation.

## 4. Official Species-Faithful Eye Archetypes (`paint_anime_eye_sdf`)
Never use generic realistic/human white-sclera eyes on species that lack sclera. Use the verified `V005` style set:
1. `solid_black_crescent` (`eevee`, `vaporeon`, `jolteon`, `flareon`, `leafeon`, `glaceon`): Solid dark upper mass (`iris_dark`) + colored lower crescent (`iris_color`) + crisp proportional white catchlight; pair with `tilt_rad` + `eyelid_cut` + `brow_slope` for alert/sleek species.
2. `mystic_pupilless` (`espeon`, `sylveon`): Flat species-colored almond with thin dark rim and single white catchlight, no bullseye pupil.
3. `charmander_classic` (`charmander`): Tall vertical dark/teal oval with tall inner-upper white highlight.
4. `fierce_dragon` (`charmeleon`, `charizard`, `charizard-mega-x`, `charizard-mega-y`): Sharp `\ /` angular brow (`tilt_rad 22°–25°` + diagonal `brow_slope`) with outer white sclera and bold iris.
5. `cat_slit` (`umbreon`, `meowth`, `meowth-alola`, `meowth-galar`, `persian`, `persian-alola`, `perrserker`): Clean almond iris + crisp vertical slit pupil (with smug half-lids where canonical).
- **Mouth Curvature:** Feline smirks (`ω`) dip off-center and lift at outer corners — never use `+A * cos(mx * pi)` which locks a sad frown (`^`).

## 5. Shiny Variant Policy
- Every species MUST ship a matching `<id>_shiny.png` at identical resolution, UV layout, and depth pass using official Shiny palette swaps (`100%` geometry & rig reuse).
- Emissive/MER maps reuse `<id>_mer.png` unless Shiny changes emissive color/coverage (e.g., `charizard-mega-x` blue vs red flames).

## 6. Micro-Expression Budget (Owner Decision)
- Standard production micro-expressions MUST be implemented as a **face-only UV overlay / decal** (NOT full-body 10-PNG texture swaps per species) to prevent storage and `Array.skins` VRAM bloat at 1,351-variety scale.
- Current `V002` prototypes (`charmander`, `eevee`) live under `PROTOTYPES/MICRO_EXPRESSIONS/V002/BEDROCK/` as reference baselines.
