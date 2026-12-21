# Roria RPG — Decision Register

> **Parent Report:** [RORIA_RPG_RECOVERY_REPORT.md](./RORIA_RPG_RECOVERY_REPORT.md)
> **Audit Date:** 2026-12-16
> **Rule:** Every decision below is strictly grounded in inspected artifacts. Confirmed decisions are separated from open/uncertain items. Do NOT reverse confirmed exclusions without explicit owner approval.

---

## 1. Confirmed Owner Decisions

| ID | Decision | Status | Evidence Source |
|---|---|---|---|
| **DEC-001** | **Target Platform & Stable APIs Only:** Minecraft Bedrock Edition (`min_engine_version: [1, 26, 60]`), Stable `@minecraft/server 2.11.0` & `@minecraft/server-ui 2.3.0`, **zero Beta APIs**, no Experiments toggle required. | `CONFIRMED` | `bedrock_addon/behavior_pack/manifest.json:8-37`; `bedrock_addon/docs/ONE-PAGER.md:4`; `brain/8194fcce/implementation_plan.md:5,105` |
| **DEC-002** | **Add-On Namespace = `roria_rpg`:** All identifiers, entity properties, commands, scriptevents, and texture keys use `roria_rpg`. | `CONFIRMED` | Antigravity `8194fcce` chunk 2 user reply (`"1 ya default"`); `bedrock_addon/src/config.ts:7`; `bedrock_addon/docs/ONE-PAGER.md:3` |
| **DEC-003** | **Assets Before Gameplay Code Porting (Milestone 0 First):** Author legal Bedrock assets before porting runtime gameplay code; zero unauthorized Roblox asset extraction. | `CONFIRMED` | Antigravity `8194fcce` chunk 2 user prompt (`"1 kau bilang ada aset kan, nah nanti di rencana sebelum porting ke mc, saya bakal suruh kamu bikin assetsnya"`); `brain/8194fcce/implementation_plan.md:19,77` |
| **DEC-004** | **3-Currency Economy (`Crystals` Replaces All Robux Monetization):** Convert all Roblox GamePasses (8), DevProducts (16), Ro-Powers, MoreBoxes, Hoverboards, UMV Batteries, PB Stamp Spins, Extra Starters, and Master Balls into a 3rd in-game currency (`Crystals`, separate from `Pokédollars` and `BP`), earned through gameplay milestones. | `CONFIRMED` | Antigravity `8194fcce` chunk 2 user prompt (`"4. konversi monetisasi akan menggunakan currency khusus tertentu tapi in game currency"`) + `"1 ya default"`; `bedrock_addon/src/config.ts:13-21,100-117,195-212`; `ONE-PAGER.md:13,26` |
| **DEC-005** | **Fix All 25+ Verified Roblox Bugs & Exploits (No Bug Parity):** Close all audited exploits/bugs (`giveTicketItems`, `getPartyPokeBalls` remote heal, Ro-Powers all-7 bug, non-atomic Trade dupe, `untradable`/5s client-only check, `choicelock`, `AIChooseMove`, Hidden Power 0-index, `tryRun`, `awardQueuedExp`, `tryCapture`, `PC_HasSpace` 50-loop, `PCService:close` healthy check, Repel double-halving, 6-bit PP overflow, NaN validation, EV Reset stat recalc, `TessAfterGym` save). | `CONFIRMED` | Antigravity `8194fcce` chunk 2 user prompt (`"2 kau bilang ada bug dan eksploitasi maka dari itu hapus..."`); `implementation_plan.md:22`; `ONE-PAGER.md:27` |
| **DEC-006** | **Pure-Core TypeScript + Thin Bedrock Adapter Architecture:** All gameplay logic in `src/core/` with zero `@minecraft/*` imports (100% testable via `node --test`); thin `@minecraft/server` & `@minecraft/server-ui` adapter in `src/adapters/`; sharded Dynamic Properties (`<= 30,000` B/key). | `CONFIRMED` | `implementation_plan.md:10,38-67`; `ONE-PAGER.md:23,32`; `src/config.ts:143` |
| **DEC-007** | **Multi-Place Consolidated Into Single Bedrock World:** Unify Roblox `Adventure`, `Battle Colosseum`, and `Trade Resort` into coordinate/zone regions within one Bedrock world. | `CONFIRMED` | `implementation_plan.md:24`; `REVERSE_ENGINEERING/14_BEDROCK_PORTABILITY/BEDROCK_PORTABILITY_REPORT.md:45` |
| **DEC-008** | **UI Native to Bedrock:** Use `@minecraft/server-ui` (`ActionFormData`/`ModalFormData`/`MessageFormData`) + stable `onScreenDisplay` (`title`/`actionbar`) for cross-platform Desktop/Mobile/Console compatibility. | `CONFIRMED` | `implementation_plan.md:11,168-169`; `ONE-PAGER.md:10,26` |
| **DEC-009** | **Visual Direction — Stylized Smooth 3D (Loomian Legacy-Inspired, Zero Cuboid Final Models):** Smooth organic silhouettes, Blender 5.3.0 primary modeling/rigging/animation, Blockbench only for Bedrock compatibility/export, Balanced storage scenario, Drive D (`D:\POKEMON_BEDROCK_PROJECT\`) storage policy, strict version preservation (`V001..V003`, never overwrite approved). | `CONFIRMED` | Antigravity `fe7fc4f9` chunks 1–3 user prompts (`"VISUAL DIRECTION — STYLIZED SMOOTH 3D"`, `"1. ya skenaruo balanced"`, `"3. do the fast and minmal storage"`); `D:\POKEMON_BEDROCK_PROJECT\PROJECT_CONFIG\project_rules.md`; `D:\ATLAS\PROJECT\asset_standards.md:3-10` |
| **DEC-010** | **Species-Faithful Flat Graphic Pokémon Eyes & Seamless High-Res Face UV (`B2 V003`):** Replace generic realistic/anime human-sclera eyes with 5 official Pokémon eye archetypes (`solid_black_crescent`, `mystic_pupilless`, `charmander_classic`, `fierce_dragon`, `cat_slit`) on a dedicated `~220x220` seamless face UV island inside `512x512` PNGs, with zero floating body parts (BVH verified). | `CONFIRMED` | Antigravity `fe7fc4f9` chunk 3 user feedback (`"some body parts are not attached..."`, `"The face is extremely bad..."`, `"the eyes are ugly and too realistic..."`); `D:\POKEMON_BEDROCK_PROJECT\BLOCK_01_POKEMON\REPORTS\REVISION_LOG.md:15-87` |
| **DEC-011** | **No Roblox Analysis / Asset Extraction Inside BLOCK 01 Asset Pipeline:** BLOCK 01 strictly uses PokéAPI + official visual references; never opens Roblox Studio or extracts Roblox assets. | `CONFIRMED` | `D:\POKEMON_BEDROCK_PROJECT\PROJECT_CONFIG\project_rules.md:5-9` |

---

## 2. Explicitly Excluded Features (Do NOT Port or Re-Introduce)

| ID | Excluded System / Feature | Reason | Evidence Source |
|---|---|---|---|
| **EXC-001** | **All Admin Panels (`HD Admin`, `Workspace.AdminPanel`, `OwnerAdmin` UI panels)** | Security/exploit cleanup; owner explicitly chose `"2 ya hapus semua"` (keep ONLY `/scriptevent roria_rpg:selftest` for automated QA). | Antigravity `8194fcce` chunk 2 (`"2 kau bilang ada bug dan eksploitasi maka dari itu hapus termasuk HD Admin, admin panel dan lain lain"`, `"2 ya hapus semua"`); `ONE-PAGER.md:15`; `implementation_plan.md:21,33` |
| **EXC-002** | **Cheat Backdoors & Owner Shortcuts (`GiveAurSArceus`, `/skip`, `/skipintro`)** | Unauthenticated backdoor (`cheatSpeed=999`) and hardcoded owner shortcuts. | `ONE-PAGER.md:15`; `implementation_plan.md:21`; `REVERSE_ENGINEERING/14_BEDROCK_PORTABILITY/BEDROCK_PORTABILITY_REPORT.md:17,52` |
| **EXC-003** | **Roblox-Only Platform Systems (`RorianBraviary`, `MarketplaceService` Robux, Roblox `BadgeService`, `ShutdownWarning`, 2 hardcoded Discord webhooks, 30 honeypot remotes, RC4 anti-tamper)** | Platform-specific, opaque external `require()`, or obsolete under Bedrock server-authoritative Script API. | `ONE-PAGER.md:16`; `implementation_plan.md:21`; `BEDROCK_PORTABILITY_REPORT.md:24,51-52` |
| **EXC-004** | **Dead/Retired/Broken Legacy Systems (`Stuff.{PlayerList,PlayerChat,BubbleChat}` 2015 CoreScripts, `VoltorbFlip`, `ManaphyEvent`, `WearableBag`, `OwnerAdmin_Backups`, `_LEGACY_MAP_BACKUP`)** | Verified unused, broken, or archival backups in Phase 13 audit. | `implementation_plan.md:21`; `REVERSE_ENGINEERING/13_AUDIT/LEGACY_SYSTEM_AUDIT.md:24-41` |
| **EXC-005** | **Minecraft-Style Cuboid Pokémon Models as Final Assets** | Explicitly prohibited by owner's Stylized Smooth 3D visual direction (Milestone 0 `roria_creature.geo.json` is strictly a temporary placeholder). | Antigravity `fe7fc4f9` chunk 1; `D:\POKEMON_BEDROCK_PROJECT\PROJECT_CONFIG\project_rules.md:14-18`; `D:\ATLAS\PROJECT\asset_standards.md:9` |

---

## 3. Postponed / Deferred Features

| ID | Postponed Feature | Current Plan / Condition to Resume | Evidence Source |
|---|---|---|---|
| **POS-001** | **World Map Building (Mitis Town / Roria Regions / Interiors)** | Deferred; gameplay encounters/triggers bind to data-driven zone definitions in `src/config.ts`. | `ONE-PAGER.md:17`; `implementation_plan.md:11`; `BEDROCK_PORTABILITY_REPORT.md:44` |
| **POS-002** | **Tier-2 Custom Audio (`.ogg` BGM & Per-Species Cries)** | Deferred to post-MVP expansion; `sound_definitions.json` maps 12 events to legal vanilla Bedrock sounds as placeholders. | `bedrock_addon/docs/ASSET_MANIFEST_PLAN.md:20,24-25` |
| **POS-003** | **Tier-3 World Props & Vehicles (Hoverboard 3D model, UMV Submarine model, NPC skins, PB Stamps particle atlases)** | Deferred until Map Phase. | `bedrock_addon/docs/ASSET_MANIFEST_PLAN.md:28-31` |
| **POS-004** | **Custom JSON UI (`hud_screen.json`)** | Optional enhancement deferred due to Ore UI migration risk; baseline uses stable `@minecraft/server-ui` + `onScreenDisplay`. | `BEDROCK_PORTABILITY_REPORT.md:41`; Antigravity `8194fcce` chunk 2 agent summary |

---

## 4. Rejected Approaches

| ID | Rejected Approach | Why Rejected / Replaced By | Evidence Source |
|---|---|---|---|
| **REJ-001** | **Porting Roblox `getfenv(fn).self` Lua BattleEngine patterns** | Unsupported/unsafe in TypeScript; replaced by explicit `BattleContext` parameter passing. | `implementation_plan.md:136`; `BEDROCK_PORTABILITY_REPORT.md:28-29` |
| **REJ-002** | **Storing Creature State on Spawned World Entities** | Vulnerable to Bedrock unloaded-chunk entity mutation failure; replaced by Dynamic Property / RAM authoritative state + disposable entity projection. | `ONE-PAGER.md:24`; `BEDROCK_PORTABILITY_REPORT.md:46` |
| **REJ-003** | **Balloon-Seam / Heavy Laplacian Smooth (`V001`/`V002`) & Generic Anime Human-Sclera Eyes (`B2 V002`)** | Caused floating body parts and uncanny eyes; rejected by owner and replaced by `V003` continuous voxel-welded topology + BVH zero-floating verification + 5 species-faithful eye archetypes. | `D:\POKEMON_BEDROCK_PROJECT\BLOCK_01_POKEMON\REPORTS\REVISION_LOG.md:7-87` |

---

## 5. Open / Uncertain Decisions (Awaiting Explicit Owner Approval)

| ID | Open Question | Options / Conflict Observed | Evidence Source |
|---|---|---|---|
| **OPEN-001** | **Stage B Completion Gate & Micro-Expression Tier (`BLOCK 01`)** | Approve Stage B prototypes (`20` varieties + `20` shinies) -> unlock Stage C `PRODUCTION_BLUEPRINT/`, AND choose Micro-Expression tier: **Option A** (Full 5-state, `~1.55 GB` for 1,351 varieties, `0 MB` extra VRAM), **Option B** (Lean 3-state, `~1.00 GB`), or **Option C** (Static 1-state, `~0.45 GB`). Also decide whether to backport `B2 V003` eyes + 4x Face UV to the 7 `B1` hero models first. | `D:\POKEMON_BEDROCK_PROJECT\LOGS\checkpoint_latest.json`; `brain/fe7fc4f9/stage_b_complete_review.md:65-69`; `brain/fe7fc4f9/micro_expressions_prototype_review.md:38-52` |
| **OPEN-002** | **Pokédex Generation Scope Mismatch (Gen 1–7 vs Gen 1–9)** | `ONE-PAGER.md` & `REVERSE_ENGINEERING` specify Gen 1–7 (`802` species / `950` entries), while `D:\POKEMON_BEDROCK_PROJECT` database covers Gen 1–9 (`1,025` species / `1,351` varieties). Owner must confirm final target scope for Roria RPG v1. | `ONE-PAGER.md:13` vs `D:\POKEMON_BEDROCK_PROJECT\PROJECT_OVERVIEW.md:23-24` |
| **OPEN-003** | **Data Source for Milestone 1 `src/data/*.json`** | Raw extracted Roblox Lua snapshot is not present in `D:\ATLAS\mcporting`. Decide whether to (a) re-export the 21 Lua tables from Roblox Studio, or (b) synthesize `src/data/*.json` from PokéAPI (`D:\POKEMON_BEDROCK_PROJECT\BLOCK_01_POKEMON\DATABASE\`) + `REVERSE_ENGINEERING\06_DATABASE\`. | Missing snapshot verified via disk scan; `implementation_plan.md:110-121` |
| **OPEN-004** | **Capture Ball Count (31 vs 34)** | Docs say `31` balls, but `generate_tier1_assets.py` & `item_texture.json` generated `34` balls (16 standard + 18 Type Balls). Confirm whether all 34 remain in scope. | `ONE-PAGER.md:13` vs `bedrock_addon/resource_pack/textures/item_texture.json` |
| **OPEN-005** | **Workspace Consolidation & Git Strategy** | `D:\ATLAS\mcporting` is untracked in `D:\ATLAS\.git`, `D:\Code\UjiCoba\mcporting` is an unlinked duplicate, and `D:\POKEMON_BEDROCK_PROJECT` is outside `D:\ATLAS`. Confirm canonical repo/folder layout before Milestone 1 begins. | `git status`; disk comparison; `D:\POKEMON_BEDROCK_PROJECT\PROJECT_CONFIG\project_rules.md:20-23` |
