# Roria RPG — Verified Development Status

> **Parent Report:** [RORIA_RPG_RECOVERY_REPORT.md](./RORIA_RPG_RECOVERY_REPORT.md)
> **Audit Date:** 2026-12-16
> **Verification Rule:** No feature is classified as working merely because files or plans exist. Static validation ran `D:\ATLAS\mcporting\.agents\skills\minewright-checks\scripts\mw_check.py` (read-only) and Python JSON/path/manifest audits on `D:\ATLAS\mcporting\bedrock_addon\`.

### Status Legend
- **IMPLEMENTED AND VERIFIED** — Exists on disk and passed automated/static verification.
- **IMPLEMENTED BUT UNVERIFIED** — Exists on disk, but not yet compiled, wired, or runtime-tested.
- **PARTIALLY IMPLEMENTED** — Only stub/scaffold/subset exists; core logic or integration missing.
- **PLANNED ONLY** — Documented in `REVERSE_ENGINEERING/`, `ONE-PAGER.md`, or `implementation_plan.md`, with zero code on disk.
- **EXPLICITLY EXCLUDED** — Approved for removal/exclusion by project owner (see `RORIA_RPG_DECISION_REGISTER.md`).
- **UNKNOWN** — Cannot be verified from accessible sources.

---

## 1. Bedrock Add-On Infrastructure & Assets (`D:\ATLAS\mcporting\bedrock_addon`)

| System / Component | Classification | Actual Evidence & Verification Notes |
|---|---|---|
| **Reverse Engineering Blueprint (`REVERSE_ENGINEERING/`)** | `IMPLEMENTED AND VERIFIED` | `17` dirs, `78/78` features, `735/735` scripts audited (`00_EXECUTIVE_SUMMARY.md`). Level 5 Porting Ready. |
| **Design Docs (`docs/ONE-PAGER.md`, `docs/ASSET_MANIFEST_PLAN.md`)** | `IMPLEMENTED AND VERIFIED` | Both exist and align with confirmed owner decisions (minor doc discrepancy: states 31 balls vs 34 generated). |
| **Pack Manifests (`behavior_pack/manifest.json`, `resource_pack/manifest.json`)** | `IMPLEMENTED AND VERIFIED` | `format_version: 2`, `min_engine_version: [1, 26, 60]`, Stable `@minecraft/server 2.11.0` & `@minecraft/server-ui 2.3.0`, UUID cross-dependency valid. Passed `mw_check.py` (`manifest: pass`). |
| **Central Configuration (`src/config.ts`)** | `IMPLEMENTED BUT UNVERIFIED` | `216` lines, clean `GameConfig` & `createConfig(testMode)` covering currencies, caps, shiny odds, timers, ELO, mining, Crystal prices. **Unverified:** no `package.json`/`tsconfig.json`, never typechecked, never imported by `main.js`. |
| **TypeScript Build, Lint & Unit Test Toolchain** | `PLANNED ONLY` | `package.json`, `tsconfig.json`, `eslint.config.mjs`, `scripts/pack.py`, `test/*.test.ts` do **not** exist. `mw_check.py` skips `typescript`, `lint`, and `test`. |
| **Script Entry Point & Self-Test (`behavior_pack/scripts/main.js`)** | `PARTIALLY IMPLEMENTED` | Only a `7`-line Milestone 0 bootstrap stub listening for `/scriptevent roria_rpg:selftest` -> `[MWTEST] PASS milestone0_bootstrap`. No `src/main.ts`, no gameplay loop, never BDS-tested. |
| **Base 3D Creature Entity (`roria_rpg:creature`)** | `PARTIALLY IMPLEMENTED` | BP entity (`roria_creature.json`), RP client entity, render controller, `idle`/`walk` animations, `36` type skins (18 types x normal/shiny), and cuboid `.geo.json` pass `mw_check.py` (`json`, `identifiers`, `components`). **However:** cuboid placeholder only — superseded by owner's Stylized Smooth 3D mandate; not spawned or driven by any script. |
| **Tier-1 UI Icons, Balls & Particles (`resource_pack/`)** | `PARTIALLY IMPLEMENTED` | `34` ball PNGs + `item_texture.json`, `8` badges, `3` currencies, `6` pouches, `7` Ro-Powers, `4` mining/stamp icons, `2` pack icons, `5` particle JSONs exist and pass JSON checks. **Incomplete:** `behavior_pack/items/` does not exist (0 item definitions); `generate_tier1_assets.py` hardcodes stale `D:\Code\UjiCoba\mcporting` path. |
| **Audio Event Mapping (`sounds/sound_definitions.json`)** | `PARTIALLY IMPLEMENTED` | `12` logical sound events mapped to legal vanilla Bedrock sounds (Tier-1 placeholder). Zero custom `.ogg` BGM or creature cries exist. |

---

## 2. Parallel 3D Asset Pipeline (`D:\POKEMON_BEDROCK_PROJECT`)

| System / Component | Classification | Actual Evidence & Verification Notes |
|---|---|---|
| **PokéAPI Normalized Database (Gen 1–9)** | `IMPLEMENTED AND VERIFIED` | `1,025` species, `1,351` varieties, `1,579` forms, `540` evolution chains in `BLOCK_01_POKEMON/DATABASE/*.json`; Stage A QA `15/15` PASS. |
| **Stage B Smooth 3D Prototypes (3 Families: 20 Varieties + 20 Shinies)** | `IMPLEMENTED AND VERIFIED` *(Awaiting Owner Gate)* | Charizard line + Mega X/Y (`B1 V003`), Eevee + 8 Eeveelutions + Meowth/Persian/Perrserker (`B2 V003`). `181/181` automated QA PASS, `0` floating islands (BVH verified), packaged into `pokemon_block01_prototypes_rp.mcpack` (`5.93 MB`). **Not yet integrated into `D:\ATLAS\mcporting\bedrock_addon` or tested live in Bedrock.** |
| **5-State Molang Micro-Expression System (`V001`)** | `PARTIALLY IMPLEMENTED` | Prototyped and validated on Charmander & Eevee (+ shinies) with `0 MB` extra VRAM (`micro_expressions_prototype_review.md`). Pending owner tier selection (5-state vs 3-state vs static). |
| **Stage C Production Blueprint & Mass Production (`1,351` Varieties)** | `PLANNED ONLY` | `BLOCK_01_POKEMON/PRODUCTION_BLUEPRINT/` and `MASS_PRODUCTION/` are empty (`0` files), gated on Stage B approval. |

---

## 3. Gameplay Systems Status (Mapped to 78 RE Features & `implementation_plan.md`)

| System Domain | RE Features Covered | Classification | Verification Notes |
|---|---|---|---|
| **Static Game Data (`src/data/*.json`)** | `FEAT_008` (21 static tables) | `PLANNED ONLY` | `src/data/` does not exist; `convert_lua_data.py` does not exist; raw Roblox Lua snapshot missing from workspace. |
| **Creature Model, Stats, IVs/EVs, Shiny, Formulas** | `FEAT_009`, `FEAT_010`, `FEAT_011`, `FEAT_013`, `FEAT_014` | `PLANNED ONLY` | Constants defined in `src/config.ts`, but `src/core/creature.ts` & `formulas.ts` do not exist. |
| **Battle Engine, Damage, AI, Statuses, EXP/EV, Blackout** | `FEAT_015`–`FEAT_020` | `PLANNED ONLY` | `src/core/battleEngine.ts`, `damage.ts`, `battleEffects.ts`, `battleAi.ts` do not exist. |
| **Capture System (31/34 Balls & Critical Capture)** | `FEAT_026` | `PLANNED ONLY` | Only RP ball PNGs & `item_texture.json` exist; zero capture logic or BP items. |
| **Evolution (374 Rules) & Breeding / Day Care / Hatching** | `FEAT_012`, `FEAT_027`, `FEAT_078` | `PLANNED ONLY` | Egg cycle/timer constants in `src/config.ts`; zero logic in `src/core/`. |
| **Persistence & Sharded Save Engine (`<= 32 KB` Dynamic Properties)** | `FEAT_068` | `PLANNED ONLY` | `maxDynamicPropertyBytes: 30_000` in `src/config.ts`; zero codec or Dynamic Property store code. |
| **Inventory (5-Pouch Bag, 668 Items, 118 TMs) & PC Storage (`8->50` Boxes)** | `FEAT_028`–`FEAT_031` | `PLANNED ONLY` | Caps in `src/config.ts` + 6 pouch UI icons in RP; zero bag/PC logic. |
| **Economy (Pokédollars, BP, Crystals), 5 Shops, Fixed Lotto, Ro-Powers** | `FEAT_039`, `FEAT_040`, `FEAT_042` | `PLANNED ONLY` | Currency caps, Crystal prices, Ro-Power timers in `src/config.ts` + currency/Ro-Power icons in RP; zero shop/lotto/boost logic. |
| **World Zones, Encounters, Repel, Fishing, Honey/Weekly, Weather, Time** | `FEAT_002`–`FEAT_007`, `FEAT_021`–`FEAT_025`, `FEAT_054`–`FEAT_057` | `PLANNED ONLY` | Encounter/timer constants in `src/config.ts`; zero zone/encounter/step-tracker code. Map building explicitly postponed. |
| **Story Quests (`104+` Events), Side Quests, NPCs, Trainers (`217`), Badges (`8`)** | `FEAT_032`–`FEAT_037`, `FEAT_050` | `PLANNED ONLY` | 8 badge UI icons in RP; zero quest/trainer/Pokédex/Fly code. |
| **Multiplayer: Atomic Trade, 1v1/2v2 PvP, Spectate, ELO (`StandardPVPd`)** | `FEAT_043`–`FEAT_047` | `PLANNED ONLY` | ELO & PvP timer constants in `src/config.ts`; zero trade/PvP/ELO code. |
| **Minigames: Underwater Mining (`14x10`), PB Stamps (`832`), Gym Puzzles, RotomGBC** | `FEAT_058`–`FEAT_061` | `PLANNED ONLY` | Mining config in `src/config.ts` + 4 mining/stamp UI icons in RP; zero minigame logic. |
| **UI & HUD (`@minecraft/server-ui` Forms & `onScreenDisplay`)** | `FEAT_048`, `FEAT_049` | `PLANNED ONLY` | `src/adapters/forms/` and `src/adapters/hud.ts` do not exist. |
| **Admin Panels (`HD Admin`, `Workspace.AdminPanel`, `OwnerAdmin` UI), Backdoors (`GiveAurSArceus`, `/skip`), Roblox-Only (`RorianBraviary`, Robux, Webhooks, Honeypots), Legacy/Dead (`VoltorbFlip`, `ManaphyEvent`, `WearableBag`, 2015 CoreScripts, Backups)** | `FEAT_038`, `FEAT_041`, `FEAT_062`–`FEAT_067`, `FEAT_070`–`FEAT_075`, `FEAT_077` | `EXPLICITLY EXCLUDED` | Confirmed removed/excluded by owner (see `RORIA_RPG_DECISION_REGISTER.md` `EXC-001`..`EXC-004`). |
| **Roblox Live Cloud DataStores, External `require()` Internals, Sub-Place Universe Scope** | `GAP_001`–`GAP_006` | `UNKNOWN` | Restricted/external during static RE (`REVERSE_ENGINEERING/13_AUDIT/FINAL_GAP_ANALYSIS.md`). Not needed for Bedrock unless migrating live Roblox player saves. |
