# REMOTE EVENT, REMOTE FUNCTION & CHANNEL CATALOG (PHASE 6)

> **Verification Status:** `VERIFIED` — 100% of all `41` static Remote/Bindable instances + all `45` multiplexed `_p`/`_f` channels + runtime-created remotes.

---

## 1. Active Multiplexed Bus Channels (`ReplicatedStorage.POST` / `GET`, 45 Channels) [`VERIFIED`]

| Channel | Kind | Direction | Server Handler | Client Side | Purpose & Key Payload |
|---|---|---|---|---|---|
| `PDS` | Function + Event | C → S | `PlayerDataService` (`0061:L126,135`) | All gameplay plugins (`124` sites) | Dispatches **77 `publicFns`** + **8 `publicEvents`** (save/load, party, bag, shops, PC, daycare, mining, stamps, hoverboard, lottery, events — full 85-method table in [01_CORE_BOOT_PERSISTENCE_NETWORK.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/03_SCRIPT_ANALYSIS/SCRIPT_ANALYSIS/01_CORE_BOOT_PERSISTENCE_NETWORK.md)) |
| `DataRequest` | Function | C → S | `DataService` (`0050:L1086`) | `Plugins.DataManager` (`0613:L503`) | Batch requests: `Chunk`, `Grass`, `Model`, `Module` (RuntimeModules), `GifData`, `Pokedex`, `Movedex`, `Items`, `LocalIndoorsOrigin`, `ChunkReceived` |
| `BattleFunction` | Function | C → S | `BattleEngine` (`0041:L4720`) | `Plugins.Battle`, `BattleGui` | **11 whitelisted verbs**: `new` (wild/trainer/PvP start), `join`, `choose`, `forfeit`, `spectate`, `leaveSpectate`, `queryState`, `getTeamPreview`, `ready`, etc. |
| `BattleEvent` | Event | Bi-dir | `BattleEngine` (`0041:L4675`) | `Plugins.Battle`, `Battle.Actions` | **7 C→S verbs** + S→C pipe-delimited Showdown + custom PBB battle action stream (`|move|`, `|-damage|`, `|capture|`, `|exp|`, `|win|`, etc.) |
| `TradeFunction` | Function | Bi-dir | `TradeManager` (`0049:L365`) | `Plugins.Trade` (`0627:L167,174`) | Trade session creation, join, offer state queries, confirm |
| `TradeEvent` | Event | Bi-dir | `TradeManager` (`0049:L382`) | `Plugins.Trade`, `TradeGui` | Live 4-slot offer updates, ready/cancel signals, trade animation trigger |
| `TradeRequest` | Event | C → S → C | `Misc` (`0054:L221`) | `Plugins.TradeMatching` (`0634`) | Relays `(from, to, settings)` trade invites in Resort |
| `BattleRequest` | Event | C → S → C | `Misc` (`0054:L204`) | `Plugins.PVP` (`0631`), `2v2Board` | Relays PvP battle challenges + injects `{myIcons, theirIcons}` team preview |
| `2v2f` / `2v2e` / `2v2TPUS` | Fn / Ev / Ev | Bi-dir | `Context.2v2Board` (`0064:L28,32,204`) | `Plugins.PVP`, `Battle.TeamPreview` | Colosseum 2v2 doubles queue board, ready locks, kick cooldown (15s), team preview sync |
| `SpecF` / `SpecE` | Fn / Ev | Bi-dir | `Context.SpectateBoard` (`0065:L19,24`) | `Plugins.PVP` (`0631:L196,203`) | Lists live 1v1 PvP matches & streams spectator updates |
| `OwnerAdmin` | Function | C → S | `ServerModules.OwnerAdmin` (`0066:L106`) | `Menu.Options`, `OwnerAdmin.ClientUI` | 8 server actions (`hello`, `getUI`, `catalog`, `players`, `inspect`, `exec`, `audit`, `help`) & **43 commands** — strictly gated to `UserId == 542926867` |
| `PDChanged` | Event | S → C | `PlayerDataService`, `PCService`, `BattleEngine`, `ServerPokemon` | `Plugins.PlayerData` (`0612:L26`) | Pushes `(k, v, ...)` updates (`money`, `bp`, `expShareOn`, `firstNonEggLevel`, `firstNonEggAbility`) |
| `eventCompleted` | Event | S → C | `PlayerDataService`, `OwnerAdmin` | `Plugins.PlayerData` (`0612:L41`) | Syncs newly completed story event flag to client |
| `badgeObtained` | Event | S → C | `PlayerDataService` (`0061:L1886`) | `Plugins.PlayerData` (`0612:L45`) | Syncs Gym Badge 1–8 unlock |
| `bpAwarded` / `AwardBP` | Event | S → C | `PlayerDataService`, `BattleEngine` | `Plugins.PlayerData` (`0612:L49`) | Pushes Battle Points earned notification |
| `ItemProductPurchased` | Event | S → C | `PlayerDataService` (`0061:L586`) | `Plugins.PlayerData` (`0612:L103`) | Shows DevProduct item grant toast |
| `PCPassPurchased` | Event | S → C | `PlayerDataService` (`0061:L632`) | `Menu.PC` (`0638:L1169`) | Unlocks 50 PC boxes live in UI |
| `rpActivate` | Event | S → C | `PlayerDataService` (`0061:L593`) | `Menu.RoPowers` (`0641:L113`) | Starts client countdown for activated Ro-Power |
| `uPBSpins` | Event | S → C | `PlayerDataService` (`0061:L570`) | `RuntimeModules.PBStamps` (`0449:L480`) | Updates available Poké Ball Stamp spins |
| `hatch` | Event | S → C | `PlayerDataService` (`0061:L1474`) | `Plugins.WalkEvents` (`0648:L32`) | Triggers client egg hatching cutscene with `{d_id, eggIcon, pSprite, pName, pIcon, pShiny}` |
| `eggFound` | Event | S → C | `PlayerDataService` (`0061:L2594`) | `Plugins.Events` (`0647:L49`) | Notifies client that Day Care Man has an egg |
| `SkipToBridge` | Event | S → C | `SDriver` (`0085:L190`) | `Plugins.Events` (`0647:L61`) | Custom `/skip` owner shortcut: teleports past intro to Route 1 bridge |
| `ToggleSubmarine` | Function | C → S | `Misc` (`0054:L120`) | `RuntimeModules.Mining` (`0445:L616`) | Welds/unwelds `UMVModel` submarine to character |
| `RorianBraviary` | Function | C → S | `SDriver` (`0085:L121`) -> `RBModule` | `Plugins.Events` (`0647:L8801`) | Opens Anthian third-party clothing catalog UI |
| `GetPlayerPlaceInstanceAsync` | Function | C → S | `Misc` (`0054:L277`) | `Menu.RTD` (`0640:L24`) | Resolves target friend's `(placeId, jobId)` for RTD follow |
| `UpdateTitle` | Event | C → S | `Misc` (`0054:L269`) | `PVP`, `TradeMatching` | Updates overhead player status BillboardGui (`Looking for Battle/Trade`) |
| `UpdatePlayerlist` | Event | S → C | `PlayerDataService` (`0061:L1579`) | `Plugins.PlayerList` (`0630:L328`) | Broadcasts player badge/staff icon and Pokédex/Rank value |
| `SystemChat` | Event | S → C | `Misc`, `OwnerAdmin.Helpers` | `Driver` (`0610:L403`) | Displays server announcement in Roblox chat |
| `ShutdownEvent` | Event | Bi-dir | `Notification` (`0037:L17`) | `Driver` (`0610:L371`) | Broadcasts/queries scheduled server shutdown countdown |
| `Report` | Event | C → S | `Network` (`0052:L122`) | `Driver` (`0610:L112,123`) | Submits client honeypot/anti-exploit reports -> `Doc.Reports` |
| `Doc` | Event | C → S | `Misc` (`0054:L405`) | `Plugins.Events` (`0647:L14193`) | Writes telemetry keys (`'4'`, `'wish3'`) to `Doc` DataStore (**unvalidated**) |
| `GrabManaphyEgg` | Function | C → S | `Stuff.Exclude.ManaphyEvent` (`0455:L28`) | `InanimateInteract` (`0621:L684` commented) | **RETIRED / UNBOUND** — Manaphy Beach wave event |
| `SaveData` / `LoadData` / `SavePermanentData` / `LoadPermanentData` | Fn / Ev | Legacy | `DataPersistence` (`0039:L88,89` Studio only) | `DataManager` (commented) | **LEGACY / STUDIO ONLY** |
| `AwardBadge` / `PurchaseCompleted` / `PromptPurchaseFinished` / `db_btl` / `updatePD` | Event | Legacy/Test | `Misc` / `Marketplace` / `BattleEngine` / `TestPlayerData` | Commented / Test only | **LEGACY / DEBUG** |

