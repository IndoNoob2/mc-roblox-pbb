# Roria RPG — Project Recovery Report

> **Document Role:** Master Recovery Entry Point (ATLAS-BRAIN / ATLAS-WORKER / ATLAS-REVIEW / Antigravity)
> **Audit Date:** 2026-12-16
> **Mode:** Read-Only Forensic Recovery (zero edits to game source code, assets, or git history)
> **Related Recovery Documents:**
> - [RORIA_RPG_SYSTEM_MAP.md](./RORIA_RPG_SYSTEM_MAP.md) — Technical architecture, module boundaries, and system dependency map
> - [RORIA_RPG_DECISION_REGISTER.md](./RORIA_RPG_DECISION_REGISTER.md) — Confirmed owner decisions, exclusions, postponements, and open gates
> - [RORIA_RPG_DEVELOPMENT_STATUS.md](./RORIA_RPG_DEVELOPMENT_STATUS.md) — Verified implementation status matrix and broken integration audit

---

## 1. Executive Project Summary

**Roria RPG** (`namespace: roria_rpg`) is an in-progress **Minecraft Bedrock Edition** creature-collector RPG reconstructed from a Roblox *Pokémon Brick Bronze (PBB) Overhaul* place (`Pengujian Beta`, `placeId: 96084932696793`, `universeId: 10781386555`, `v12.11`).

**Critical Recovery Finding:** Roria RPG is **NOT** a mid-gameplay codebase yet. Actual implementation stopped at the end of **Milestone 0 (Tier-1 procedural placeholder assets + manifest/config bootstrap)** in `D:\ATLAS\mcporting\bedrock_addon`, while visual creature production forked into a parallel **BLOCK 01 Stylized Smooth 3D Pokémon Asset Pipeline** at `D:\POKEMON_BEDROCK_PROJECT` that paused at the **Stage B Completion Gate (`AWAITING_APPROVAL`)** on `2026-12-14 22:56 UTC+8`. No gameplay TypeScript engine (`src/core/*`, `src/adapters/*`, `src/data/*`), no Node/TS build toolchain (`package.json`, `tsconfig.json`), and no automated gameplay tests exist yet.

