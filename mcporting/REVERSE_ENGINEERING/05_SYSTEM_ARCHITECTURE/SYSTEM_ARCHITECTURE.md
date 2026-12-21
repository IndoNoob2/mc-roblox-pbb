# MASTER SYSTEM ARCHITECTURE (PHASE 4)

> **Verification Status:** `VERIFIED` — Synthesized from 100% static audit of all 735 scripts and 259,214 DataModel instances.

---

## 1. Macro Architecture Pattern: Server-Authoritative MVC + Dual-Framework Injection

```mermaid
flowchart TB
    subgraph SERVER["Roblox Server (ServerScriptService + ServerStorage)"]
        SD["SDriver (Boot)"] --> SF["SFramework (_f Singleton)"]
        SF --> NET_S["Network (POST/GET + Auth + 30 Honeypots)"]
        SF --> CTX["Context (adventure / battle / trade)"]
        SF --> DS["DataService (_f.Database: 21 Static Tables)"]
        SF --> DP["DataPersistence (15 DataStores + CoW PC Shards)"]
        SF --> PDS["PlayerDataService (85 PDS RPCs, 104 Events, Breeding, Shops)"]
        SF --> BE["BattleEngine (Showdown Lua Port + getfenv self)"]
        SF --> SP["ServerPokemon (Stats, Capture, Evolution, BitBuffer)"]
        SF --> PCS["PCService (Batch Box Commits)"]
        SF --> TM["TradeManager & Elo / 2v2Board / SpectateBoard"]
        SF --> MINE["MiningService & PBStamps"]
        SF --> OA["OwnerAdmin (43 Commands, UserId 542926867)"]
        AP["Workspace.AdminPanel (Broken Parallel Stack)"]
        HDA["Workspace.HD Admin -> require(3239236979)"]
        RB["ThirdParty.RorianBraviary -> require(512475604)"]
    end

    subgraph CLIENT["Roblox Client (PlayerGui Private Injection + StarterPlayerScripts)"]
        LN["Lunch -> Remote.Launch (1-shot)"] --> DRV["Driver (_p Local Framework + Honeypot on Plugins)"]
        DRV --> PD_C["Plugins.PlayerData & DataManager & Autosave"]
        DRV --> BTL_C["Plugins.Battle + BattleGui + MoveAnimations (80)"]
        DRV --> WLD_C["Plugins.Chunk + Region + WalkEvents + Fishing + NPC + Events (14.3kL)"]
        DRV --> UI_C["Plugins.Menu (11 sub-screens) + TradeGui + PVP + PlayerList"]
        DRV --> RM_C["RuntimeModules (Mining, PBStamps, RotomGBC, Gyms, PuzzleJ)"]
        MITIS["StarterPlayerScripts.DoorAndCameraController & AmbientWorldMotion (Decoupled v12.11!)"]
    end

    NET_S <-->|"POST / GET + 20-char Ascii85 AuthKey"| DRV
    DS -.->|"Private PlayerGui Clone (Chunks/Indoors/Models/Modules)"| PD_C
    MITIS -.->|"Camera Conflict Hazard (RenderStepped)"| BTL_C
```

---

## 2. The 10 Core Subsystems & Architectural Boundaries

