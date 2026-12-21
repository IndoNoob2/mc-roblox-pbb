# MINECRAFT BEDROCK PORTABILITY REPORT (PHASE 14)

> **Scope Statement:** This document is **pure technical portability analysis**. Per Strict Rule 2.2, **zero** Minecraft Bedrock code, scripts, behavior packs, resource packs, or asset conversions were created.  
> **Machine-Readable Feature Matrix:** [PORTING_FEATURE_MATRIX.csv](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/14_BEDROCK_PORTABILITY/PORTING_FEATURE_MATRIX.csv) (`78` features classified).

---

## 1. Portability Classification Distribution (`78` Features)

| Classification | Count | Share | Architectural Summary |
|---|---:|---:|---|
| **`DIRECTLY PORTABLE`** | **24** | 30.8% | Pure gameplay rules, math formulas, economy, progression, breeding, ELO, Lotto, Honey/weekly events, Poké Ball catch rules |
| **`ADAPTABLE`** | **27** | 34.6% | Systems whose core rules survive cleanly while adapting Roblox APIs to `@minecraft/server` + `@minecraft/server-ui` (encounters, fishing, PC, trading, PvP, 2v2, quests, NPCs, Mining, PB Stamps, Hoverboard, Weather, OwnerAdmin) |
| **`REIMPLEMENTATION REQUIRED`** | **13** | 16.7% | Roblox-coupled architectures needing clean Bedrock redesign: BattleEngine `getfenv` interpreter, Procedural 5-layer UI/FontDisplayService, Chunk/SkyPod streaming, Persistence (DataStores -> Dynamic Properties), RTD cross-place travel, Gym Puzzles, RotomGBC |
| **`ASSET REPLACEMENT REQUIRED`** | **5** | 6.4% | Visual & audio pipelines (`5,172` external Roblox asset IDs: `3,361` sprite sheets, `802+65` cries, `56+` BGM tracks, `59` animations, `15,716` mesh refs, PBR textures) |
| **`EXTERNAL DEPENDENCY`** | **4** | 5.1% | Roblox-platform-only features (`MarketplaceService` Robux passes/products, `BadgeService`, `HD Admin`, `RorianBraviary` avatar catalog) |
| **`BLOCKED / UNKNOWN` (Exclude from Port)** | **5** | 6.4% | Legacy backups (`OwnerAdmin_Backups`, `_LEGACY_MAP_BACKUP`), dead 2015 CoreScripts, disabled `ShutdownWarning`, and critical `GiveAurSArceus` backdoor |

---

## 2. Subsystem-by-Subsystem Bedrock Mapping Strategy (Analysis Only)

### 2.1 Core Logic & Server Architecture (`@minecraft/server` Stable Script API)
- **Eliminate Client-Server RPC Complexity:** In Roblox PBB, 45 network channels (`POST`/`GET`, 85 `PDS` RPCs, private `PlayerGui` cloning) exist solely because Roblox separates client LocalScripts from server Scripts. In Minecraft Bedrock, **all `@minecraft/server` TypeScript runs server-side** — eliminating client-side state mirrors (`Plugins.PlayerData`), RC4 anti-tamper hacks, honeypot remotes, and client-trusted exploits (`giveTicketItems`, `getPartyPokeBalls`, `untradable`, 90s PvP timer).
- **Decouple 32 Circular Framework Dependencies:** Replace `_f` / `_p` mutable globals with clean ES module dependency injection and a single `system.runInterval` tick coordinator (`minewright-workflow` pattern).

### 2.2 Battle Engine (`REIMPLEMENTATION REQUIRED` — Highest Code Complexity)
- **Current Roblox Implementation:** 4,968-line *Pokémon Showdown* Lua port (`BattleEngine`) + `717` moves + `196` abilities + `346` items + `27` statuses using **`getfenv(fn)['self'] = battle`** dynamic scoping.
- **Bedrock Reconstruction Path:** Port the core turn/event dispatcher and pure-data JSON tables (`Pokedex`, `Movedex`, `Abilities`, `Items`, `Statuses`, `TypeChart`) to TypeScript, converting every `getfenv`-scoped callback into explicit `(battle: BattleContext, ...) => ...` handlers. Preserve all exact Gen 5/6 4096 half-down `modify()` rounding, Gen 6 `1.5×` crit, capture/crit-capture, and EXP/EV formulas while fixing verified source bugs (`choicelock`, `AIChooseMove`, Hidden Power, `awardQueuedExp`, `tryCapture`, `tryRun`).

