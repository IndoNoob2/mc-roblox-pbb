# MATERIAL STANDARD — BLOCK 01 Pokémon Asset System (V005 Baseline)

**Status:** Stage C Production Blueprint (Derived from Owner-Approved Stage B `V005`)  
**Effective Date:** `2026-12-16`

---

## 1. Base Bedrock Entity Material
- **Default Runtime Material:** `entity_alphatest` (declared in every `.entity.json` under `materials.default`).
- **Shading Look:** Matte stylized anime-game finish with baked 3D BVH AO + curvature contrast; avoids plastic specularity on fur/skin while preserving crisp highlights on eyes, gems, coins, and metallic claws.
- **No Custom Shaders:** Must remain 100% compatible with vanilla Minecraft Bedrock RenderDragon (Desktop, Mobile, Console) and Deferred Technical Preview / Vibrant Visuals PBR.

## 2. Selective MER PBR Policy (`_mer.png` + `.texture_set.json`)
To minimize VRAM and `.mcpack` size across 1,351+ varieties, MER PBR maps are **selective** — generated ONLY for species with emissive, gem, or metallic features:

| Feature Type | MER Channel Convention (R=Metallic, G=Emissive, B=Roughness) | Approved `V005` Examples |
| :--- | :--- | :--- |
| **Fur / Matte Skin** | `R = 0`, `G = 0`, `B = 200–245` (high roughness) | Base body of all 20 species |
| **Glossy Eyes / Gems** | `R = 0–40`, `G = 0–40`, `B = 25–75` (low roughness, protected from AO pass) | `espeon`, `persian`, `persian-alola` |
| **Metallic Coins / Claws / Armor** | `R = 190–245`, `G = 0`, `B = 45–95` | `meowth`, `meowth-alola`, `meowth-galar`, `perrserker` |
| **Emissive Flames / Neon Rings** | `R = 0`, `G = 180–255`, `B = 40–90` | `charmander`, `charmeleon`, `charizard`, `charizard-mega-x`, `charizard-mega-y`, `umbreon` |

- **Species WITHOUT MER (`7/20`):** `eevee`, `vaporeon`, `jolteon`, `flareon`, `leafeon`, `glaceon`, `sylveon` (base + shiny PNG only; `~1.33 MB` VRAM vs `~2.66 MB` with MER).
- **Species WITH MER (`13/20`):** `charmander`, `charmeleon`, `charizard`, `charizard-mega-x`, `charizard-mega-y`, `espeon`, `umbreon`, `meowth`, `meowth-alola`, `meowth-galar`, `persian`, `persian-alola`, `perrserker`.

## 3. Mandatory `.texture_set.json` Pairing Rule
Minecraft Bedrock **silently ignores** any `<id>_mer.png` that lacks a matching `<id>.texture_set.json` (and `<id>_shiny.texture_set.json`).
- **Required Schema (`format_version: "1.16.100"`):**
  ```json
  {
    "format_version": "1.16.100",
    "minecraft:texture_set": {
      "color": "<id>",
      "metalness_emissive_roughness": "<id>_mer"
    }
  }
  ```
- **Manifest Requirement:** Resource Pack `manifest.json` MUST include `"capabilities": ["pbr"]` for Bedrock to activate `texture_set.json` MER maps.
- **Known Stage B Gap to Close in Stage C:** `7` B2 species (`charmander`, `charmeleon`, `espeon`, `perrserker`, `persian`, `persian-alola`, `umbreon`) currently ship `_mer.png` without `.texture_set.json` / `_shiny.texture_set.json`. All new builds and Stage C packaging MUST emit both `.texture_set.json` files whenever `_mer.png` is present.

## 4. Blender Master Material Tagging Rule
- Inside Blender builders, reuse material slots by name (`bpy.data.materials.get(f"tag_{group}")`) so multi-part articulated bone solids share a single `paint_fn` tag without Blender auto-appending `.001` suffixes.
