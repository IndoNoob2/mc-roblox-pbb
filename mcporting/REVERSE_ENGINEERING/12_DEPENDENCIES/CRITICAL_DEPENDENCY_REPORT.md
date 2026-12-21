# CRITICAL DEPENDENCY REPORT (PHASE 12)

> **Verification Status:** `VERIFIED` — Identifies central hubs, single points of failure, dynamic runtime-only dependencies, missing references, and external blockers.

---

## 1. Top Central / Hub Modules (Blast Radius Ranking)

| Rank | Module / Target | Incoming Refs | Blast Radius & Role |
|---:|---|---:|---|
| 1 | `_p.Utilities` (`ServerStorage.Utilities`) | 62 scripts | OOP class factory, GUI `Create` DSL, `Tween`, `Fade`, `Signal`, `sound`, `RC4`, `Ascii85`, `FontDisplayService` |
| 2 | `_p.Menu` (`ServerStorage.Plugins.Menu`) | 41 scripts | Master menu router & modal lock controller |
| 3 | `_p.DataManager` (`ServerStorage.Plugins.DataManager`) | 40 scripts | Chunk/sprite/DB/RuntimeModule client loader & cache |
| 4 | `_p.Network` / `_f.Network` | 34 / 25 scripts | Sole authenticated RPC transport (`POST`/`GET` + 45 channels) |
| 5 | `_p.PlayerData` / `_f.PlayerDataService` | 33 / 14 scripts | Authoritative player state + 85 `PDS` endpoints + save codec |
| 6 | `_p.NPCChat` (`ServerStorage.Plugins.NPCChat`) | 31 scripts | Dialogue box, yes/no choices, 41 inanimate interactables |
| 7 | `_p.RoundedFrame` (`ServerStorage.Plugins.RoundedFrame`) | 29 scripts | Core UI container primitive across all menus |
| 8 | `_p.Battle` / `_f.BattleEngine` | 23 / core server | Showdown battle interpreter + client battle controller |
| 9 | `_f.DataService` (`_f.Database`) | Server-wide | Compiles all 21 static `BattleData`/`Data` tables into RAM |
| 10 | `_f.Context` (`ServerModules.Context`) | 11 scripts | Switches entire world topology (`adventure` / `battle` / `trade`) by `PlaceId` |

---

## 2. Runtime-Only / Dynamic Dependencies (Invisible to Naive Static `require()` Scanners)
1. **`SDriver` Dynamic ServerModules Loader (`0085:L110-114`):** Automatically requires every child `ModuleScript` of `ServerScriptService.ServerModules`, including `Notification`, `Snitchbot`, `OwnerAdmin`, etc.
2. **`Driver` Dynamic Plugins Loader (`0610:L147-153`):** Automatically requires every child `ModuleScript` of `ServerStorage.Plugins` and injects `_p`.
3. **`DataService` Dynamic Database Compiler (`0050:L39-380`) & `DataRequest('Module')`:** Loads all 21 `BattleData`/`Data` tables and clones `RuntimeModules.*` (`AnchoredRig`, `Gym3Puzzle`, `RotomGBC`, `Mining`, `Gym5`, `PuzzleJ`, `Gym6`, `PBStamps`) to clients on demand.
4. **`BattleEngine` `getfenv` Injection (`0041:L531-534`):** Dynamically binds `self` into callback functions inside `Abilities`, `Movedex`, `Items`, and `Statuses`.
5. **`OwnerAdmin.Registry` Folder Scan (`0080`):** Dynamically discovers all 8 command modules inside `OwnerAdmin.Commands.*` and delivers `OwnerAdmin.ClientUI` via `OwnerAdmin:getUI`.
6. **String-Convention Event Hooks (`Plugins.Events`):** `Chunk` & `Door` dynamically look up `Events['onLoad_' .. chunkId]` and `Events['onBeforeEnter_' .. roomId]`.

---

## 3. External, Missing & Broken Dependencies (`VERIFIED`)
| Type | Dependency | Location | Severity & Status |
|---|---|---|---|
| **External Opaque Code** | `require(3239236979)` (HD Admin MainModule) | `Workspace.HD Admin.Settings.Loader:L12` | **HIGH** — Full server execution of external closed-source asset |
| **External Opaque Code** | `require(512475604)` (RorianBraviary helper) | `ServerStorage.ThirdParty.RorianBraviary.RBModule:L63` | **CRITICAL** — Live server execution on Anthian clothing shop open |
| **External Cloud Models** | `InsertService:LoadAsset(656180015/656169938)` (Heatran) & `664719910/664720287` (Diancie/Groudon) | `SDriver:L133`, `DataService:L542,583` | **MEDIUM** — Fails if Roblox asset permissions restrict creator `542926867` |
| **Missing Product ID** | `Assets.productId.LottoTicket` is `nil` | `PlayerDataService:L541` vs `Assets` (`0474`) | **LOW** — Dead DevProduct branch |
| **Colliding Product IDs** | All 7 `Assets.productId.RoPowers` entries = `1057673873` | `Assets:L102-111` + `PlayerDataService:L589-610` | **HIGH** — Single purchase activates all 7 Ro-Powers |
| **Mismatched Place IDs** | `Assets.placeId` (`5359699923`, `5471671498`, `5471699911`) vs active place `96084932696793` | `Assets:L8-12`, `Context:L2-8`, `Menu.RTD` | **HIGH** — RTD teleports leave `Pengujian Beta` to legacy fork places |
| **Mismatched Remotes** | `AdminPanel` client fires `BanPlayerEvent`/`UnBanPlayerEvent`/`KickPlayerEvent` vs server `BanEvent`/`UnbanEvent`/`KickEvent` | `Workspace.AdminPanel.*` (`0001`–`0008`) | **HIGH** — AdminPanel ban/kick buttons are completely broken |
| **Deleted/Deprecated External Assets** | `READ ME` (`0018`) confirms May 20, 2020 deletion of many audio/RotomGBC/sprite assets + deprecated `Thumbs/Avatar.ashx` | `0018.luau`, `Menu.TrainerCard` | **HIGH** — Requires full legal asset replacement on Bedrock |
| **Legacy Discord Webhooks** | `Network:L130` & `Snitchbot:L2` hardcoded webhook URLs | `0052.luau`, `0057.luau` | **HIGH** — Security hygiene & dead external telemetry |
