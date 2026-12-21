# Roria RPG — Verified Development Status

> **Canonical Status Source:** This document is the canonical implementation & verification status register for Roria RPG.  
> **Parent Report:** [RORIA_RPG_RECOVERY_REPORT.md](./RORIA_RPG_RECOVERY_REPORT.md) | **Decisions:** [RORIA_RPG_DECISION_REGISTER.md](./RORIA_RPG_DECISION_REGISTER.md)  
> **Last Updated:** 2026-12-21

### Status Legend (Canonical)
- **PLANNED** — Documented in `REVERSE_ENGINEERING/` or `ONE-PAGER.md`, with zero code on disk.
- **IN PROGRESS** — Partially implemented, scaffolded, or awaiting completion.
- **IMPLEMENTED** — Code/data/assets exist on disk for the defined scope.
- **STATICALLY VALIDATED** — Passed automated offline checks (`tsc --noEmit`, `eslint`, `node --test`, `mw_check.py`).
- **RUNTIME VERIFIED** — Verified inside real Minecraft Bedrock Edition / BDS runtime. *(Currently NOT TESTED — BDS/Minecraft runtime unavailable in this environment.)*
- **OWNER APPROVED** — Explicitly confirmed by the project owner in `RORIA_RPG_DECISION_REGISTER.md`.

---

## 1. Bedrock Add-On Infrastructure & Assets (`mcporting/bedrock_addon/`)

| System / Component | Classification | Actual Evidence & Verification Notes |
|---|---|---|
| **Reverse Engineering Blueprint (`REVERSE_ENGINEERING/`)** | `STATICALLY VALIDATED` | `17` dirs, `78/78` features, `735/735` scripts audited (`00_EXECUTIVE_SUMMARY.md`). Note: raw Roblox Lua data tables are not present in workspace. |
| **Design Docs (`docs/ONE-PAGER.md`, `docs/ASSET_MANIFEST_PLAN.md`)** | `STATICALLY VALIDATED` | Synchronized to `DEC-013` (Gen 1–2 / 251 species) and `DEC-015` (34 Capture Balls: 16 Standard + 18 Type). |
| **Pack Manifests (`behavior_pack/manifest.json`, `resource_pack/manifest.json`)** | `STATICALLY VALIDATED` | `format_version: 2`, `min_engine_version: [1, 26, 60]`, Stable `@minecraft/server 2.11.0` & `@minecraft/server-ui 2.3.0`, UUID cross-dependency valid. Passed `mw_check.py`. |
| **Central Configuration (`src/config.ts`)** | `STATICALLY VALIDATED` | `216` lines (`GameConfig`, `createConfig(testMode)`). Typechecked, linted, imported by `src/main.ts`, and unit-tested. |
| **TypeScript Build, Lint & Unit Test Toolchain** | `STATICALLY VALIDATED` | `package.json`, `tsconfig.json`, `eslint.config.mjs`, `esbuild` bundle pipeline, `scripts/copy-scripts.js`, and `test/*.test.ts` (`node --test`). |
| **Script Entry Point & Self-Test (`src/main.ts` -> `behavior_pack/scripts/main.js`)** | `STATICALLY VALIDATED` | Milestone 1 foundation bootstrap bundled via `esbuild`; preserves `/scriptevent roria_rpg:selftest`. **Runtime:** NOT TESTED in BDS. |
| **Gen 1–2 Static Data Pipeline (`scripts/generate-data.ts` -> `src/data/*.json`)** | `STATICALLY VALIDATED` | Generates & validates `251` species (`species.json`), Gen 1–2 `evolutions.json`, `abilities.json`, and `34` `balls.json` from PokéAPI DB + `item_texture.json`. Raw moves/encounters/trainers tables remain a documented source gap. |
| **Base 3D Creature Entity (`roria_rpg:creature` + 4 prototypes)** | `IN PROGRESS` | Passes `mw_check.py` (`json`, `identifiers`, `components`). `roria_creature` is a Milestone 0 cuboid placeholder; not yet driven by gameplay scripts. |
| **Tier-1 UI Icons, Balls & Particles (`resource_pack/`)** | `IN PROGRESS` | `34` ball PNGs + `item_texture.json`, `8` badges, `3` currencies, `6` pouches, `7` Ro-Powers, `4` mining/stamp icons, `2` pack icons, `5` particle JSONs exist (`generate_tier1_assets.py` uses relative paths). `behavior_pack/items/` not yet created. |
| **Audio Event Mapping (`sounds/sound_definitions.json`)** | `IN PROGRESS` | `12` logical sound events mapped to legal vanilla Bedrock sounds (Tier-1 placeholder). Zero custom `.ogg` BGM or creature cries. |

