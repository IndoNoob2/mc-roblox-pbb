# DEPENDENCY GRAPH (PHASE 12)

> **Verification Status:** `VERIFIED` — Computed from `1,393` verified static edges in [DEPENDENCY_INVENTORY.csv](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/12_DEPENDENCIES/DEPENDENCY_INVENTORY.csv) across all 735 scripts + runtime dynamic-loader resolution verified in D1–D6.

---

## 1. Master System Dependency Graph (`VERIFIED`)

```mermaid
flowchart TD
    %% Server Core
    SDRIVER["SDriver (Boot)"] --> SFRAMEWORK["_f SFramework"]
    SFRAMEWORK --> NET["_f.Network (25 refs)"]
    SFRAMEWORK --> CTX["_f.Context (11 refs)"]
    SFRAMEWORK --> DS["_f.DataService"]
    SFRAMEWORK --> PDS["_f.PlayerDataService (14 refs)"]
    SFRAMEWORK --> BE["_f.BattleEngine"]
    SFRAMEWORK --> SP["_f.ServerPokemon"]
    SFRAMEWORK --> DP["_f.DataPersistence"]
    SFRAMEWORK --> PCS["_f.PCService"]
    SFRAMEWORK --> TM["_f.TradeManager"]
    SFRAMEWORK --> ELO["_f.Elo"]
    SFRAMEWORK --> MINE_S["_f.MiningService"]
    SFRAMEWORK --> OA["_f.OwnerAdmin"]
    SFRAMEWORK --> MISC["_f.Misc"]

    DS --> DB21["21 BattleData & Data Modules"]
    PDS <--> DS
    PDS <--> BE
    PDS <--> TM
    PDS --> DP
    PDS --> SP
    PDS --> PCS
    PDS --> MINE_S
    BE --> SP
    BE --> ELO
    BE --> DB21
    BE <--> CTX
    OA --> PDS
    OA --> MISC

    %% Client Core
    LAUNCH["Lunch -> Misc:Launch"] --> DRIVER["Driver (_p)"]
    DRIVER --> UTIL["_p.Utilities (62 refs)"]
    DRIVER --> MENU["_p.Menu (41 refs)"]
    DRIVER --> DM["_p.DataManager (40 refs)"]
    DRIVER --> NET_C["_p.Network (34 refs)"]
    DRIVER --> PD_C["_p.PlayerData (33 refs)"]
    DRIVER --> NPC["_p.NPCChat (31 refs)"]
    DRIVER --> BTL_C["_p.Battle (23 refs)"]
    DRIVER --> CHUNK["_p.Chunk"]
    DRIVER --> EV_C["_p.Events (14.3kL)"]
    DRIVER --> TRADE_C["_p.Trade / PVP"]

    MENU <--> PD_C
    MENU <--> NPC
    MENU <--> BTL_C
    MENU <--> DM
    CHUNK <--> DM
    EV_C <--> NPC
    EV_C <--> BTL_C
    EV_C <--> PD_C
    NET_C <-->|"POST / GET + AuthKey"| NET

    %% Decoupled / External
    MITIS["DoorAndCameraController (Decoupled v12.11)"] -.->|"Unwired Camera Conflict"| BTL_C
    HDA["Workspace.HD Admin"] -.->|"EXTERNAL require(3239236979)"| EXT1(("Cloud MainModule"))
    RB["ThirdParty.RorianBraviary"] -.->|"EXTERNAL require(512475604)"| EXT2(("Cloud MainModule"))
    AP["Workspace.AdminPanel"] -->|"Broken MessagingService + DS"| DS_EXT(("Roblox DataStores"))
    DP --> DS_EXT
```

---

## 2. Edge Inventory Breakdown (`1,393` Verified Edges)

| Edge Type | Count | Notes |
|---|---:|---|
| `Script -> FrameworkModule(_p)` | 458 | Client plugin cross-references via injected `_p` singleton |
| `Script -> RobloxService` | 350 | 32 distinct Roblox Engine services (`Players`: 86, `RunService`: 55, `ReplicatedStorage`: 51, `UserInputService`: 32, `ServerStorage`: 31) |
| `Script -> ModuleScript(require)` | 330 | Static & dynamic local `require()` calls |
| `Script -> NetworkChannel(Calls / Registers)` | 145 | 45 multiplexed `_p`/`_f` channels |
| `Script -> FrameworkModule(_f)` | 91 | Server module cross-references via injected `_f` singleton |
| `Script -> DataStore` | 17 | Named DataStore references across 15 stores |
| `Script -> ExternalModuleAsset` | 2 | `require(3239236979)` (`HD Admin`) & `require(512475604)` (`RorianBraviary`) |

---

## 3. Mutual Circular Dependencies (`32` Verified 2-Cycles)

Because both `_f` (server) and `_p` (client) rely on **mutable shared service-locator tables** populated at runtime (`SDriver` & `Driver`), circular references are resolved lazily via table lookup rather than `require()` recursion:

- **Server `_f` 2-Cycles (`5`):**
  - `_f.BattleEngine <-> _f.PlayerDataService`
  - `_f.BattleEngine <-> _f.Context`
  - `_f.Context <-> _f.PlayerDataService`
  - `_f.DataService <-> _f.PlayerDataService`
  - `_f.PlayerDataService <-> _f.TradeManager`
- **Client `_p` 2-Cycles (`27`):**
  - Tightly coupled core cluster: `_p.Menu <-> _p.PlayerData <-> _p.DataManager <-> _p.Chunk`, `_p.Battle <-> _p.BattleGui <-> _p.Menu <-> _p.NPCChat <-> _p.Events <-> _p.Pokemon`, `_p.Autosave <-> _p.{Battle, Menu, PlayerData}`, `_p.Hoverboard <-> _p.RunningShoes`, `_p.Trade <-> _p.{TradeGui, TradeMatching}`, `_p.PlayerList <-> _p.TradeMatching`, `_p.NPCChat <-> _p.{Fishing, PVP, TradeMatching}`.

> **Porting Implication:** When reconstructing in TypeScript (ES modules for Minecraft Bedrock), these 32 mutual cycles MUST be decoupled via dependency injection or an event bus to avoid circular-import initialization issues.