| Artifact / Workspace | Location | Verified State |
|---|---|---|
| Reverse Engineering Blueprint | `D:\ATLAS\mcporting\REVERSE_ENGINEERING\` | Complete (`17` dirs, `78` features, `735` scripts audited, Level 5 Porting Ready) |
| Bedrock Add-On (Milestone 0) | `D:\ATLAS\mcporting\bedrock_addon\` | Bootstrap stub only (`7`-line `main.js`, `src/config.ts`, `1` cuboid entity, `34` ball PNGs, `36` type skins, `28` UI PNGs, `5` particles, `12` vanilla sound mappings). `D:\ATLAS\mcporting\.agents\skills\minewright-checks\scripts\mw_check.py`: 4 pass, 0 fail, 4 skip (`no package.json`) |
| Original Antigravity Workspace | `D:\Code\UjiCoba\mcporting\` | Byte/size-identical mirror of `D:\ATLAS\mcporting\` (`0` differing files) |
| BLOCK 01 Smooth 3D Asset Pipeline | `D:\POKEMON_BEDROCK_PROJECT\` | Active parallel workspace paused at Stage B Completion Gate (`20` varieties + `20` shinies, `181/181` QA PASS, `pokemon_block01_prototypes_rp.mcpack` 5.93 MB, 5-state Molang micro-expressions on Charmander & Eevee) |
| ATLAS Studio Infrastructure | `D:\ATLAS\` (`PROJECT/`, `KNOWLEDGE/`, `SYSTEMS/`, `QA/`, `CHANGELOG/`) | Phases 1–3 complete (`12` git commits `1a8168a`..`2a70ac1`); `mcporting/` is **untracked** (`?? mcporting/`) |

---

## 2. Recovery Sources Audited & Availability Ledger

### 2.1 Accessible Sources (Inspected)
1. **Actual Workspace:** `D:\ATLAS\mcporting\` (`350` files: `.agents/`, `REVERSE_ENGINEERING/`, `bedrock_addon/`). Verified identical to `D:\Code\UjiCoba\mcporting\`.
2. **ATLAS Documentation:** `D:\ATLAS\PROJECT\` (`vision.md`, `architecture.md`, `roadmap.md`, `agent_rules.md`, `coding_standards.md`, `asset_standards.md`), `D:\ATLAS\CHANGELOG\CHANGELOG.md`, `D:\ATLAS\KNOWLEDGE\`, `D:\ATLAS\QA\`, `D:\ATLAS\TASKS\` (all three subdirs empty), `D:\ATLAS\AGENTS\` (empty), `D:\ATLAS\ASSETS\` (empty subdirs).
3. **Reverse Engineering Package:** `D:\ATLAS\mcporting\REVERSE_ENGINEERING\` (`00_EXECUTIVE_SUMMARY.md`, `05_SYSTEM_ARCHITECTURE/`, `13_AUDIT/`, `14_BEDROCK_PORTABILITY/`, `16_PROGRESS/`).
4. **Antigravity Artifacts & Conversation DB:**
   - `C:\Users\acer nitro 5\.gemini\antigravity\conversation_summaries.db` (`54` conversations total; `9` directly on `D:\Code\UjiCoba\mcporting` on `2026-12-14`, plus prior `D:\Code\UjiCoba\roblox` sessions Dec 4–13).
   - `C:\Users\acer nitro 5\.gemini\antigravity\brain\8194fcce-a768-42f0-9516-eb4f38c4678e\implementation_plan.md` (Bedrock porting plan & owner decisions).
   - `C:\Users\acer nitro 5\.gemini\antigravity\brain\fe7fc4f9-48fd-4d3d-affd-34d5ba579826\` (`stage_b_complete_review.md`, `micro_expressions_prototype_review.md`, `v001..v003_prototype_review.md`).
5. **Parallel Asset Pipeline Workspace:** `D:\POKEMON_BEDROCK_PROJECT\` (`PROJECT_OVERVIEW.md`, `PROGRESS.md`, `LOGS/checkpoint_latest.json`, `PROJECT_CONFIG/project_rules.md`, `pipeline_config.json`, `BLOCK_01_POKEMON/REPORTS/REVISION_LOG.md`, `NEXT_STEPS.md`).
6. **Git History:** `D:\ATLAS\.git` (`12` commits from `2026-12-15`, all ATLAS infrastructure).

### 2.2 Unavailable, Missing, or Inaccessible Sources (Disclosed Explicitly)
| Source | Status | Impact |
|---|---|---|
| Dedicated Git history for `mcporting` / `bedrock_addon` | **DOES NOT EXIST** (no `.git` inside `D:\ATLAS\mcporting`, `D:\Code\UjiCoba\mcporting`, or `D:\POKEMON_BEDROCK_PROJECT`) | Fine-grained file edit history relies on Antigravity DB + `REVISION_LOG.md` rather than git commits. |
| Raw extracted Roblox Lua/Zstd snapshot (`735` scripts / `21` `BattleData` & `Data` Lua tables) | **NOT PRESENT** in `D:\ATLAS\mcporting` or `D:\Code\UjiCoba\mcporting` (`0` `.lua`/`.luau`/`.zst`/`.rbxl` files) | Blocks Milestone 1's planned `scripts/convert_lua_data.py` unless the snapshot is re-extracted or replaced with PokéAPI/structured JSON sources. |
| 6 parallel RE subagent conversation bodies (`cdad5f4e`, `43a46095`, `45dd6eb1`, `64266688`, `544620ad`, `236112ad`) | **0 FTS chunks in DB** | Low impact — their outputs were archived into `REVERSE_ENGINEERING/03_SCRIPT_ANALYSIS/SCRIPT_ANALYSIS/01..06`. |
| Roblox Studio live place (`96084932696793`), Cloud DataStores (`403 Forbidden`), external `require(3239236979)` & `require(512475604)` | **EXTERNAL / INACCESSIBLE** (also prohibited by `D:\POKEMON_BEDROCK_PROJECT\PROJECT_CONFIG\project_rules.md` for asset work) | None for excluded systems; low for gameplay (RE docs are Level 5 complete). |
| ATLAS task records in `D:\ATLAS\TASKS\{active,completed,failed}` | **EMPTY** (`0` files) | No Roria RPG tasks have been scheduled in ATLAS yet. |

---

## 3. Reconstructed Development Timeline (Evidence-Backed)

1. **2026-12-03 to 2026-12-13 (Pre-Port Roblox Phase — `D:\Code\UjiCoba\roblox`):**
   - Owner worked in Antigravity on the Roblox game (Mitis Town rework, UI/Figma, animation/audio analysis, Blockbench Mitis Town guide). *Evidence: `conversation_summaries.db` rows `60d09c43`..`6517b17c`.*
2. **2026-12-14 18:02 UTC+8 (`d8d47c74`):**
   - Owner initialized `D:\Code\UjiCoba\mcporting` and installed AI Engineering Toolkit skills (`morluto/rea`, `ponytail`, `antigravity-skills`, `roblox-expert`, `minecraft-creator-tools`, `minewright`) into `.agents/skills/`.
3. **2026-12-14 18:15–18:56 UTC+8 (`8194fcce` + 6 subagents `cdad5f4e`..`236112ad`):**
   - Completed 100% static read-only Reverse Engineering of Roblox place `Pengujian Beta` (`259,214` instances, `735` scripts, `145,340` lines, `78` features, `5,172` external asset IDs). Output archived to `REVERSE_ENGINEERING/`.
4. **2026-12-14 ~19:00–19:22 UTC+8 (`8194fcce`):**
   - Owner ran `/plan` and issued binding scope decisions: build assets before porting MC code, remove all admin panels/exploits/bugs (`HD Admin`, `AdminPanel`, `OwnerAdmin`, backdoors), convert Robux monetization into an in-game 3rd currency (`Crystals`), keep `roria_rpg` namespace.
   - Antigravity executed **Milestone 0** in `bedrock_addon/`: created `docs/ONE-PAGER.md`, `docs/ASSET_MANIFEST_PLAN.md`, `behavior_pack/` + `resource_pack/` manifests, `src/config.ts`, `behavior_pack/scripts/main.js` (7-line bootstrap stub), and ran `scripts/generate_tier1_assets.py` (generating cuboid placeholder creature + 34 ball PNGs + 28 UI PNGs + 5 particles + 12 vanilla sound definitions).
5. **2026-12-14 ~20:00–22:56 UTC+8 (`fe7fc4f9` — `D:\POKEMON_BEDROCK_PROJECT`):**
   - Owner launched **BLOCK 01 — Complete Pokémon Asset System** with strict **Stylized Smooth 3D (Loomian Legacy-inspired, zero cuboid models)** quality standards and PokéAPI metadata (`1,025` species / `1,351` varieties, Gen 1–9).
   - Completed Stage A (`15/15` QA), Storage Optimization Phase A (`99.15 MB -> 20.18 MB`), and Stage B prototypes across 3 evolution families (`20` varieties + `20` shinies) through multiple owner-directed revisions (`V001` -> `V002` style overhaul -> `V003` zero-floating attachment -> `B2 V001` -> `B2 V002` seamless face UV -> `B2 V003` 5 official Pokémon eye archetypes) plus `MICRO_EXPRESSIONS_V001` (5-state Molang auto-blink/state controller on Charmander & Eevee).
   - **INTERRUPTION POINT:** Paused at `2026-12-14T22:56:38+08:00` (`LOGS/checkpoint_latest.json`: `status: AWAITING_APPROVAL`) waiting for owner decision on Stage B Gate & Micro-Expression tier (Option A 5-state vs Option B 3-state vs Option C static).
6. **2026-12-15 (`D:\ATLAS`):**
   - Owner established Project ATLAS infrastructure (Phases 1–3: Foundation, Core Workflow, Git Manager, QA system; commits `1a8168a`..`2a70ac1`) and copied `mcporting` into `D:\ATLAS\mcporting\` at `2026-12-15 23:36` (untracked in Git).

---

## 4. Unresolved Issues, Discrepancies & Technical Risks

1. **Workspace & Asset Pipeline Split (`CRITICAL`):** `D:\ATLAS\mcporting\bedrock_addon` uses a Milestone 0 cuboid placeholder (`roria_creature.geo.json`) and targets Gen 1–7 (`802` species), while `D:\POKEMON_BEDROCK_PROJECT` produces Stylized Smooth 3D models (`20` varieties packaged in `.mcpack`, Gen 1–9 `1,025` species) and is completely unlinked from `D:\ATLAS`.
2. **Missing Raw Data Source for Milestone 1 (`HIGH`):** `implementation_plan.md` relies on `convert_lua_data.py` reading the extracted Roblox Lua snapshot to build `src/data/*.json` (moves, abilities, items, trainers, encounters, evolutions), but the raw Lua snapshot is **not** in `D:\ATLAS\mcporting` or `D:\Code\UjiCoba\mcporting`.
3. **Hardcoded Stale Paths (`MEDIUM`):** `bedrock_addon/scripts/generate_tier1_assets.py:10` hardcodes `ROOT = Path(r"d:\Code\UjiCoba\mcporting\bedrock_addon")`; multiple Markdown docs contain `file:///d:/Code/UjiCoba/mcporting/...` links.
4. **Capture Ball Count Mismatch & Missing BP Items (`MEDIUM`):** `ONE-PAGER.md`, `ASSET_MANIFEST_PLAN.md`, and `generate_tier1_assets.py:35` state **"31 balls"**, but `BALL_PALETTES`, `textures/items/balls/`, and `item_texture.json` actually contain **34 balls** (16 standard + 18 Type Balls). None have `behavior_pack/items/*.json` definitions yet.
5. **No Build/Test Toolchain or Git Tracking (`MEDIUM`):** `bedrock_addon/` has no `package.json`, `tsconfig.json`, `eslint.config.mjs`, `esbuild` pipeline, or `test/`. `src/config.ts` is uncompiled and unused by `behavior_pack/scripts/main.js`. `D:\ATLAS\mcporting/` is untracked in Git.
6. **Unapproved Gates (`BLOCKING`):** Stage B Completion Gate + Micro-Expression tier (`5-state` vs `3-state` vs `1-state`) + Gen 1–7 vs Gen 1–9 scope decision remain pending owner approval.

---

## 5. Cross-Agent Operational Context

- **ATLAS-BRAIN (Orchestrator/Architect):** Use `RORIA_RPG_DECISION_REGISTER.md` as the binding constraint ledger. Never re-introduce excluded admin panels, Roblox backdoors, or Beta APIs. Resolve open owner gates (Section 4 of Decision Register) before scheduling Milestone 1 or Stage C tasks.
- **ATLAS-WORKER (OpenCode / Implementation):** Target `D:\ATLAS\mcporting\bedrock_addon\`. Follow `PROJECT/coding_standards.md` and `bedrock_addon/docs/ONE-PAGER.md`: Stable Script API only (`@minecraft/server 2.11.0`, `@minecraft/server-ui 2.3.0`, `min_engine_version [1, 26, 60]`), Pure-Core TypeScript in `src/core/` (zero `@minecraft/*` imports) + thin adapters in `src/adapters/`, single `system.runInterval`, sharded dynamic properties (`<= 30,000` bytes headroom). Fix all 25+ documented Roblox bugs/exploits by design.
- **ATLAS-REVIEW (QA / Review):** Validate against `mw_check.py`, `SYSTEMS/QA/scripts/Invoke-AtlasValidation.ps1`, `npm test` (once created), and `RORIA_RPG_DEVELOPMENT_STATUS.md`. Never mark a feature `IMPLEMENTED AND VERIFIED` solely because JSON/PNG/doc files exist; verify runtime wiring, BP/RP parity, and automated test passage.
- **Antigravity (Visual / Asset Development):** Resume visual 3D creature work from `D:\POKEMON_BEDROCK_PROJECT\LOGS\checkpoint_latest.json` and `BLOCK_01_POKEMON\REPORTS\REVISION_LOG.md` ONLY after owner approves Stage B Gate. Honor `PROJECT/asset_standards.md` and `PROJECT_CONFIG/project_rules.md` (Stylized Smooth 3D, zero cuboid final models, species-faithful flat graphic eye archetypes, never overwrite `V001..V003` or `APPROVED/`).

---

## 6. Recommended Continuation Sequence (Awaiting Owner Approval)

> **STOP RULE:** Do NOT begin implementation until the project owner explicitly approves the decisions below.

1. **Gate 0 — Owner Scope & Gate Approvals:**
   - Approve/decide Stage B Completion Gate & Micro-Expression tier (Option A 5-state / Option B 3-state / Option C static) in `D:\POKEMON_BEDROCK_PROJECT`.
   - Confirm Pokédex target scope: Gen 1–7 (`802` species from `Pengujian Beta` RE) vs Gen 1–9 (`1,025` species from PokéAPI in `BLOCK_01_POKEMON`).
   - Confirm data source strategy for Milestone 1 `src/data/*.json` (re-export Lua tables vs PokéAPI + RE `FORMULA_REFERENCE.md` / `GAME_DATA_CATALOG.md`).
   - Confirm whether to bring `D:\ATLAS\mcporting` under Git tracking and how `D:\POKEMON_BEDROCK_PROJECT` links into `D:\ATLAS\ASSETS`.
2. **Milestone 1 — Foundation & Data Pipeline (`bedrock_addon`):** Add `package.json`, `tsconfig.json`, `eslint.config.mjs`, `esbuild` build + `node --test`, fix `generate_tier1_assets.py` path & 31-vs-34 ball discrepancy, build validated `src/data/*.json`.
3. **Milestone 2 — Pure-Core Engine (`src/core/`):** Implement and unit-test `formulas.ts`, `creature.ts`, `persistenceCodec.ts` (sharded `<= 30 KB`), `evolution.ts`, `breeding.ts`, and `battleEngine.ts` + all 25+ exploit regression tests.
4. **Milestone 3 — Economy, Storage, Multiplayer & Minigames (`src/core/`):** Implement 3-currency economy (`Pokédollars`, `BP`, `Crystals`), Bag/Shops/Fixed Lotto/Ro-Powers, 50-box PC, atomic Trade, PvP/ELO, Mining, Stamps, and Quests.
5. **Milestone 4 — Bedrock Adapter, UI & Asset Integration (`src/adapters/` + `resource_pack/`):** Wire `src/main.ts`, `@minecraft/server-ui` forms, `onScreenDisplay` HUD, `/scriptevent roria_rpg:selftest`, and replace cuboid `roria_creature.geo.json` with approved BLOCK 01 Smooth 3D assets.
