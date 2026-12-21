# 04 — Integration Change Report (Stages 3, 4, 5)

Date: 2026-12-16
Status: Implemented (Offline Validated; Live Bedrock Runtime Unverified)

## Summary of Changes
- Created files: 35 (all inside `D:\ATLAS\mcporting\bedrock_addon`)
- Modified files: 3 (`resource_pack/manifest.json`, `behavior_pack/texts/en_US.lang`, `resource_pack/texts/en_US.lang`)
- Fallback entity `roria_rpg:creature`: Untouched (verified SHA-256 match against Stage 1 backup)
- Unrelated ATLAS systems & `D:\POKEMON_BEDROCK_PROJECT`: Untouched

## Architectural Decisions Enforced
- DEC-01: 4 separate BP + RP entity definitions (`roria_rpg:charizard_mega_x`, `roria_rpg:eevee`, `roria_rpg:umbreon`, `roria_rpg:perrserker`).
- DEC-02: Namespace `roria_rpg`, underscore-safe identifiers everywhere.
- DEC-03: `roria_rpg:creature` preserved untouched as fallback.
- DEC-04: Micro-Expressions V002 not integrated.
- DEC-05: Empty-bone animation tracks preserved verbatim.
- DEC-07: Stage C remains locked.
- DEC-08: Workspaces and Git repositories untouched.

## Resource Pack Changes (Stage 3 & 4)
- Modified `resource_pack/manifest.json`: added `"capabilities": ["pbr"]`.
- Modified `resource_pack/texts/en_US.lang`: added display names for the 4 pilot Pokémon.
- Added `resource_pack/render_controllers/roria_pilot_pokemon.render_controllers.json`:
  - `controller.render.roria_rpg.pilot_pokemon` switches between `Texture.shiny` and `Texture.default` via `query.property('roria_rpg:is_shiny')`.
- Added `resource_pack/animation_controllers/roria_pilot_pokemon.animation_controllers.json`:
  - `controller.animation.roria_rpg.pilot_pokemon` with states: `idle`, `walk`, `run`, `attack`, `special_attack`.
  - Locomotion driven by `query.modified_move_speed` when `roria_rpg:anim_state == 'auto'`, or deterministic override via `roria_rpg:anim_state`.
  - One-shot `attack` and `special_attack` return to `idle` on `query.all_animations_finished && query.property('roria_rpg:anim_state') != '<state>'` (or immediate return if set to `idle`).
- Added 4 client entity definitions:
  - `resource_pack/entity/charizard_mega_x.entity.json`
  - `resource_pack/entity/eevee.entity.json`
  - `resource_pack/entity/umbreon.entity.json`
  - `resource_pack/entity/perrserker.entity.json`

### Exposed vs Intentionally Unwired Animation Clips
- Exposed in pilot controller (5 per species): `idle`, `walk`, `run`, `attack`, `special_attack`.
- Intentionally NOT exposed in pilot (retained in `.animation.json` files for future milestones):
  - Charizard Mega X: `fly`, `jump`, `damage`, `faint`, `victory`, `summon`, `return`, `mega_evolution`, `sleep`
  - Eevee: `jump`, `damage`, `faint`, `victory`, `summon`, `return`, `evolution`, `sleep`
  - Umbreon: `jump`, `damage`, `faint`, `victory`, `summon`, `return`, `sleep`
  - Perrserker: `jump`, `damage`, `faint`, `victory`, `summon`, `return`, `sleep`

## Behavior Pack Changes (Stage 5)
- Added 4 BP entity definitions (`format_version: "1.26.0"`, zero experimental APIs):
  - `behavior_pack/entities/charizard_mega_x.json` (collision `1.6 x 2.2`)
  - `behavior_pack/entities/eevee.json` (collision `0.7 x 0.9`)
  - `behavior_pack/entities/umbreon.json` (collision `0.8 x 1.1`)
  - `behavior_pack/entities/perrserker.json` (collision `0.9 x 1.2`)
- Synced properties on all 4 pilot entities:
  - `roria_rpg:is_shiny` (`bool`, default `false`, `client_sync: true`)
  - `roria_rpg:anim_state` (`enum`: `auto`, `idle`, `walk`, `run`, `attack`, `special_attack`, default `auto`, `client_sync: true`)
- Native BP events for owner runtime testing (via `/event entity`):
  - `roria_rpg:set_shiny_on`, `roria_rpg:set_shiny_off`
  - `roria_rpg:anim_auto`, `roria_rpg:anim_idle`, `roria_rpg:anim_walk`, `roria_rpg:anim_run`, `roria_rpg:anim_attack`, `roria_rpg:anim_special_attack`
  - One-shot `anim_attack` and `anim_special_attack` attach component group `roria_rpg:oneshot_reset` (`minecraft:timer`, `0.35s`, non-looping -> fires `roria_rpg:anim_auto`) so the client plays the full one-shot clip once and cleanly returns to `idle`.