| # | Subsystem | Core Server Modules | Core Client Modules | Architectural Pattern | Deep Analysis Doc |
|---:|---|---|---|---|---|
| 1 | **Boot, Framework & Auth** | `SDriver`, `SFramework`, `Context`, `Network`, `Misc` | `Loading`, `Lunch`, `Driver`, `Utilities`, `DataManager` | Runtime injection into `_f`/`_p`; private `PlayerGui` replication; 1-shot auth + honeypots | [01_BOOT_FRAMEWORK_AND_PERSISTENCE.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/05_SYSTEM_ARCHITECTURE/SYSTEM_DEEP_ANALYSIS/01_BOOT_FRAMEWORK_AND_PERSISTENCE.md) |
| 2 | **Persistence & Save Engine** | `DataPersistence`, `PlayerDataService`, `PCService` | `Plugins.PlayerData`, `BitBuffer`, `Autosave` | Custom LSB BitBuffer Base64 (`mainData` v14, `pcData` v6 CoW sharded); **no session lock / no BindToClose** | [01_BOOT_FRAMEWORK_AND_PERSISTENCE.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/05_SYSTEM_ARCHITECTURE/SYSTEM_DEEP_ANALYSIS/01_BOOT_FRAMEWORK_AND_PERSISTENCE.md) |
| 3 | **Battle Engine** | `BattleEngine` (+7 sub-modules), `BattleData.*` | `Plugins.Battle*`, `BattleGui`, `MoveAnimations` | Showdown event-hook interpreter (`getfenv(fn).self`), pipe-delimited action log, 3D arena + 2D animated sprites | [02_BATTLE_ENGINE_AND_CREATURE_SYSTEM.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/05_SYSTEM_ARCHITECTURE/SYSTEM_DEEP_ANALYSIS/02_BATTLE_ENGINE_AND_CREATURE_SYSTEM.md) |
| 4 | **Creature, Capture, Evolution & Breeding** | `ServerPokemon`, `PlayerDataService`, `UsableItemsServer` | `Plugins.Pokemon`, `UsableItemsClient`, `WalkEvents` | Gen 6 formulas, 31 balls (18 custom 3.5×), 374 evolution rules, Day Care genetics, v4/v5 bit packing | [02_BATTLE_ENGINE_AND_CREATURE_SYSTEM.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/05_SYSTEM_ARCHITECTURE/SYSTEM_DEEP_ANALYSIS/02_BATTLE_ENGINE_AND_CREATURE_SYSTEM.md) |
| 5 | **World, Chunks, Encounters & Mitis v12.11** | `DataService`, `Data.Chunks`, `Misc` | `Chunk*`, `Region`, `WalkEvents`, `Fishing`, `Rain`, `MusicManager`, `DoorAndCameraController`, `AmbientWorldMotion` | Hybrid: PBB dynamic `MapChunks` streaming + **decoupled** Mitis static `Workspace` & SkyPod attribute triggers | [03_WORLD_CHUNKS_ENCOUNTERS_AND_MITIS_OVERHAUL.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/05_SYSTEM_ARCHITECTURE/SYSTEM_DEEP_ANALYSIS/03_WORLD_CHUNKS_ENCOUNTERS_AND_MITIS_OVERHAUL.md) |
| 6 | **Story Campaign, Quests & NPCs** | `PlayerEvents` (116 keys), `Data.Trainers` (217) | `Plugins.Events` (14,320L), `Intro`, `NPC`, `NPCChat`, `InanimateInteract` (41), 470 `.Interact` | Event-flag bitfield (`104` serialized) driving scripted client cutscenes & NPC interaction hooks | [05_MINIGAMES_STORY_EVENTS_AND_ADMIN.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/05_SYSTEM_ARCHITECTURE/SYSTEM_DEEP_ANALYSIS/05_MINIGAMES_STORY_EVENTS_AND_ADMIN.md) |
| 7 | **Economy, Bag, Shops, Lotto & Monetization** | `PlayerDataService`, `GetShop`, `Marketplace` | `Menu.Bag`, `Menu.Shop`, `Menu.BPShop`, `Menu.RoPowers`, `MarketClient` | 5-pouch bag + bitfield TMs; 5 shop modes; Robux `ProcessReceipt`; weekday Lotto (vulnerable!) | [04_ECONOMY_INVENTORY_PC_TRADE_AND_PVP.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/05_SYSTEM_ARCHITECTURE/SYSTEM_DEEP_ANALYSIS/04_ECONOMY_INVENTORY_PC_TRADE_AND_PVP.md) |
| 8 | **Multiplayer: Trade, PvP, 2v2, Spectate & RTD** | `TradeManager`, `Elo`, `BattleEloManager`, `2v2Board`, `SpectateBoard` | `Trade*`, `PVP`, `Menu.RTD`, `PlayerList` | PlaceId context split (`adventure`/`battle`/`trade`); 1v1 ELO + 1h pairwise anti-boost; non-atomic trade save | [04_ECONOMY_INVENTORY_PC_TRADE_AND_PVP.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/05_SYSTEM_ARCHITECTURE/SYSTEM_DEEP_ANALYSIS/04_ECONOMY_INVENTORY_PC_TRADE_AND_PVP.md) |
| 9 | **Minigames, Gym Puzzles & ThirdParty** | `MiningService`, `PBStamps`, `ThirdParty.RorianBraviary` | `RuntimeModules.{Mining,PBStamps,RotomGBC,Gym3/5/6,PuzzleJ}` | On-demand cloned `RuntimeModules`; 14×10 mining, 832 stamps, Gen 1 GBC, gym puzzles | [05_MINIGAMES_STORY_EVENTS_AND_ADMIN.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/05_SYSTEM_ARCHITECTURE/SYSTEM_DEEP_ANALYSIS/05_MINIGAMES_STORY_EVENTS_AND_ADMIN.md) |
| 10 | **Admin, Telemetry & Security** | `OwnerAdmin` (17), `AdminPanel` (17), `HD Admin` (7), `Notification`, `Snitchbot` | `OwnerAdmin.ClientUI`, `HD Icon Remover` | 9 disconnected privilege checks; strong `OwnerAdmin` alongside broken `AdminPanel` & opaque `HD Admin` | [05_MINIGAMES_STORY_EVENTS_AND_ADMIN.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/05_SYSTEM_ARCHITECTURE/SYSTEM_DEEP_ANALYSIS/05_MINIGAMES_STORY_EVENTS_AND_ADMIN.md) |
