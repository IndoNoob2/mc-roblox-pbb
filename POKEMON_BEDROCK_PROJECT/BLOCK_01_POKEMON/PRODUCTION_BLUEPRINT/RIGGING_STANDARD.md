# RIGGING STANDARD — BLOCK 01 Pokémon Asset System (V005 Baseline)

**Status:** Stage C Production Blueprint (Derived from Owner-Approved Stage B `V005`)  
**Effective Date:** `2026-12-16`  
**Engine Reference:** `SHARED_TOOLS/BLENDER/pokemon_v2_engine.py` (`reparent_for_articulated_rig`, `finalize_group_articulated`, `assemble_v2_creature`)

---

## 1. Bedrock-Native Rigid Articulated Rigging (`articulated_rigid=True`)
Minecraft Bedrock `poly_mesh` geometry supports **100% rigid per-bone vertex ownership only** (no multi-bone smooth skinning weights).
- Each primary animated bone owns its own closed manifold solid with **`1.0` rigid vertex-group weight** and **zero cross-bone weight blending**.
- Total bone count in approved `V005` baseline: **`16–22` bones** (`8–13` populated with `poly_mesh`, remaining helper/pivot bones retained for hierarchy).

## 2. Standard Bone Archetypes & Hierarchy
All rigs root at `root` (`[0, 0, 0]` ground contact) -> `pelvis` -> `chest`:

| Archetype | Core Bone Chain | Approved `V005` Species |
| :--- | :--- | :--- |
| **Winged Biped** (`22` bones) | `root -> pelvis -> chest -> {neck -> head -> jaw, wing_l/r, arm_l/r, tail_1 -> tail_flame}`, `pelvis -> leg_l/r` | `charizard`, `charizard-mega-x`, `charizard-mega-y` |
| **Tailed Biped** (`16–20` bones) | `root -> pelvis -> chest -> {neck -> head -> [ear_l/r], arm_l/r -> [claws_idle_l/r, blade_attack_l/r], tail_1 -> [tail_flame]}`, `pelvis -> leg_l/r` | `charmander`, `charmeleon`, `meowth`, `meowth-alola`, `meowth-galar`, `perrserker` |
| **Quadruped** (`17–19` bones) | `root -> pelvis -> chest -> {neck -> head -> [ear_l/r], [ruff], [ribbon_l/r], front_leg_l/r, tail_1 -> [tail_fin]}`, `pelvis -> back_leg_l/r` | `eevee`, `vaporeon`, `jolteon`, `flareon`, `espeon`, `umbreon`, `leafeon`, `glaceon`, `sylveon`, `persian`, `persian-alola` |

## 3. Mandatory `V005` Rigging Rules
1. **Tail Parenting (`reparent_for_articulated_rig`):**
   - `tail_1` MUST be parented to **`chest`** (NOT `pelvis`) so torso pitch/yaw during `attack` and `special_attack` carries the tail cleanly without detaching from the lower back.
   - Terminal attachments (`tail_flame`, `tail_fin`) MUST parent directly to **`tail_1`** (bypassing empty collapsed `tail_2` / `tail_3` bones).
2. **Exact Token Bone Classification (No Substring Collisions):**
   - Never classify primitives with raw substring checks (`"arm" in name`, `"ear" in name`) on full object names — species names like `charmander`/`charmeleon` contain `"arm"` (misrouting legs to `arm_l/r`) and `"beard"` contains `"ear"` (misrouting beards to `ear_r`).
   - Always strip `f"{species}_"` first and match exact `_`-delimited tokens.
3. **Biped T-Pose Relaxation (`relax_tpose_deg`):**
   - Rotate `arm_l/r` and all child bones/vertices (`hand_*`, `claws_idle_*`, `blade_attack_*`) downward `32°–38°` around the shoulder pivot *after* texture painting (`38°` on Meowth line, `34°` on Perrserker).
4. **Two-State Transforming Appendages:**
   - Mutually exclusive meshes (e.g., `perrserker` `claws_idle_l/r` vs `blade_attack_l/r`) MUST be child bones under `arm_l/r`, toggled exclusively via `[1,1,1]` / `[0,0,0]` scale tracks across every animation.
5. **Symmetry Assertion:**
   - Automated QA MUST assert exact symmetrical polygon counts for `ear_l == ear_r`, `arm_l == arm_r`, `leg_l == leg_r`, `front_leg_l == front_leg_r`, `back_leg_l == back_leg_r`, `wing_l == wing_r`.