### 2.3 Persistence & Save Data (`REIMPLEMENTATION REQUIRED`)
- **Current Roblox Implementation:** 15 DataStores (`PlayerDataV1`, CoW sharded `PCData` at `259,900` chars/key, `ROPowerBackups`, `EloRanks_*`, `TradeHistory`) with custom LSB `BitBuffer` Base64, **no session locking**, and **no `BindToClose`**.
- **Bedrock Reconstruction Path:** Bedrock's `world.setDynamicProperty` / `entity.setDynamicProperty` enforces a **32,767-byte string limit per property key** (`32 KB`).
  - Keep the proven **sharded storage design** (e.g., `pbb:pd:<playerId>` for main profile JSON/compact encoding + `pbb:pc:<playerId>:box_<1..50>` sharded per PC box!).
  - Because Bedrock worlds are single-server authoritative and auto-persist dynamic properties with world saves, dual-server race conditions vanish and **atomic two-player trade swaps** execute in a single synchronous tick with zero partial-save dupe risk!

### 2.4 UI & HUD (`REIMPLEMENTATION REQUIRED` — Redesign Native to Bedrock)
- **Current Roblox Implementation:** 5 procedural `ScreenGui`s, `Avenir` bitmap sprite font, `RoundedFrame`, `BattleGui`, 11 Menu sub-screens, `OwnerAdmin.ClientUI`, `Dragger` (broken on touch), zero gamepad support.
- **Bedrock Reconstruction Path:**
  - **Menus, Bag, Party, PC, Shops, Pokédex, Trade, Battle Move Selection, OwnerAdmin:** Use `@minecraft/server-ui` (`ActionFormData`, `ModalFormData`, `MessageFormData`) which work natively across Desktop, Mobile Touch, and Consoles (Xbox/Switch/PlayStation!).
  - **Battle HUD, HP Bars, Zone Banners, Timers, Notifications:** Use stable `onScreenDisplay` (`setTitle`, `updateSubtitle`, `setActionBar`) layered with optional Resource Pack JSON UI (`hud_screen.json` title-prefix pattern) plus plain-text fallback (acknowledging Ore UI migration risks).

### 2.5 World, Encounters, NPCs & Multi-Place Consolidation (`ADAPTABLE` / `REIMPLEMENTATION REQUIRED`)
- **Map Implementation Deferred:** Per requirements, map building is excluded from initial porting scope; gameplay logic should bind to **data-driven zone/region definitions** (bounding boxes or dimension coordinates) rather than hardcoded Roblox Part references.
- **Multi-Place -> Single World:** Consolidate `Adventure`, `Battle Colosseum`, and `Trade Resort` (`RTD`) into designated coordinates/dimensions within one Bedrock world — eliminating cross-place teleports and guest kicks.
- **Unloaded-Chunk Trap:** In Bedrock, entities outside loaded chunks cannot be mutated (`minewright-workflow`); store all Pokémon/party/PC/trainer state purely in dynamic properties/RAM and spawn 3D creature entities strictly as visual projections tied to active players/battles!
- **Inkay Evolution:** Replace `UserInputService:GetDeviceGravity()` (unavailable in Bedrock) with an adapted trigger (e.g., level-up at night / naming / item).

### 2.6 Assets & External Dependencies (`ASSET REPLACEMENT REQUIRED` / `EXTERNAL DEPENDENCY`)
- **All `5,172` external Roblox asset IDs** (`3,361` sprite sheets, `802+65` cries, `56+` music tracks, `59` animations, `15,716` mesh refs, PBR maps) must be replaced with legally authored/licensed Bedrock Resource Pack models (`.geo.json`), textures (`.png`), animations (`.animation.json`), particles, and audio (`.ogg`).
- **Robux Monetization & Badges:** Convert the 8 GamePasses (`ExpShare`, `MoreBoxes`, `ShinyCharm`, `AbilityCharm`, `OvalCharm`, `StatViewer`, `RoamingCharm`, `ThreeStamps`), 16 DevProducts, Ro-Powers, and Roblox Badges into in-game progression rewards, BP/Pokédollar sinks, or Bedrock-native achievements.
- **Drop Roblox-Only Systems:** Do **NOT** port `Workspace.AdminPanel` (broken), `Workspace.HD Admin` (`require(3239236979)`), `ThirdParty.RorianBraviary` (`require(512475604)`), `Stuff.{PlayerList,PlayerChat,BubbleChat}` (dead 2015 CoreScripts), `ShutdownWarning`, or `GiveAurSArceus`.