- Modified `behavior_pack/texts/en_US.lang`: added display names for the 4 pilot Pokémon.
- No battle, capture, evolution, breeding, trading, or Pokédex UI systems added.

## Revision 1 — Owner-Approved Live Defect Fixes (Fix A & Fix B)
Triggered by Stage 8 live Bedrock 1.26.60 testing (Screenshot 2026-12-16 205928.png):
- **Fix A (Quad-padded `poly_mesh.polys` in target add-on copies ONLY)**:
  - Converted all 3-vertex triangles `[v0, v1, v2]` to 4-vertex degenerate quads `[v0, v1, v2, v2]` (workaround for Bedrock MCPE-186053) across:
    - `resource_pack/models/entity/charizard_mega_x.geo.json` (5,544 polys)
    - `resource_pack/models/entity/eevee.geo.json` (3,852 polys)
    - `resource_pack/models/entity/umbreon.geo.json` (3,792 polys)
    - `resource_pack/models/entity/perrserker.geo.json` (4,562 polys)
  - `D:\POKEMON_BEDROCK_PROJECT` preserved 100% untouched.
- **Fix B (`minecraft:scale` + matched `collision_box` in BP entities)**:
  - `behavior_pack/entities/charizard_mega_x.json`: `scale = 1.35`, `collision_box = 1.8 x 2.4`
  - `behavior_pack/entities/eevee.json`: `scale = 0.60`, `collision_box = 0.5 x 0.65`
  - `behavior_pack/entities/umbreon.json`: `scale = 0.90`, `collision_box = 0.75 x 1.0`
  - `behavior_pack/entities/perrserker.json`: `scale = 0.85`, `collision_box = 0.8 x 0.95`
- **Fix C (Skipped per owner scope)**: `resource_pack/sounds/sound_definitions.json` left untouched.
- **Post-fix offline validation**: `mw_check.py` exit code `0` (4 pass, 0 fail, 4 skip); quad/immutability validator exit code `0` (100% 4-vertex polys, fallback & source SHA-256 unchanged). Live runtime re-test pending.

## Revision 2 — Owner-Approved Live Defect Fixes (Stationary Mode, Pokédex Scale Calibration, Fix D & Fix E)
- **Stationary inspection mode**: Removed roaming AI (`random_stroll`, `navigation.walk`, `movement.basic`, `jump.static`, `look_at_player`) from all 4 pilot BP entities so models stay still unless animations are triggered via `/event`.
- **Pokédex-calibrated scales (vs ~1.875-block player)**:
  - `charizard_mega_x`: `scale 1.55`, `collision_box 2.0 x 2.75`
  - `eevee`: `scale 0.90`, `collision_box 0.65 x 0.85`
  - `umbreon`: `scale 1.40`, `collision_box 1.0 x 1.45`
  - `perrserker`: `scale 1.15`, `collision_box 1.0 x 1.20`
- **Fix D (UV island dilation on 8 color PNGs in target add-on ONLY)**:
  - Multi-source BFS dilated all pure-black `(0,0,0)` unpainted UV gutter pixels on `{charizard_mega_x,eevee,umbreon,perrserker}{,_shiny}.png`.
  - Verified `0` remaining black gutter pixels and `0` black-sampling UV triangles across all 4 species. `D:\POKEMON_BEDROCK_PROJECT` untouched.
- **Fix E (Rigid-bone safe `special_attack` animations in 4 target `.animation.json` files)**:
  - Removed empty-bone `neck` rotation on `charizard_mega_x` (`attack` & `special_attack`).
  - Clamped `special_attack` bone rotations on all 4 species to rigid-socket safe envelopes (`chest`/`pelvis` <= `±7°`, `head` <= `±10°`, `arm` <= `±22°`, `tail` <= `±12°`).
  - **Fix E2 (Perrserker eyes in `special_attack`)**: Moved `special_attack` pitch from `head` to `chest` in `resource_pack/animations/perrserker.animation.json` because Perrserker's eye geometry lives on `chest` while helmet/beard live on child `head` — pitching `chest` moves head + helmet + eyes together as one locked unit.
- **Post-fix offline validation**: `mw_check.py` exit code `0` (4 pass, 0 fail, 4 skip). Synced BP & RP to Minecraft Bedrock `development_behavior_packs\roria_rpg_pilot_bp` and `development_resource_packs\roria_rpg_pilot_rp`. Live runtime re-test pending.
