# SOURCE EVIDENCE & TRACEABILITY INDEX (PHASE 15)

> **Traceability Standard:** `FEATURE ID -> SCRIPT ID -> DATA ID -> REMOTE ID -> ASSET ID`  
> **Machine-Readable Matrix:** [TRACEABILITY_MATRIX.csv](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/15_TRACEABILITY/TRACEABILITY_MATRIX.csv) (`78 / 78` features mapped = **100.00%**).

---

## 1. Evidence Repository Map

Every claim across this documentation package traces back to primary extracted artifacts verified byte-for-byte with SHA-256 hashes from Roblox Studio Edit DataModel (`Pengujian Beta`, `placeId: 96084932696793`):

| Evidence Layer | Artifact Path | Verified Scope |
|---|---|---|
| **Complete Object Tree** | [PROJECT_OBJECT_INVENTORY.csv](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/02_PROJECT_STRUCTURE/PROJECT_OBJECT_INVENTORY.csv) & [PROJECT_HIERARCHY.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/02_PROJECT_STRUCTURE/PROJECT_HIERARCHY.md) | `259,214` instances across `20` service roots (`259,234` rows) |
| **Complete Script Registry** | [SCRIPT_INVENTORY.csv](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/03_SCRIPT_ANALYSIS/SCRIPT_INVENTORY.csv) & [SCRIPT_INVENTORY.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/03_SCRIPT_ANALYSIS/SCRIPT_INVENTORY.md) | `735 / 735` scripts (`SCR_0001`..`SCR_0735`, `145,340` lines, `5,417,882` bytes, SHA-256) |
| **Domain Dossier 01 (Core/Persistence/Net)** | [01_CORE_BOOT_PERSISTENCE_NETWORK.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/03_SCRIPT_ANALYSIS/SCRIPT_ANALYSIS/01_CORE_BOOT_PERSISTENCE_NETWORK.md) | `37` scripts (`13,341` lines), `85` PDS RPCs, `104` `indexToEvent`, `15` DataStores |
| **Domain Dossier 02 (Battle/Formulas)** | [02_BATTLE_POKEMON_FORMULAS.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/03_SCRIPT_ANALYSIS/SCRIPT_ANALYSIS/02_BATTLE_POKEMON_FORMULAS.md) | `26` scripts (`24,373` lines), all battle/stat/capture/EXP/shiny/breeding formulas |
| **Domain Dossier 03 (World/Events/Mitis)** | [03_WORLD_EVENTS_NPC_MITIS.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/03_SCRIPT_ANALYSIS/SCRIPT_ANALYSIS/03_WORLD_EVENTS_NPC_MITIS.md) | `63` scripts (incl. `14,320`-line `Plugins.Events`), `73` chunks, `43` interactables, Mitis v12.11 |
| **Domain Dossier 04 (UI/Menu/Trade/PVP)** | [04_UI_MENU_TRADE_PVP.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/03_SCRIPT_ANALYSIS/SCRIPT_ANALYSIS/04_UI_MENU_TRADE_PVP.md) | `30` scripts (`~19,500` lines), procedural UI, Trade, PVP/2v2/Spectate, ELO |
| **Domain Dossier 05 (Minigames/Legacy)** | [05_MINIGAMES_HIDDEN_LEGACY.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/03_SCRIPT_ANALYSIS/SCRIPT_ANALYSIS/05_MINIGAMES_HIDDEN_LEGACY.md) | `38` scripts: Mining (`54` items), PB Stamps (`832`), RotomGBC, Gym puzzles, `PuzzleJ`, RorianBraviary, `PlaySoloAssistant`, `VoltorbFlip`, `ManaphyEvent` |
| **Domain Dossier 06 (Admin/Security/Badges)** | [06_ADMIN_SECURITY_BADGES.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/03_SCRIPT_ANALYSIS/SCRIPT_ANALYSIS/06_ADMIN_SECURITY_BADGES.md) | `50` scripts: `OwnerAdmin` (`43` cmds), `OwnerAdmin_Backups` diffs, `AdminPanel` (`17`), `HD Admin` (`7`), `Snitchbot`, Badges |
| **Asset References** | [ASSET_INVENTORY.csv](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/09_ASSETS/ASSET_INVENTORY.csv) | `5,205` asset records (`31,764` total refs, `5,172` unique external IDs) |
| **UI Components** | [UI_COMPONENT_INVENTORY.csv](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/11_UI/UI_COMPONENT_INVENTORY.csv) | `856` static UI components (`UI_0001`..`UI_0856`) |
| **Dependency Edges** | [DEPENDENCY_INVENTORY.csv](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/12_DEPENDENCIES/DEPENDENCY_INVENTORY.csv) | `1,393` verified static dependency edges (`DEP_00001`..`DEP_01393`) |

---

## 2. Critical Security & Bug Evidence Index (Quick Audit Lookup)