---

## 2. Parallel 3D Asset Pipeline (`D:\POKEMON_BEDROCK_PROJECT`)

| System / Component | Classification | Actual Evidence & Verification Notes |
|---|---|---|
| **PokéAPI Normalized Database (Gen 1–9)** | `STATICALLY VALIDATED` | `1,025` species, `1,351` varieties, `1,579` forms, `540` evolution chains in `BLOCK_01_POKEMON/DATABASE/*.json`; Stage A QA `15/15` PASS. |
| **Stage B Smooth 3D Prototypes (3 Families: 20 Varieties + 20 Shinies)** | `STATICALLY VALIDATED` | Charizard line + Mega X/Y (`B1 V003`), Eevee + 8 Eeveelutions + Meowth/Persian/Perrserker (`B2 V003`). `181/181` automated QA PASS. Not yet runtime-tested in Bedrock. |
| **Micro-Expression Tier (Option B: Lean 3-State)** | `OWNER APPROVED` | Approved in `DEC-012` (`2026-12-21`). |
| **Stage C Production Blueprint & Mass Production** | `PLANNED` | Gated on Stage B integration. |

---

## 3. Gameplay Systems Status (Milestone 2+ Scope)

| System Domain | RE Features Covered | Classification | Notes |
|---|---|---|---|
| **Creature Model, Stats, IVs/EVs, Shiny, Formulas** | `FEAT_009`–`FEAT_014` | `PLANNED` | Constants in `src/config.ts`; core logic not yet implemented. |
| **Battle Engine, Damage, AI, Statuses, EXP/EV, Blackout** | `FEAT_015`–`FEAT_020` | `PLANNED` | Deferred to gameplay milestone. |
| **Capture System (34 Balls & Critical Capture)** | `FEAT_026` | `PLANNED` | `balls.json` & RP textures exist; capture logic & BP items planned. |
| **Evolution & Breeding / Day Care / Hatching** | `FEAT_012`, `FEAT_027`, `FEAT_078` | `PLANNED` | Gen 1–2 evolution edges in `src/data/evolutions.json`; runtime logic planned. |
| **Persistence & Sharded Save Engine (`<= 32 KB` Dynamic Properties)** | `FEAT_068` | `PLANNED` | `maxDynamicPropertyBytes: 30_000` in `src/config.ts`. |
| **Inventory, PC Storage, Economy, Shops, Lotto, Ro-Powers** | `FEAT_028`–`FEAT_031`, `FEAT_039`–`FEAT_042` | `PLANNED` | Caps & Crystal prices in `src/config.ts`. |
| **World Zones, Encounters, Quests, NPCs, Trainers, Multiplayer, Minigames, UI/HUD** | `FEAT_002`–`FEAT_007`, `FEAT_021`–`FEAT_025`, `FEAT_032`–`FEAT_037`, `FEAT_043`–`FEAT_061` | `PLANNED` | Deferred to gameplay milestones. |
| **Admin Panels, Backdoors, Roblox-Only & Legacy Systems** | `FEAT_038`, `FEAT_041`, `FEAT_062`–`FEAT_077` | `OWNER APPROVED` *(Excluded)* | Excluded per `EXC-001`..`EXC-004`. |
