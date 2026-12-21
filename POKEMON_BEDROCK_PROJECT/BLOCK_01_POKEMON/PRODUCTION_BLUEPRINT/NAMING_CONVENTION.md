# NAMING CONVENTION — BLOCK 01 Pokémon Asset System (V005 Baseline)

**Status:** Stage C Production Blueprint (Derived from Owner-Approved Stage B `V005`)  
**Effective Date:** `2026-12-16`

---

## 1. Species & Variety Identifiers (`<id>`)
- Lowercase ASCII only.
- **Stage B Prototype IDs (PokéAPI slug format):** `charizard`, `charizard-mega-x`, `charizard-mega-y`, `meowth-alola`, `meowth-galar`, `persian-alola`.
- **Bedrock Runtime Integration Rule (Mandatory for `roria_rpg`):**
  - Replace hyphens (`-`) with underscores (`_`) in all Minecraft Bedrock runtime identifiers (`[a-z0-9_]+`) so Molang expressions never misparse `-` as subtraction:
    - `charizard-mega-x` -> `charizard_mega_x`
    - `charizard-mega-y` -> `charizard_mega_y`
    - `meowth-alola` -> `meowth_alola`
    - `meowth-galar` -> `meowth_galar`
    - `persian-alola` -> `persian_alola`
  - Keep a canonical mapping field (`pokeapi_slug` -> `bedrock_id`) in the species database / packager.

## 2. Namespace Convention
- **Standalone BLOCK 01 Test RP (`pokemon_block01_prototypes_rp.mcpack`):** `pokemon:<id>`
- **Target Roria RPG Bedrock Add-On (`D:\ATLAS\mcporting\bedrock_addon`):** `roria_rpg` (confirmed owner decision `DEC-002`).
  - Entity ID: `roria_rpg:<bedrock_id>` (or unified entity `roria_rpg:creature` + species property)
  - Geometry ID: `geometry.roria_rpg.<bedrock_id>`
  - Animation ID: `animation.roria_rpg.<bedrock_id>.<clip>`
  - Render Controller ID: `controller.render.roria_rpg.<bedrock_id>` (or shared `controller.render.roria_rpg.pokemon`)
  - Entity Properties: `roria_rpg:is_shiny`, `roria_rpg:species_id`, `roria_rpg:anim_state`

## 3. File Naming Patterns
| Asset Type | Pattern | Example |
| :--- | :--- | :--- |
| Blender Master | `<id>_V###.blend` | `charizard_V005.blend` |
| Bedrock Geometry | `<id>.geo.json` | `charizard.geo.json` |
| Bedrock Animation | `<id>.animation.json` | `charizard.animation.json` |
| Client Entity | `<id>.entity.json` | `charizard.entity.json` |
| Render Controller | `<id>.render_controllers.json` | `charizard.render_controllers.json` |
| Base Texture | `<id>.png` | `charizard.png` |
| Shiny Texture | `<id>_shiny.png` | `charizard_shiny.png` |
| MER PBR Texture | `<id>_mer.png` | `charizard_mer.png` |
| Texture Set (Normal) | `<id>.texture_set.json` | `charizard.texture_set.json` |
| Texture Set (Shiny) | `<id>_shiny.texture_set.json` | `charizard_shiny.texture_set.json` |
| Raw Preview Renders | `_raw_<id>_<view>.png` | `_raw_charizard_pose.png` |

## 4. Bone Naming Convention
- Exact lowercase `_`-delimited tokens (`root`, `pelvis`, `chest`, `neck`, `head`, `jaw`, `ear_l`, `ear_r`, `arm_l`, `arm_r`, `leg_l`, `leg_r`, `front_leg_l`, `front_leg_r`, `back_leg_l`, `back_leg_r`, `wing_l`, `wing_r`, `tail_1`, `tail_flame`, `tail_fin`, `ruff`, `ribbon_l`, `ribbon_r`, `claws_idle_l`, `claws_idle_r`, `blade_attack_l`, `blade_attack_r`).
- Left/right symmetry MUST always use `_l` / `_r` suffix.