| Ref ID | Finding | Verification | Exact Source Anchor(s) |
|---|---|---|---|
| `EV_SEC_01` | Unauthenticated Lv.100 6×31 IV `cheatSpeed=999` Arceus backdoor (`GiveAurSArceus`) | `VERIFIED` | `ServerScriptService.ServerModules.PlayerEvents` (`SCR_0056:L261-274`), `ServerPokemon` (`SCR_0060:L122`), `PlayerDataService` (`SCR_0061:L3613-3720`) |
| `EV_SEC_02` | Free infinite Mega Stones & Saturday Master Balls (`PDS:giveTicketItems`) | `VERIFIED` | `ServerScriptService.ServerModules.PlayerDataService` (`SCR_0061:L3231-3467`) |
| `EV_SEC_03` | Remote anywhere-heal via `PDS:getPartyPokeBalls()` | `VERIFIED` | `ServerScriptService.ServerModules.PlayerDataService` (`SCR_0061:L306-316`) |
| `EV_SEC_04` | Single Ro-Power DevProduct purchase activates all 7 Ro-Powers simultaneously | `VERIFIED` | `ServerStorage.src.Assets` (`SCR_0474:L102-111`), `PlayerDataService` (`SCR_0061:L589-610`) |
| `EV_SEC_05` | `Workspace.AdminPanel` username auth, `PlayerAdded` leak, `type(Data)==table` DataStore corruption, mismatched remotes | `VERIFIED` | `Workspace.AdminPanel` (`SCR_0001:L5-45`), `AdminModule` (`SCR_0002:L45-119`), `DatastoreModule` (`SCR_0003:L7-67`) |
| `EV_SEC_06` | `RorianBraviary` active server `require(512475604)`, 4 shared globals, regex DoS, 30Hz flood | `VERIFIED` | `ServerStorage.ThirdParty.RorianBraviary.RBModule` (`SCR_0465:L63,137-166,328-340`), `Transmitter` (`SCR_0466:L32-34`) |
| `EV_SEC_07` | `HD Admin` active server `require(3239236979)` + unpruned legacy admins (`FunTools`, `minecraf_d`, VIP `11019625`) | `VERIFIED` | `Workspace.HD Admin.Settings` (`SCR_0021:L24-35,73,135`), `Loader` (`SCR_0022:L12`) |
| `EV_SEC_08` | Non-atomic dual-player Trade save + client-only `untradable` & 5s lock + PC-overflow stamp bypass | `VERIFIED` | `ServerModules.TradeManager` (`SCR_0049:L122,280-329`), `PlayerDataService` (`SCR_0061:L2701,2760-2790`) |
| `EV_SEC_09` | Two hardcoded legacy Discord webhooks + unthrottled client `Report`/`Doc` DataStore writes | `VERIFIED` | `ServerModules.Network` (`SCR_0052:L122-138`), `Snitchbot` (`SCR_0057:L2`), `Misc` (`SCR_0054:L389-405`) |
| `EV_BUG_01` | Zero session locking & zero `BindToClose` / save-on-leave | `VERIFIED` | `ServerModules.DataPersistence` (`SCR_0039:L120-168`), `PlayerDataService` (`SCR_0061:L4270-4278`) |
| `EV_BUG_02` | `BattleEngine` core bugs (`choicelock` inverted, `AIChooseMove` 3 bugs, Hidden Power 0-index, `awardQueuedExp` move-skip, `tryCapture` string-iter, `tryRun` always true, 6-bit PP overflow) | `VERIFIED` | `BattleData.Statuses` (`SCR_0100:L282`), `BattleSide` (`SCR_0045:L314,336,381`), `BattlePokemon` (`SCR_0044:L209-213`), `BattleEngine` (`SCR_0041:L3879,3987,4370`), `ServerPokemon` (`SCR_0060:L1344`) |
| `EV_BUG_03` | `DoorAndCameraController` decoupled from PBB `Battle`/`Chunk`/`MasterControl` (`RenderStepped` camera fight) | `VERIFIED` | `StarterPlayerScripts.DoorAndCameraController` (`SCR_0734:L1-157`) |
| `EV_BUG_04` | `PlayerData:destroy()` `self.hony.foe` typo, Repel double-halving, `PC_HasSpace` loop `1..50`, `PCService:close` missing party health check | `VERIFIED` | `PlayerDataService` (`SCR_0061:L1995,3805,3999,4255`), `Plugins.PlayerData` (`SCR_0612:L138`), `PCService` (`SCR_0055:L196`) |
| `EV_BUG_05` | Modded payout discrepancies (`PBSIntro` +100 vs 3 spins; `UMV1/3/6` all 6 batteries; `PBSpins1/5/10` = 5/10/50) | `VERIFIED` | `PlayerEvents` (`SCR_0056:L247`), `PlayerDataService` (`SCR_0061:L551-579`), `Mining` (`SCR_0445:L768`), `PBStamps` (`SCR_0449:L275`) |
| `EV_BUG_06` | Bounded negative search: "fake admin gamepass pop up virus" (`0018.luau:L55-58`) | `NOT FOUND` (local) / `UNKNOWN` (2 external `require`s) | Full 735-script sweep (`scratch/security_scan.py`, `59` API hits verified) |
