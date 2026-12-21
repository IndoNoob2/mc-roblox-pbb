# FILE STRUCTURE STANDARD — BLOCK 01 Pokémon Asset System (V005 Baseline)

**Status:** Stage C Production Blueprint (Derived from Owner-Approved Stage B `V005`)  
**Effective Date:** `2026-12-16`

---

## 1. Root Workspace Policy
- All heavy 3D assets, masters, renders, caches, and packaged `.mcpack` outputs MUST reside on Drive D (`D:\POKEMON_BEDROCK_PROJECT\`), keeping C: clean.
- Target Minecraft Bedrock add-on workspace: `D:\ATLAS\mcporting\bedrock_addon\`.

## 2. Canonical `BLOCK_01_POKEMON/` Directory Layout
```text
D:\POKEMON_BEDROCK_PROJECT\BLOCK_01_POKEMON\
├── APPROVED\
│   └── STAGE_B_V005_APPROVAL.json          # Immutable owner approval lock manifest
├── CONVERTED_ASSETS\
│   └── pokemon_block01_prototypes_rp.mcpack # Packaged Bedrock RP (8.40 MB, 147 files)
├── DATABASE\                                # PokéAPI Gen 1-9 normalized JSON (1,025 species / 1,351 varieties)
├── GAME_READY_ASSETS\                       # Flat staging output from Blender builders
│   ├── ANIMATIONS\
│   ├── ENTITIES\
│   ├── MODELS\
│   ├── RENDER_CONTROLLERS\
│   └── TEXTURES\
├── MASS_PRODUCTION\                         # Stage C batch outputs (locked until Blueprint approval)
├── MASTER_ASSETS\
│   └── MODELS\                              # Version-preserved *_V001..V005.blend masters (NEVER shipped in RP)
├── PRODUCTION_BLUEPRINT\                    # 12 canonical Stage C standard documents (this folder)
├── PROTOTYPES\
│   ├── POKEMON_01..03\                      # Versioned V001..V005 previews & manifests
│   └── MICRO_EXPRESSIONS\V001..V002\        # Micro-expression prototypes
├── QUALITY_ASSURANCE\                       # Automated QA JSONs & reports
├── REFERENCES\                              # Official 2D visual references (186 files)
├── REPORTS\                                 # PROGRESS.md, REVISION_LOG.md, NEXT_STEPS.md, PROTOTYPE_PROGRESS.md
└── RUNTIME_PACKAGE\
    └── resource_pack\                       # Clean Bedrock RP mirror (0 .blend leaks)
        ├── manifest.json
        ├── animations\<id>.animation.json
        ├── entity\<id>.entity.json
        ├── models\entity\<id>.geo.json
        ├── render_controllers\<id>.render_controllers.json
        └── textures\entity\pokemon\<id>[_shiny|_mer].png + .texture_set.json
```

## 3. Target `bedrock_addon/` Integration Layout (`D:\ATLAS\mcporting\bedrock_addon\`)
- **Resource Pack (`resource_pack/`):**
  - `models/entity/pokemon/<bedrock_id>.geo.json`
  - `textures/entity/pokemon/<bedrock_id>[_shiny|_mer].png` + `.texture_set.json`
  - `animations/pokemon/<bedrock_id>.animation.json`
  - `animation_controllers/roria_pokemon.animation_controllers.json`
  - `render_controllers/roria_pokemon.render_controllers.json`
  - `entity/<bedrock_id>.entity.json`
- **Behavior Pack (`behavior_pack/`):**
  - `entities/<bedrock_id>.json` (or unified `roria_creature.json` with species dispatch)

## 4. Storage Hygiene Rules
- **Zero Master Leaks:** `.blend`, `.blend1`, `_raw_*.png`, and QA JSONs MUST NEVER enter `RUNTIME_PACKAGE/` or `.mcpack`.
- **Avoid Permanent Duplicate Mirrors:** `GAME_READY_ASSETS/` currently duplicates `145` files (`12.83 MB`) already in `RUNTIME_PACKAGE/` plus `40` files (`6.28 MB`) in `_BACKUP_PRE_ANIM_FIX/`. In Stage C Mass Production, export directly to a single staging directory before `.mcpack` packaging.
