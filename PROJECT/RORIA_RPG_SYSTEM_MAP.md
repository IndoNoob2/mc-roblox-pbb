# Roria RPG — System Architecture & Dependency Map

> **Parent Report:** [RORIA_RPG_RECOVERY_REPORT.md](./RORIA_RPG_RECOVERY_REPORT.md)
> **Audit Date:** 2026-12-16 | **Evidence Base:** `D:\ATLAS\mcporting\bedrock_addon\`, `D:\ATLAS\mcporting\REVERSE_ENGINEERING\`, `D:\POKEMON_BEDROCK_PROJECT\`, `brain\8194fcce\implementation_plan.md`

---

## 1. Current Actual Architecture (On Disk Today)

Only **Milestone 0 bootstrap scaffolding** exists in `D:\ATLAS\mcporting\bedrock_addon\`, alongside a **separate, unlinked** 3D asset pipeline in `D:\POKEMON_BEDROCK_PROJECT\`.

```mermaid
flowchart TB
    subgraph ATLAS_MC["D:\\ATLAS\\mcporting\\bedrock_addon (ACTUAL ON DISK)"]
        BP_M["behavior_pack/manifest.json\n(@minecraft/server 2.11.0, server-ui 2.3.0)"]
        BP_JS["behavior_pack/scripts/main.js\n(7-line selftest stub ONLY)"]
        BP_ENT["behavior_pack/entities/roria_creature.json\n(roria_rpg:creature, type_index 0..17, is_shiny)"]
        RP_M["resource_pack/manifest.json"]
        RP_ENT["resource_pack/entity/roria_creature.entity.json\n+ render_controllers + animations + cuboid .geo.json"]
        RP_TEX["resource_pack/textures/\n36 creature skins, 34 balls, 28 UI icons, item_texture.json"]
        RP_FX["resource_pack/particles/ (5) + sounds/sound_definitions.json (12 vanilla)"]
        SRC_CFG["src/config.ts (216 lines — UNCOMPILED, DISCONNECTED)"]
        GEN_PY["scripts/generate_tier1_assets.py\n(hardcoded to D:\\Code\\UjiCoba\\mcporting!)"]
    end

    subgraph BLK01["D:\\POKEMON_BEDROCK_PROJECT (UNLINKED PARALLEL PIPELINE)"]
        POKE_DB["BLOCK_01_POKEMON/DATABASE/*.json\n(PokéAPI Gen 1-9: 1,025 species / 1,351 varieties)"]
        BLENDER["SHARED_TOOLS/BLENDER/*.py + PROTOTYPES/\n(Smooth 3D V001-V003 + Micro-Expressions V001)"]
        MCPACK["CONVERTED_ASSETS/pokemon_block01_prototypes_rp.mcpack\n(20 varieties + 20 shinies, 5.93 MB, 181/181 QA)"]
    end

    BP_M <-->|"UUID linked"| RP_M
    BP_M --> BP_JS
    BP_ENT -.->|"identifier + 2 synced properties"| RP_ENT
    RP_ENT --> RP_TEX
    GEN_PY -.->|"generates (wrong ROOT path)"| RP_TEX
    SRC_CFG -.->|"NOT imported / NOT built"| BP_JS
    MCPACK -.->|"NOT integrated into bedrock_addon"| RP_M
