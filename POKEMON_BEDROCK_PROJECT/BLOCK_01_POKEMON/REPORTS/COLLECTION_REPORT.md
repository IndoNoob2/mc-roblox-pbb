# Reference Collection Report — Phase A3

**Generated At**: `2026-12-14T20:19:13+08:00`  
**Collection Scope**: `prototype` (fast & minimal storage: prototype families + evolution chains + regional/Mega/shiny forms)  
**Index File**: `BLOCK_01_POKEMON/REFERENCES/REFERENCE_INDEX.json`  
**Cache Directory**: `CACHE/references/`

## 1. Collection Summary
- **Target Pokémon Varieties**: `23`
- **Reference Images Downloaded & Verified (Pillow)**: `186`
- **Failed / Unavailable Downloads**: `0`
- **Total Storage Used**: `11.79 MB` (`12,358,330` bytes)
- **3D Models Included Here**: `0` *(strictly 2D visual references; never treated as 3D models)*

## 2. Breakdown by Reference Category
| Reference Type | Files Verified |
| :--- | ---: |
| `back_view_sprite` | 23 |
| `front_view_sprite` | 23 |
| `gender_female_front_sprite` | 1 |
| `gender_female_home_render` | 1 |
| `home_3d_render_front` | 23 |
| `official_artwork` | 23 |
| `shiny_back_view_sprite` | 23 |
| `shiny_front_view_sprite` | 23 |
| `shiny_home_3d_render_front` | 23 |
| `shiny_official_artwork` | 23 |

## 3. Per-Pokémon Coverage (Prototype Families)
| Dex # | Variety Name | Category | Official Art | Shiny Art | Home 3D Render | Front/Back Sprites |
| ---: | :--- | :--- | :---: | :---: | :---: | :---: |
| #0004 | `charmander` | `standard` | Yes | Yes | Yes | `F/B` |
| #0005 | `charmeleon` | `standard` | Yes | Yes | Yes | `F/B` |
| #0006 | `charizard` | `standard` | Yes | Yes | Yes | `F/B` |
| #0052 | `meowth` | `standard` | Yes | Yes | Yes | `F/B` |
| #0053 | `persian` | `standard` | Yes | Yes | Yes | `F/B` |
| #0133 | `eevee` | `standard` | Yes | Yes | Yes | `F/B` |
| #0134 | `vaporeon` | `standard` | Yes | Yes | Yes | `F/B` |
| #0135 | `jolteon` | `standard` | Yes | Yes | Yes | `F/B` |
| #0136 | `flareon` | `standard` | Yes | Yes | Yes | `F/B` |
| #0196 | `espeon` | `standard` | Yes | Yes | Yes | `F/B` |
| #0197 | `umbreon` | `standard` | Yes | Yes | Yes | `F/B` |
| #0470 | `leafeon` | `standard` | Yes | Yes | Yes | `F/B` |
| #0471 | `glaceon` | `standard` | Yes | Yes | Yes | `F/B` |
| #0700 | `sylveon` | `standard` | Yes | Yes | Yes | `F/B` |
| #0863 | `perrserker` | `standard` | Yes | Yes | Yes | `F/B` |
| #0006 | `charizard-mega-x` | `mega_evolution` | Yes | Yes | Yes | `F/B` |
| #0006 | `charizard-mega-y` | `mega_evolution` | Yes | Yes | Yes | `F/B` |
| #0052 | `meowth-alola` | `regional_form` | Yes | Yes | Yes | `F/B` |
| #0053 | `persian-alola` | `regional_form` | Yes | Yes | Yes | `F/B` |
| #0052 | `meowth-galar` | `regional_form` | Yes | Yes | Yes | `F/B` |
| #0006 | `charizard-gmax` | `gigantamax` | Yes | Yes | Yes | `F/B` |
| #0052 | `meowth-gmax` | `gigantamax` | Yes | Yes | Yes | `F/B` |
| #0133 | `eevee-gmax` | `gigantamax` | Yes | Yes | Yes | `F/B` |

## 4. Reference Gaps & Honest Limitations
- **Side-View Orthographic Sheets**: Not provided by PokéAPI. Modeling in Stage B will use official artwork + Home 3D front renders + back sprites + anatomical proportions to build smooth multi-angle geometry in Blender.
- **Mega Evolution Back Sprites**: Some Mega / Gen 8+ forms lack 2D back sprites in PokéAPI; recorded honestly in `REFERENCE_INDEX.json` (`missing_api_slots`).
- **Usage Policy**: All downloaded artwork and sprites are strictly for modeling/color reference inside `BLOCK_01_POKEMON/REFERENCES/` and will not be shipped raw as Bedrock textures.
