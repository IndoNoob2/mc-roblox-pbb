# PRODUCTION WORKFLOW — BLOCK 01 Pokémon Asset System (V005 Baseline)

**Status:** Stage C Production Blueprint (Derived from Owner-Approved Stage B `V005`)  
**Effective Date:** `2026-12-16`

---

## 1. End-to-End Species / Batch Production Pipeline
Every new Pokémon family or batch in Stage C follows this exact 7-step loop:

1. **Reference & Spec Lookup (`DATABASE/` + `REFERENCES/`):**
   - Read canonical stats, forms, evolutions, and Shiny palettes from `BLOCK_01_POKEMON/DATABASE/`.
   - Inspect official 2D/3D references in `BLOCK_01_POKEMON/REFERENCES/` before coding geometry or eyes.
2. **Procedural Builder Authoring (`SHARED_TOOLS/BLENDER/`):**
   - Reuse archetype templates (`Winged Biped`, `Tailed Biped`, `Quadruped`, etc.) from `pokemon_v2_engine.py`.
   - Build closed per-bone solids (`finalize_group_articulated`), call `reparent_for_articulated_rig(bones_spec)`, paint 3D-to-UV (`512x512` default; `1024x1024` only by approved high-detail exception) with 3D BVH AO + canonical eye archetype, call `assemble_v2_creature(..., articulated_rigid=True, relax_tpose_deg=...)`, and pass animations through `sanitize_rigid_animations(anims)`.
   - Never overwrite prior version folders or `.blend` masters.
3. **1–2 Sample Pilot Run (Before Full Batch):**
   - Run headless Blender on 1–2 representative species (`--only <species>`) before running the full batch.
4. **Automated Tier-1 QA:**
   - Verify `open_edges == 0`, `bad_indices == 0`, `BVH floating == 0`, L/R bone symmetry, `missing_bone_refs == 0`, `tail_z_keys == 0`, and `orphaned_mer_png == 0`.
5. **Visual Tier-2 QA (`vision_analyze`):**
   - Inspect `FRONT`, `SIDE`, `BACK`, `SHINY`, and `POSE` renders against official references. Fix any defects batch-wide before handoff.
6. **Packaging (`package_bedrock_rp.py`):**
   - Mirror verified runtime files into `RUNTIME_PACKAGE/resource_pack/` (0 `.blend` leaks) and emit `.mcpack`.
7. **Owner Gate & Lock:**
   - Deliver exact absolute paths to previews, `.blend` masters, and `.mcpack` with status `AWAITING_APPROVAL`.
   - Record explicit owner approval in `APPROVED/` before unlocking the next batch or Bedrock integration.

## 2. Batch Sizing & Rollout Order (Stage C Mass Production)
- **Batch Size:** `10–20` varieties (2–4 evolution families) per batch so QA, visual review, and revision cycles remain fast and deterministic.
- **Priority Order:**
  1. **Pilot Integration:** Integrate the `20` approved `V005` varieties into `D:\ATLAS\mcporting\bedrock_addon` and complete Live Minecraft Bedrock `1.26.60` verification (confirming `poly_mesh` 3-tri arity, PBR MER, and Animation Controller transitions).
  2. **Roria Core Starters & Early-Route Families:** Prioritize starter lines and early-game encounters defined in `RORIA_RPG` design docs.
  3. **Regional / Generation Batches:** Scale systematically across remaining Pokédex scope once owner confirms Gen 1–7 (`802` species) vs Gen 1–9 (`1,025` species / `1,351` varieties).

## 3. Hard Standing Rules
- Never open GUI apps (Blender GUI, Blockbench, GIMP, Minecraft) without explicit owner permission.
- Never extract assets from Roblox Studio or unauthorized third-party sources (`DEC-011`).
- Never start Mass Production before explicit owner approval of this 12-document Production Blueprint.
