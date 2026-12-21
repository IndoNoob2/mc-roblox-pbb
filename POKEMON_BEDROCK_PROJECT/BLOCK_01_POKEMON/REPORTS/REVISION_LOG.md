# Prototype Revision Log — Stage B

Tracks every prototype version (`V001`, `V002`, `V003`, `B2_EVOLUTIONS/V001`, ..., `APPROVED`) and all user review feedback before locking `PRODUCTION_BLUEPRINT/`.

---

## Entry 001 — Sub-Milestone B1 Initial Release (`V001`)
- **Version**: `V001` *(Preserved untouched)*
- **Date**: `2026-12-14`
- **User Feedback**: Requested overhaul to match 6 official-style in-game Pokémon screenshots (Lapras, Corsola, Primal Kyogre, Ceruledge + Pikachu, Darkrai).
- **Approval Status**: `SUPERSEDED_BY_V002`

---

## Entry 002 — Style Overhaul (`V002`)
- **Version**: `V002` *(Preserved untouched)*
- **Date**: `2026-12-14`
- **User Feedback**: *"some body parts are not attached like its floating for no reason, fix it"*
- **Root-Cause Diagnosis (Verified via Blender BVH Triangle-Overlap Audit)**:
  1. 8 iterations of Laplacian `SMOOTH` shrank welded hands, feet, cheeks, forehead, and shoulders inward, creating air gaps behind non-welded claws, whiskers, iron coin, and wing roots.
  2. Meowth's curled tail (`tail_stalk` + `tail_curl`) had a 3 cm gap between segments, turning the curled spiral into a floating island behind the body.
  3. Mega Charizard X's wing blades and `DECIMATE` sharp tips left disconnected islands/micro-fragments, and rigid 1.0 vertex weights tore joints during action poses.
- **Approval Status**: `SUPERSEDED_BY_V003`

---

## Entry 003 — Sub-Milestone B1 Zero-Floating Attachment & Smooth Skinning Fix (`V003`)
- **Prototypes**: `charizard`, `charizard-mega-x`, `charizard-mega-y`, `eevee`, `meowth`, `meowth-alola`, `meowth-galar` (+ 7 Shinies)
- **Version**: `V003` *(Preserved untouched)*
- **Date**: `2026-12-14`
- **Implemented Changes**:
  1. Gentle volume-preserving smoothing (`factor=0.35, iterations=3`) + auto-removal of `<25`-face stray micro-fragments.
  2. Continuous single-loft Meowth tails + deeply embedded claws, fangs, whiskers, koban coins, wings, blades, shoulder spikes, and flames.
  3. Smooth 2-bone capsule weight blending on welded bodies/wings + exact BVH triangle-triangle overlap check (`verify_v003_attachment.py`).
- **User Feedback**: *"oke continue"* (proceeded to Sub-Milestone B2).
- **QA Verdict**: **`64/64 PASS`** (0 floating islands across all 7 models).
- **Approval Status**: `PROCEEDED_TO_B2_PENDING_FINAL_GATE`

---

## Entry 004 — Sub-Milestone B2 Complete Evolution Families (`B2_EVOLUTIONS/V001`) + Bedrock `.mcpack`
- **Prototypes**:
  - `POKEMON_01`: `charmander`, `charmeleon` (+ 2 Shinies)
  - `POKEMON_02`: `vaporeon`, `jolteon`, `flareon`, `espeon`, `umbreon`, `leafeon`, `glaceon`, `sylveon` (+ 8 Shinies)
  - `POKEMON_03`: `persian`, `persian-alola`, `perrserker` (+ 3 Shinies)
- **Version**: `B2_EVOLUTIONS/V001`
- **Date**: `2026-12-14`
- **Implemented Highlights**:
  1. Built all 13 remaining evolution varieties using the locked V003 continuous voxel-welded single-surface standard, `512x512` flush anime-painted UV maps, 100% Shiny reuse, and selective MER PBR (only where emissive flames/rings, gems, or Viking iron/steel require it).
  2. Caught and fixed 1 dorsal-ridge island alignment issue on `vaporeon` via exact BVH triangle-overlap audit so all `14/14` Vaporeon islands physically intersect the spine (`floating=[]`).
  3. Demonstrated regional-variant & family rig/animation reuse (`persian` & `persian-alola` share feline quadruped rig/animations; all 8 Eeveelutions share the standardized quadruped rig base with bespoke species extensions like `vaporeon` `tail_fin` + `swim` animation and `sylveon` `ribbon_l`/`ribbon_r` bones).
  4. Packaged and validated Bedrock Resource Pack (`CONVERTED_ASSETS/pokemon_block01_prototypes_rp.mcpack`: **147 files**, **6.53 MB** compressed, `0` JSON/texture errors, `0` `.blend` leaks).
- **QA Verdict**: **`181/181 PASS`** across all **20 varieties + 20 Shinies** (0 Minecraft cubes, 0 floating islands).
- **Approval Status**: `SUPERSEDED_BY_B2_V002`

---

