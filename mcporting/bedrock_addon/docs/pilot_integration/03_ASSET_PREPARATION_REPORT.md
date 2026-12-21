# 03 — Asset Preparation Report (Stage 2)

Date: 2026-12-16
Status: Verified (Offline Asset Prep & Integrity); Live Bedrock Rendering Unverified

## Scope & Rules Enforced
- Approved pilot species only: Charizard Mega X, Eevee, Umbreon, Perrserker.
- Source pipeline `D:\POKEMON_BEDROCK_PROJECT` preserved completely untouched (verified by SHA-256 post-copy).
- Micro-Expressions V002 excluded (DEC-04).
- Hyphenated source ID `charizard-mega-x` converted to underscore-safe `charizard_mega_x` in target add-on copies (DEC-02).
- `poly_mesh` geometry (3-vertex triangles, `normalized_uvs: true`) preserved verbatim without conversion; live Bedrock 1.26.60 compatibility remains UNVERIFIED until owner live testing.
- Empty-bone animation tracks preserved verbatim as no-op tracks (DEC-05).

## Source-to-Target Asset Mapping

### Charizard Mega X (`charizard-mega-x` -> `charizard_mega_x`)
- `models/entity/charizard-mega-x.geo.json` -> `resource_pack/models/entity/charizard_mega_x.geo.json` (identifier updated to `geometry.roria_rpg.charizard_mega_x`; 5,544 tris, 22 bones)
- `animations/charizard-mega-x.animation.json` -> `resource_pack/animations/charizard_mega_x.animation.json` (14 clips prefixed `animation.roria_rpg.charizard_mega_x.*`)
- `textures/entity/pokemon/charizard-mega-x.png` -> `resource_pack/textures/entity/pokemon/charizard_mega_x.png` (512x512, binary verbatim copy, SHA-256 `4be972950bc2445b...`)
- `textures/entity/pokemon/charizard-mega-x_shiny.png` -> `resource_pack/textures/entity/pokemon/charizard_mega_x_shiny.png` (512x512, binary verbatim copy, SHA-256 `1f21444c32f1c34f...`)
- `textures/entity/pokemon/charizard-mega-x_mer.png` -> `resource_pack/textures/entity/pokemon/charizard_mega_x_mer.png` (512x512, binary verbatim copy, SHA-256 `b863fad3447d7003...`)
- `textures/entity/pokemon/charizard-mega-x.texture_set.json` -> `resource_pack/textures/entity/pokemon/charizard_mega_x.texture_set.json` (underscore refs)
- `textures/entity/pokemon/charizard-mega-x_shiny.texture_set.json` -> `resource_pack/textures/entity/pokemon/charizard_mega_x_shiny.texture_set.json` (underscore refs)

### Eevee (`eevee` -> `eevee`)
- `models/entity/eevee.geo.json` -> `resource_pack/models/entity/eevee.geo.json` (`geometry.roria_rpg.eevee`; 3,852 tris, 18 bones)
- `animations/eevee.animation.json` -> `resource_pack/animations/eevee.animation.json` (13 clips prefixed `animation.roria_rpg.eevee.*`)
- `textures/entity/pokemon/eevee.png` -> `resource_pack/textures/entity/pokemon/eevee.png` (512x512, verbatim, SHA-256 `4bdcf939098fe773...`)
- `textures/entity/pokemon/eevee_shiny.png` -> `resource_pack/textures/entity/pokemon/eevee_shiny.png` (512x512, verbatim, SHA-256 `10ed877c947dabf2...`)
- PBR/MER: None in source (intended matte). No `.texture_set.json` invented.

### Umbreon (`umbreon` -> `umbreon`)
- `models/entity/umbreon.geo.json` -> `resource_pack/models/entity/umbreon.geo.json` (`geometry.roria_rpg.umbreon`; 3,792 tris, 17 bones)
- `animations/umbreon.animation.json` -> `resource_pack/animations/umbreon.animation.json` (12 clips prefixed `animation.roria_rpg.umbreon.*`)
- `textures/entity/pokemon/umbreon.png` -> `resource_pack/textures/entity/pokemon/umbreon.png` (1024x1024, verbatim, SHA-256 `312a3ab1aa7a168d...`)
- `textures/entity/pokemon/umbreon_shiny.png` -> `resource_pack/textures/entity/pokemon/umbreon_shiny.png` (1024x1024, verbatim, SHA-256 `f08db4b24b703924...`)
- `textures/entity/pokemon/umbreon_mer.png` -> `resource_pack/textures/entity/pokemon/umbreon_mer.png` (1024x1024, verbatim, SHA-256 `79f7ec4ca95412ce...`)
- Created from verified `umbreon_mer.png` (no invented material values):
  - `resource_pack/textures/entity/pokemon/umbreon.texture_set.json`
  - `resource_pack/textures/entity/pokemon/umbreon_shiny.texture_set.json`

### Perrserker (`perrserker` -> `perrserker`)
- `models/entity/perrserker.geo.json` -> `resource_pack/models/entity/perrserker.geo.json` (`geometry.roria_rpg.perrserker`; 4,562 tris, 20 bones)
- `animations/perrserker.animation.json` -> `resource_pack/animations/perrserker.animation.json` (12 clips prefixed `animation.roria_rpg.perrserker.*`)
- `textures/entity/pokemon/perrserker.png` -> `resource_pack/textures/entity/pokemon/perrserker.png` (512x512, verbatim, SHA-256 `ea562f27b8004d76...`)
- `textures/entity/pokemon/perrserker_shiny.png` -> `resource_pack/textures/entity/pokemon/perrserker_shiny.png` (512x512, verbatim, SHA-256 `9a67bf60b84ba95b...`)
- `textures/entity/pokemon/perrserker_mer.png` -> `resource_pack/textures/entity/pokemon/perrserker_mer.png` (512x512, verbatim, SHA-256 `0635fd5f577b3a2a...`)
- Created from verified `perrserker_mer.png` (no invented material values):
  - `resource_pack/textures/entity/pokemon/perrserker.texture_set.json`
  - `resource_pack/textures/entity/pokemon/perrserker_shiny.texture_set.json`

## PBR / Texture-Set Status
- Verified offline: Every `_mer.png` in the pilot has matching normal and shiny `.texture_set.json` files (`format_version: "1.16.100"`), and `resource_pack/manifest.json` declares `"capabilities": ["pbr"]`.
- Unverified at runtime: Actual PBR/emissive/roughness visual output in Minecraft Bedrock 1.26.60 requires owner live testing.
