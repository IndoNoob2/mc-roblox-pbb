# MODELING STANDARD — BLOCK 01 Pokémon Asset System (V005 Baseline)

**Status:** Stage C Production Blueprint (Derived from Owner-Approved Stage B `V005`)  
**Effective Date:** `2026-12-16`  
**Source Baseline:** `BLOCK_01_POKEMON/APPROVED/STAGE_B_V005_APPROVAL.json` (20 varieties + 20 Shinies)

---

## 1. Visual Direction (Mandatory)
- **Style:** Stylized Smooth 3D (Loomian Legacy / modern Switch Pokémon silhouette fidelity).
- **Zero Cuboid Models:** Minecraft-style block/cube geometry (`cubes: [...]`) is strictly prohibited in all final Pokémon `.geo.json` assets (`0` cubes across all 20 approved `V005` models).
- **Primary Authoring Tool:** Blender `5.3.0` headless CLI (`D:/Code/Blender/blender.exe --background --python ...`) via `SHARED_TOOLS/BLENDER/pokemon_v2_engine.py`.

## 2. Topology & Articulated Modular Rigid-Part Architecture (`V005`)
Because Minecraft Bedrock `poly_mesh` bones are 100% rigid (no smooth vertex skinning), every creature MUST be modeled as **closed, watertight per-bone solids** rather than a single hollow voxel-welded skin sliced at export:
1. Group body primitives by primary animated bone (`chest`, `head`, `jaw`, `ear_l/r`, `arm_l/r`, `leg_l/r`, `front_leg_l/r`, `back_leg_l/r`, `tail_1`, `wing_l/r`, `ruff`, `tail_flame`, `tail_fin`, `ribbon_l/r`, `claws_idle_l/r`, `blade_attack_l/r`) via `finalize_group_articulated(...)`.
2. Voxel-remesh each primary bone solid independently (`voxel_size ~0.011–0.015m`, `smooth_iters=3`, `smooth_shade=True`) so every bone mesh is a closed manifold (`open_edges == 0`, `bad_indices == 0`).
3. Collapse non-animated sub-bones (`forearm`, `hand`, `foot`, `paw`, `tail_2`, `tail_3`, `wing_outer`) into their parent solid so thin limbs/membranes never split mid-surface.
4. **Never add post-hoc extruded dome caps** on sliced shells (causes Z-fighting and UV color bleed).

## 3. Joint Embedding & Attachment Rules
- **Zero Floating Islands:** Every surface attachment (horns, spikes, whiskers, claws, gems, helmets, fins) MUST physically intersect its host solid (`BVH floating == 0`).
- **Root Depth:**
  - Neck upper end: embed `+3–6 cm` inside head solid so extreme pitch (`special_attack`) never opens a throat gap.
  - Tail base: start loft `10–15 cm` inside torso past the `tail_1` pivot so wide Y-yaw wags never expose the base cap (verified on `charizard` / `charizard-mega-y`).
  - Thin spikes/whiskers/claws: use `segments >= 10` or explicit root ring inside host mesh so sparse lofts do not skip across the surface.
- **Organic Fins/Crests vs Flat Ribbons:**
  - Organic fins/flukes/dorsal ridges (e.g., `vaporeon`): build multi-segment curved profiles (`thickness ~0.024m`) inside the voxel-remeshed group.
  - Flat ribbons/tapes (e.g., `sylveon`): use `add_wing_sheet` (`voxel_size=None`, `thickness 0.005–0.009m`) with Catmull-Rom subdivided points (`~16` segments) — never voxel-remesh thin tape.
- **Crisp Inner-Ear Patches (`ears_in`):** Sculpt as a separate non-voxelized group (`voxel_size=None`) offset `0.012–0.015m` proud of the outer ear front plane (`-Y`), verifying zero front sawtooth clipping and zero rear poke-through.
- **Protruding Forehead Gems/Coins:** Keep depth (`ry`) flattened and embedded flush in `SIDE` turnaround view.
- **Two-State Appendages:** Model mutually exclusive states (e.g., `perrserker` `claws_idle_l/r` vs `blade_attack_l/r`) as child bones toggled via animation `scale` `[1,1,1]` / `[0,0,0]`.

## 4. Rest Pose Standard
- **Quadrupeds:** Neutral planted stance on `Z = 0` ground plane, facing `-Y` (Blender front).
- **Bipeds:** Natural relaxed **A-pose** (NOT horizontal T-pose). Apply `relax_tpose_deg` (`32°–38°` downward shoulder rotation) inside `assemble_v2_creature(...)` *after* 3D texture painting so 3D-projected paw/claw colors stay exact while rest pose and animations hang naturally.

## 5. Polygon & Vertex Budgets (Measured `V005` Baseline)
| Tier / Archetype | Target Tris | Approved `V005` Measured Range |
| :--- | ---: | :--- |
| Standard Small / Quadruped | `3,000 – 4,200` | `3,448` (`espeon`) – `4,100` (`persian-alola`) |
| Complex / Winged / Multi-Appendage | `4,200 – 6,000` | `4,466` (`charmeleon`) – `5,926` (`sylveon`) |
| **Hard Maximum (Balanced Scenario)** | **`<= 8,000`** | **20/20 avg = `4,152` tris (`1,748–3,005` verts)** |

## 6. Version Preservation
- Never overwrite previous `.blend` masters or preview folders. Emit each revision as the next version (`V001` -> `V002` -> ... -> `V005`).