## Entry 005 — Sub-Milestone B2 Face & Eye Overhaul (`B2_EVOLUTIONS/V002`)
- **Prototypes**: All 13 B2 evolutions (`charmander`, `charmeleon`, `vaporeon`, `jolteon`, `flareon`, `espeon`, `umbreon`, `leafeon`, `glaceon`, `sylveon`, `persian`, `persian-alola`, `perrserker` + 13 Shinies)
- **Version**: `B2_EVOLUTIONS/V002` *(preserving `B2_EVOLUTIONS/V001` untouched)*
- **Date**: `2026-12-14`
- **User Feedback**: *"The face is extremely bad like charmender, and the overall eyes are weird"*
- **Implemented Changes**:
  1. Added **Dedicated High-Resolution Seamless Face UV Projection** (`unwrap_with_highres_face`) in `pokemon_v2_engine.py`: allocates a dedicated `~220×220 px` seamless spherical UV island to the front face on the same `512×512` PNG (~4× higher texel density, zero UV seam cuts across eyes/mouth, zero extra VRAM).
  2. Replaced hard binary flat-plane eye masks with an **Anti-Aliased Spherical SDF Anime Eye Painter** (`paint_anime_eye_sdf` + `head_spherical_coords`) supporting `cute_oval`, `almond_sleek`, `fierce_dragon`, and `cat_slit` anime styles with smooth upper lashes, vertical gradient irises, clean white catchlights, and zero snout-wrapping distortion.
  3. Re-sculpted Charmander's head & snout into a smooth rounded egg/pear silhouette (removing the pinched snowman snout crease) and repositioned eyes, subtle brow ticks, nostrils, and smile naturally.
  4. Repackaged `pokemon_block01_prototypes_rp.mcpack` (**5.97 MB** compressed, 147 files, `0` errors).
- **QA Verdict**: **`181/181 PASS`** across all **20 varieties + 20 Shinies** (`0` cubes, `0` floating islands).
- **Approval Status**: `SUPERSEDED_BY_B2_V003`

---

## Entry 006 — Species-Faithful Flat Graphic Pokémon Eyes (`B2_EVOLUTIONS/V003`)
- **Prototypes**: All 13 B2 evolutions (+ 13 Shinies)
- **Version**: `B2_EVOLUTIONS/V003` *(preserving `V001` & `V002` untouched)*
- **Date**: `2026-12-14`
- **User Feedback**: *"the eyes are ugly and too realistic, for some pokemon the eyes are quite different and not the same, ex vaporean doesnt have anime eyes but it has like this [official Vaporeon artwork]"*
- **Implemented Changes**:
  - Replaced the single human-eyeball SDF template with **5 species-faithful official Pokémon eye archetypes** (zero uncanny white sclera rings on non-sclera species!):
    1. `solid_black_crescent` (`vaporeon`, `jolteon`, `flareon`): Solid pure-black almond + small colored lower crescent + single bold white oval shine.
    2. `mystic_pupilless` (`espeon`, `glaceon`, `sylveon`): Flat species-colored almond/oval with thin dark outline & single white oval shine (no black bullseye pupil, no white sclera).
    3. `charmander_classic` (`charmander`): Tall vertical black/teal oval with tall white inner-upper highlight (classic Sugimori/Switch Charmander).
    4. `fierce_dragon` (`charmeleon`): Sharp angular brow with outer white sclera + bold dark-teal inner iris.
    5. `cat_slit` (`umbreon`, `leafeon`, `persian`, `persian-alola`, `perrserker`): Clean flat species-colored almond + crisp vertical slit pupil (plus flat smug half-lids where appropriate).
  - Repackaged `pokemon_block01_prototypes_rp.mcpack` (**5.93 MB** compressed, 147 files, `0` errors).
- **QA Verdict**: **`181/181 PASS`** across all **20 varieties + 20 Shinies** (`0` cubes, `0` floating islands).
- **Approval Status**: `SUPERSEDED_BY_V005`

---

## Entry 007 — Articulated Modular Rigid-Part Rigging & Final Polish (`V005` — STAGE B APPROVED)
- **Prototypes**: All 20 Stage B varieties (+ 20 Shinies) + all 20 animation sets + Micro-Expressions `V002` (`charmander`, `eevee`)
- **Version**: `V005` *(preserving `V001`–`V004` untouched)*
- **Date**: `2026-12-16`
- **Implemented Changes**:
  1. Rebuilt all 20 models with Bedrock-native articulated modular rigid-part topology (`finalize_group_articulated`, `reparent_for_articulated_rig`, `sanitize_rigid_animations`): watertight per-bone solids (`open_edges=0`, `bad_indices=0`), `tail_1.parent="chest"`, Y-yaw tail animations (`tail_z_keys=0`).
  2. Fixed Charmander/Charmeleon bone token matching (legs no longer misrouted to `arm_l/r`), relaxed biped T-pose arms (`34°–38°` A-pose on Meowth/Alola/Galar/Perrserker), extended Charizard/Mega-Y tail & neck roots, upgraded Umbreon neon rings (`1024x1024` smooth SDF).
  3. Repackaged `pokemon_block01_prototypes_rp.mcpack` (**8.40 MB**, 147 files, `sha256:816cd95c1178cb3f`).
- **Approval Status**: `APPROVED_BY_OWNER` (`2026-12-16` — models + animations approved; locked in `APPROVED/STAGE_B_V005_APPROVAL.json`)