```

### Verified Broken / Incomplete Connections in Actual Workspace
1. **`src/config.ts` -> `behavior_pack/scripts/main.js` (DISCONNECTED):** No `package.json`, `tsconfig.json`, or `esbuild` bundler exists; `main.js` is a hand-written 7-line stub that never imports `config.ts`.
2. **`resource_pack/textures/item_texture.json` -> `behavior_pack/items/` (MISSING BP SIDE):** `34` capture ball textures (`roria_rpg:pokeball` .. `roria_rpg:steelball`) exist in RP, but `behavior_pack/items/` does not exist (0 item definitions).
3. **`scripts/generate_tier1_assets.py` -> `D:\ATLAS\mcporting\bedrock_addon` (BROKEN PATH):** Line 10 hardcodes `ROOT = Path(r"d:\Code\UjiCoba\mcporting\bedrock_addon")`.
4. **`resource_pack/models/entity/roria_creature.geo.json` vs `D:\POKEMON_BEDROCK_PROJECT` (ASSET DIVERGENCE):** `bedrock_addon` ships a single cuboid placeholder entity, whereas `D:\POKEMON_BEDROCK_PROJECT` ships 20 Smooth 3D varieties + Molang micro-expressions with zero integration glue between them.
5. **`scripts/convert_lua_data.py` -> `src/data/*.json` (MISSING SOURCE):** Planned in `implementation_plan.md`, but neither the converter script nor the raw extracted Lua data tables exist in `D:\ATLAS\mcporting`.

---

## 2. Target Planned Architecture (Pure-Core + Thin Bedrock Adapter)

*Source: `brain/8194fcce-a768-42f0-9516-eb4f38c4678e/implementation_plan.md` & `bedrock_addon/docs/ONE-PAGER.md`.*

- **Design Mandate:** Decouple all 32 circular dependencies found in the Roblox `_f`/`_p` framework (`REVERSE_ENGINEERING/12_DEPENDENCIES/DEPENDENCY_GRAPH.md`) into an acyclic ES module graph:
  - **Layer 0 — Config & Static Data:** `src/config.ts` (exists) + `src/data/*.json` (planned: `pokedex`, `moves`, `abilities`, `items`, `type_chart`, `evolutions`, `learned_moves`, `trainers`, `encounters`, `mining_loot`, `stamps`).
  - **Layer 1 — Pure-Core Engine (`src/core/`, ZERO `@minecraft/*` imports):** 100% headless-testable via `node --test`:
    - `formulas.ts`, `creature.ts`, `evolution.ts`, `breeding.ts`
    - `playerData.ts`, `persistenceCodec.ts` (per-box sharded `<= 30,000` bytes/key under Bedrock's 32,767-byte Dynamic Property cap)
    - `battleEngine.ts`, `damage.ts`, `battleEffects.ts`, `battleAi.ts` (replaces Roblox `getfenv(fn).self` with explicit `BattleContext`)
    - `bag.ts`, `shops.ts`, `specialShop.ts` (`Crystals`), `lotto.ts`, `pcStorage.ts`, `roPowers.ts`
    - `trade.ts` (single-tick atomic swap), `pvpElo.ts` (`StandardPVPd`), `mining.ts` (`14x10`), `stamps.ts` (`832`), `quests.ts` (`104+` events), `encounters.ts`, `zones.ts`, `timeCycle.ts`
  - **Layer 2 — Thin Bedrock Adapter (`src/adapters/` + `src/main.ts`):**
    - `src/main.ts`: `worldLoad` hydration, single shared `system.runInterval` tick loop, `system.beforeEvents.startup` slash commands (`/roria_rpg:menu`, `/roria_rpg:battle`), and `/scriptevent roria_rpg:selftest`.
    - `dynamicPropertyStore.ts`: `roria_rpg:pd:<id>` + `roria_rpg:pc:<id>:b1..50` (note: `implementation_plan.md` wrote `pbb:pd:<id>` before namespace `roria_rpg` was finalized — standardize on `roria_rpg:`).
    - `forms/*.ts`: `@minecraft/server-ui` (`ActionFormData`, `ModalFormData`, `MessageFormData`).
    - `hud.ts`: `onScreenDisplay` (`setTitle`, `setActionBar`).
    - Entity projection layer: spawned `roria_rpg:creature` (or species-specific Smooth 3D entities) strictly as disposable visual projections; authoritative state stays in Dynamic Properties/RAM to avoid Bedrock's unloaded-chunk entity mutation trap.

---

## 3. System Dependency Map (Evidence-Based)

*Derived from `REVERSE_ENGINEERING/12_DEPENDENCIES/CRITICAL_DEPENDENCY_REPORT.md`, `14_BEDROCK_PORTABILITY/BEDROCK_PORTABILITY_REPORT.md`, and `implementation_plan.md`.*

```mermaid
flowchart LR
    T0["Build Toolchain & Config\n(package.json, config.ts)"]
    D0["Static Data Tables\n(src/data/*.json)"]
    F1["Formulas & Creature Model\n(stats, shiny, capture, exp, ev)"]
    P1["PlayerData & Sharded Persistence\n(<=30KB Dynamic Properties)"]
    B1["Battle Engine & AI\n(BattleContext, Damage, Effects)"]
    EV["Evolution & Breeding"]
    EC["Economy, Bag, Shops, Lotto, Ro-Powers"]
    PC["PC Storage (8->50 Boxes)"]
    WL["World Zones, Encounters, Fishing, Time"]
    QS["Quests, NPCs, Trainers (104 events, 217 trainers)"]
    MP["Multiplayer: Atomic Trade & PvP/ELO"]
    MG["Minigames: Mining (14x10) & PB Stamps (832)"]
    AD["Bedrock Adapter: main.ts, Forms UI, HUD, Entity Projection"]
    AS["BLOCK 01 Smooth 3D Assets + Audio + UI Icons"]

    T0 --> D0
    T0 --> F1
    D0 --> F1
    D0 --> B1
    D0 --> EV
    D0 --> EC
    D0 --> WL
    D0 --> QS
    D0 --> MG

    F1 --> P1
    F1 --> B1
    F1 --> EV
    P1 --> PC
    P1 --> EC
    P1 --> WL
    P1 --> QS
    P1 --> MP
    P1 --> MG

    B1 --> QS
    B1 --> MP
    B1 --> WL
    EV --> MP
    PC --> MP
    EC --> QS

    P1 --> AD
    B1 --> AD
    EC --> AD
    PC --> AD
    WL --> AD
    QS --> AD
    MP --> AD
    MG --> AD
    AS --> AD
```

### 3.1 Classification by Dependency Role

| Role | Systems | Required Assets / Configs | Blocking Impact |
|---|---|---|---|
| **Foundational (Must Build First)** | 1. Build/Test Toolchain (`package.json`, `tsconfig.json`, `esbuild`, `node --test`)<br>2. `src/config.ts` (exists)<br>3. Static Data Tables (`src/data/*.json`)<br>4. Formulas & Creature Model (`formulas.ts`, `creature.ts`)<br>5. PlayerData & Sharded Persistence (`playerData.ts`, `persistenceCodec.ts`) | `src/config.ts`; Pokédex/Moves/Abilities/Items/TypeChart/Evolution/Trainer/Encounter JSONs | **BLOCKS ALL GAMEPLAY.** Missing `package.json` and missing `src/data/*.json` currently block every Milestone 2–4 module. |
| **Core Gameplay Dependents** | 6. Battle Engine (`battleEngine.ts`, `damage.ts`, `battleEffects.ts`, `battleAi.ts`)<br>7. Evolution & Breeding (`evolution.ts`, `breeding.ts`)<br>8. Bag, 3-Currency Shops, Fixed Lotto, Ro-Powers<br>9. PC Storage (`8 -> 50` boxes) | `type_chart.json`, `moves.json`, `abilities.json`, `items.json`, `evolutions.json`; Tier-1 ball/pouch/currency/Ro-Power icons | Battle Engine blocks Trainer/Gym Quests, Wild Encounters, and PvP. PC + Evolution block Trade. |
| **World & Multiplayer Dependents** | 10. Data-Driven Zones, Encounters, Fishing, Time Cycle<br>11. Story Quests (`104+` events) & Trainers (`217`)<br>12. Atomic Trade & PvP/ELO (`StandardPVPd`) | `encounters.json`, `trainers.json`, zone definitions in `src/config.ts` | Requires Battle Engine + Persistence + PC/Evolution. |
| **Independently Developable** | 13. **BLOCK 01 Smooth 3D Creature Assets** (`D:\POKEMON_BEDROCK_PROJECT`)<br>14. **Tier-2 Custom Audio (`.ogg` BGM & Cries)**<br>15. **Underwater Mining (`14x10`)** (pure-core logic depends only on `config.ts`, `mining_loot.json`, `PlayerData`)<br>16. **PB Stamps (`832`)** (pure-core logic depends only on `stamps.json`, `PlayerData`) | Blender 5.3.0, PokéAPI DB, `mining_loot.json`, `stamps.json`, `sound_definitions.json`, Tier-1 mining/stamp icons | Asset production can run in parallel with Milestone 1–3 pure-core code; only merges at Milestone 4 adapter integration. |
| **Integration Layer (Final Merge)** | 17. Bedrock Adapter (`src/main.ts`, `dynamicPropertyStore.ts`, `@minecraft/server-ui` Forms, `onScreenDisplay` HUD, 3D Creature Entity Projection, `/scriptevent roria_rpg:selftest`) | `behavior_pack/manifest.json`, `resource_pack/manifest.json`, entity/particle/sound/UI RP assets | Blocked by Core Gameplay + Persistence + approved RP entity/model contract. |
