# BEDROCK COMPATIBILITY STANDARD — BLOCK 01 Pokémon Asset System (V005 Baseline)

**Status:** Stage C Production Blueprint (Derived from Owner-Approved Stage B `V005`)  
**Effective Date:** `2026-12-16`

---

## 1. Target Minecraft Bedrock Platform (`DEC-001`)
- **Target Engine Version:** `min_engine_version: [1, 26, 60]` (per `D:\ATLAS\mcporting\bedrock_addon\behavior_pack\manifest.json` & `resource_pack\manifest.json`).
- **Script APIs:** Stable `@minecraft/server 2.11.0` & `@minecraft/server-ui 2.3.0` ONLY — **zero Beta APIs**, no Experiments toggle required.
- **Manifest PBR Capability:** Add `"capabilities": ["pbr"]` to `bedrock_addon/resource_pack/manifest.json` when integrating MER textures.

## 2. Confirmed Format Versions
| File Type | Required `format_version` | Status |
| :--- | :---: | :--- |
| `manifest.json` (BP & RP) | `2` | Verified (`mw_check.py` PASS) |
| Behavior Pack Entity (`entities/*.json`) | `"1.26.0"` | Verified in `roria_creature.json` |
| Client Entity (`entity/*.entity.json`) | `"1.10.0"` | Verified in both packs |
| Geometry (`models/entity/*.geo.json`) | `"1.12.0"` | Verified (`poly_mesh`, `normalized_uvs: true`) |
| Animation (`animations/*.animation.json`) | `"1.8.0"` | Verified (`253` clips) |
| Render Controller (`render_controllers/*.json`) | `"1.8.0"` | Verified |
| Texture Set (`*.texture_set.json`) | `"1.16.100"` | Verified on 6 B1 MER species; required on all MER species |

## 3. Mandatory Integration Compatibility Rules
1. **Identifier Sanitization:** Convert all hyphenated slugs (`charizard-mega-x`, `meowth-alola`, etc.) to underscores (`charizard_mega_x`, `meowth_alola`) and unify namespace to `roria_rpg`.
2. **Shiny Variant Switching:** Replace prototype `query.variant` with synced entity property **`query.property('roria_rpg:is_shiny') ? Texture.shiny : Texture.default`** (matches `roria_creature.json` `client_sync: true`).
3. **Complete `.texture_set.json` Coverage:** Every `_mer.png` MUST have both `<id>.texture_set.json` and `<id>_shiny.texture_set.json` (fixes the 7 orphaned B2 `_mer.png` files).
4. **Animation Controller Wiring:** Wire all `12–14` clips via `animation_controllers/` rather than playing only `idle` in `scripts.animate`.

## 4. Items Requiring Live Minecraft Bedrock Runtime Verification (Mandatory Before Mass Production)
Offline JSON/BVH validation does **NOT** prove live Minecraft Bedrock runtime rendering. The following MUST be verified in live Minecraft Bedrock `1.26.60` on a test world before Mass Production:
1. **`poly_mesh` 3-Vertex Triangle Arity vs 4-Vertex Quad Padding:** All 20 `V005` `.geo.json` files currently export 3-corner triangles (`arity={3: N}`). Confirm live whether Minecraft Bedrock `1.26.60` renders 3-vertex `poly_mesh.polys` cleanly or requires 4-corner quad padding (`[a, b, c, c]`).
2. **Smooth Shading & Normal Interpolation:** Confirm `poly_mesh` normals render without inverted winding or black-face artifacts under RenderDragon.
3. **PBR MER Emissive/Metallic Rendering:** Confirm `texture_set.json` flames, neon rings, gems, and coins render accurately in both standard RenderDragon and Deferred/Vibrant Visuals.
4. **Blockbench Inspection Note:** Stock Blockbench's Bedrock Entity codec only imports `cubes` and `locators` (leaving `poly_mesh` blank). Inspect `poly_mesh` `.geo.json` using the **Meshy** plugin in Blockbench, Blender, or Minecraft Bedrock directly.