---

## 2. All 41 Static Remote & Bindable Instances in Edit DataModel [`VERIFIED`]

| Container | Instance Names & Classes | Actual Runtime Status |
|---|---|---|
| `ReplicatedStorage.Remote` (`2` Active) | `Launch` (`RemoteFunction`), `GetWorldTime` (`RemoteFunction`) | **ACTIVE** (1-shot client bootstrap & server timestamp) |
| `ReplicatedStorage.Remote` (`30` Honeypots!) | `TradeEvent`, `DataRequest`, `TradeFunction`, `PVPGroupEvent`, `SaveData`, `LoadData`, `LoadPermanentData`, `SavePermanentData`, `PurchaseCompleted`, `UpdatePlayerlist`, `StarterChosen`, `AwardBadge`, `SendNotification`, `ShuttingDownSoon`, `BattleRequest`, `UpdateTitle`, `GetPlayerPlaceInstanceAsync`, `AwardBP`, `BattleFunction`, `BattleEvent`, `TradeRequest`, `ToggleSubmarine`, `PromptPurchaseFinished`, `Doc`, `ROPowerSave`, `WBag`, `PickUpManaphyEgg`, `PickUpManaphyEgg.PlaySound`, `PVPGroupFunction`, `SetPVPRank`, `ShuttingDownEvent` | **HONEYPOT TRAPS** hooked by `ServerModules.Network:L45-58` (`ShuttingDownEvent` also collides with disabled `ShutdownWarning`!) |
| `Workspace.HD Admin.CustomFeatures.Client.Signals` (`4`) | `ExampleRemoteEvent`, `ExampleBindableEvent`, `ExampleRemoteFunction`, `ExampleBindableFunction` | **UNUSED TEMPLATES** (unmodified HD Admin defaults) |
| `ServerStorage.ThirdParty.RorianBraviary.RBModule.*` (`2`) | `RorianBraviary.Relay` (`RemoteFunction`), `SRorianBraviary.Relay` (`RemoteFunction`) | **ACTIVE** (`RorianBraviary` active; `SRorianBraviary` unused) |
| `ServerStorage.SubContexts.Resort.WorldModel.Hatch` (`1`) | `HatchButtonClicked` (`RemoteEvent`) | **CONDITIONAL** (Trade Resort context only) |
| `ServerStorage.Indoors.chunk13.HMMusicRoom.Baby Grand Piano` (`1`) | `RemoteActivation` (`RemoteEvent`) | **WORLD PROP** (interactive piano inside chunk13 room) |

---

## 3. Runtime-Created Remotes Outside `ServerModules.Network` [`VERIFIED`]
- **`Workspace.AdminPanel` (`0001.luau`):** Dynamically creates `BanEvent`, `UnbanEvent`, `KickEvent`, `ShutdownEvent`, `GetAsyncEvent`, `SetAsyncEvent` in `ReplicatedStorage` — **BROKEN**: client scripts fire mismatched names `BanPlayerEvent`, `UnBanPlayerEvent`, `KickPlayerEvent`, while `GetAsyncEvent`/`SetAsyncEvent` leak duplicate handlers inside `PlayerAdded`.
- **`Workspace.HD Admin` (`require(3239236979)`):** Creates its own `ReplicatedStorage.HDAdminClient` remotes at runtime (`EXTERNAL` / `UNKNOWN` internals).
