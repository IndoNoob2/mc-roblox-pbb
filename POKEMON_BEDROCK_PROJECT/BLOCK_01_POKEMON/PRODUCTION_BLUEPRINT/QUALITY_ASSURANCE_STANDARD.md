# QUALITY ASSURANCE STANDARD — BLOCK 01 Pokémon Asset System (V005 Baseline)

**Status:** Stage C Production Blueprint (Derived from Owner-Approved Stage B `V005`)  
**Effective Date:** `2026-12-16`  
**Scripts:** `SHARED_TOOLS/PYTHON/prototype_qa.py`, `SHARED_TOOLS/BLENDER/verify_v003_attachment.py`, `D:\ATLAS\mcporting\.agents\skills\minewright-checks\scripts\mw_check.py`

---

## 1. Three-Tier Verification Gate (Mandatory — Never Conflate Tiers)
1. **Tier 1 — Automated Offline Geometry, Rig, Texture & JSON QA (Required for every build):**
   - `cubes == 0` (zero Minecraft cuboid geometry).
   - `open_edges == 0` and `bad_indices == 0` on every bone `poly_mesh` in `.geo.json`.
   - `tris <= 8,000` (target `3,000–6,000`), `normalized_uvs == true`, UV bounds within `[0, 1]`.
   - `BVH floating_islands == 0` (all accessories/appendages intersect host solid).
   - `tail_1.parent == "chest"`, `tail_flame`/`tail_fin.parent == "tail_1"`, `tail_z_keys == 0`.
   - Symmetrical poly counts on paired L/R bones (`ear_l == ear_r`, `arm_l == arm_r`, `leg_l == leg_r`, `front_leg_l == front_leg_r`, `back_leg_l == back_leg_r`, `wing_l == wing_r`).
   - `missing_bone_refs == 0` across all `.animation.json` clips.
   - `orphaned_mer_png == 0` (every `_mer.png` has matching `<id>.texture_set.json` and `<id>_shiny.texture_set.json`).
   - `blend_leaks == 0` inside `RUNTIME_PACKAGE/` and `.mcpack`.
   - `mw_check.py` PASS on target `bedrock_addon/` (`manifest`, `json`, `identifiers`, `components`).

2. **Tier 2 — Visual QA Inspection (`vision_analyze` + Official Reference Comparison):**
   - Inspect `FRONT`, `HERO`, `SIDE`, `BACK`, `SHINY`, and `POSE` (attack/special_attack) renders side-by-side against official references (`REFERENCES/`).
   - Explicitly audit: eye archetype & brow slant (`\ /`), mouth curvature, flush forehead gem/coin in `SIDE`, inner-ear front/back seams, limb/neck/tail sockets under extreme pose, A-pose arm relaxation on bipeds, smooth ring/band borders, and Shiny palette accuracy.
   - Any batch-wide visual defect discovered on one species MUST be propagated across the entire active batch.

3. **Tier 3 — Explicit Owner Approval & Live Minecraft Bedrock Verification:**
   - Never approve assets on the owner's behalf.
   - Never claim Minecraft Bedrock runtime compatibility without live in-game verification evidence (screenshots + Content Log with 0 errors).

## 2. Stage B V005 Verified Benchmark
- `20/20` models: `open_edges=0`, `bad_indices=0`, `cubes=0`, `missing_bone_refs=0`, `tail_z_keys=0`.
- Average `4,152` tris (`3,448–5,926`), `16–22` bones, `12–14` animations (`253` total).
- Approved by owner on `2026-12-16` (`APPROVED/STAGE_B_V005_APPROVAL.json`).
