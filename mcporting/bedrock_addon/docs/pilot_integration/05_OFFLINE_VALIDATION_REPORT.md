# 05 — Offline Validation Report (Stage 6)

Date: 2026-12-16
Status: Offline Checks PASSED (Live Bedrock Runtime Validation NOT YET PERFORMED)

## Important Distinction
Offline validation confirms JSON syntax, manifests, identifier consistency, asset references, and immutability of source/fallback files. It does NOT verify live rendering, `poly_mesh` compatibility, PBR shading, animation playback, collision feel, or FPS performance inside Minecraft Bedrock 1.26.60.

## Check 1: `mw_check.py` (Existing Validator)
Command:
`python3 "D:/ATLAS/mcporting/.agents/skills/minewright-checks/scripts/mw_check.py" "D:/ATLAS/mcporting/bedrock_addon"`
Exit code: `0`

| Check | Status | Details |
|---|---|---|
| `json` | VERIFIED (PASS) | 38 JSON files parsed, 0 errors, 0 warnings |
| `manifest` | VERIFIED (PASS) | 2 packs (`behavior_pack`, `resource_pack`), valid UUIDs, `min_engine_version [1, 26, 60]` |
| `identifiers` | VERIFIED (PASS) | Single namespace `roria_rpg`; 5 BP entities match 5 RP client entities (`charizard_mega_x`, `creature`, `eevee`, `perrserker`, `umbreon`) |
| `components` | VERIFIED (PASS) | 0 legacy/rejected components for 1.26.0 |
| `typescript` | SKIPPED | No `package.json` |
| `lint` | SKIPPED | No `package.json` |
| `mct` | SKIPPED | Creator Tools validation is opt-in |
| `test` | SKIPPED | No `package.json` |

## Check 2: Pilot-Specific Integrity & Immutability Validator
Command: Read-only Python validation script executed against `D:\ATLAS\mcporting\bedrock_addon`, Stage 1 backup, and `D:\POKEMON_BEDROCK_PROJECT`
Exit code: `0`

- JSON syntax across all 38 files: VERIFIED (PASS)
- Duplicate identifiers (BP entities, RP entities, geometries, animations, render controllers, animation controllers): VERIFIED (0 duplicates)
- Geometry references & bone integrity: VERIFIED (5 geometries, 0 missing bone references across all 53 animation clips)
- Texture files & PNG headers: VERIFIED (all referenced normal/shiny/MER PNGs exist with valid IHDR dimensions)
- `.texture_set.json` & MER coverage: VERIFIED (`charizard_mega_x`, `umbreon`, `perrserker` all have normal + shiny `.texture_set.json` referencing existing PNGs; `eevee` has no invented `.texture_set.json`)
- Animation controller state/transition integrity: VERIFIED (`controller.animation.roria_rpg.pilot_pokemon` initial state, clip refs, and transition targets all valid)
- Underscore-safe identifiers (no hyphens in target add-on IDs): VERIFIED (0 hyphens)
- Fallback entity `roria_rpg:creature` immutability vs Stage 1 backup: VERIFIED (7/7 core files identical SHA-256)
- Source asset immutability (`D:\POKEMON_BEDROCK_PROJECT` pilot assets + `.mcpack`): VERIFIED (9/9 checked SHA-256 hashes identical to Stage 0 baseline)

## Unverified / Pending Owner Runtime Testing
- Live pack import & load in Minecraft Bedrock 1.26.60: NOT TESTED
- `poly_mesh` 3-vertex triangle rendering & UV mapping: NOT TESTED
- PBR/MER visual shading: NOT TESTED
- Shiny texture toggle in live gameplay: NOT TESTED
- Animation playback & one-shot return to idle: NOT TESTED
- Collision box & ground contact: NOT TESTED
- Performance scaling (1 / 10 / 20 / 30 entities): NOT TESTED
