# COMPLETE SCRIPT INVENTORY (PHASE 2)

> **Verification Status:** `VERIFIED` — **735 / 735 scripts (100.00%)** extracted losslessly and verified byte-for-byte with SHA-256 hashes (`5,417,882` bytes, `145,340` lines, `0` unreadable).  
> **Full Machine-Readable Inventory:** [SCRIPT_INVENTORY.csv](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/03_SCRIPT_ANALYSIS/SCRIPT_INVENTORY.csv) (`735` rows, `SCR_0001`..`SCR_0735`).

---

## 1. Quantitative Breakdown

| Metric | Count | Notes |
|---|---:|---|
| **Total Scripts (`LuaSourceContainer`)** | **735** | 100.00% readable (`unreadable = 0`) |
| `ModuleScript` | **687** | Includes 470 `.Interact` NPC dialogue modules, 21 Data/BattleData tables, 59 `Plugins`, 46 `ServerModules`, 13 `RuntimeModules`, 8 `Utilities`, 5 `OwnerAdmin_Backups`, etc. |
| `LocalScript` | **33** | `StarterPlayerScripts`, `AdminPanel` GUI scripts, `ReplicatedFirst`, `StarterPack`, `StarterGui`, `StarterCharacterScripts`, `HD Admin`, `ThirdParty` |
| `Script` | **15** | `SDriver`, `AdminPanel`, `HD Admin.Settings.Loader`, `JoinBadgeScript`, `MetOwnerBadgeScript`, `ShutdownWarning` (disabled), doc scripts, legacy Stuff/Map scripts |
| **Total Lines of Code** | **145,340** | Including data tables and comments |
| **Total Source Bytes** | **5,417,882 B** | ~5.17 MiB pure Luau |
| **Disabled BaseScripts** | **10** | 7 `LocalScript`, 3 `Script` — all inspected (see Section 4) |

### Distribution by Service
| Service | Scripts | Bytes | Primary Code Categories |
|---|---:|---:|---|
| `ServerStorage` | 603 | 4,327,781 B | 470 `.Interact` modules, 59 client `Plugins`, 21 `BattleData`/`Data` tables, 13 `RuntimeModules`, 10 `Stuff`, 8 `Utilities`, 5 `OwnerAdmin_Backups`, 4 `src`, 4 `ThirdParty`, 3 `SubContexts`, 3 `Todo`, `Driver`, `Models`, `chunk52.Union.Script` |
| `ServerScriptService` | 56 | 796,267 B | 46 `ServerModules` (BattleEngine, PlayerDataService, DataService, DataPersistence, OwnerAdmin, etc.), 3 `Test`, 2 `SDriver`, 2 `OverhaulNotes`, 3 standalone Scripts |
| `StarterPlayer` | 39 | 215,567 B | 38 `StarterPlayerScripts` (custom Mitis `DoorAndCameraController`, `AmbientWorldMotion`, `Lunch`, `HD Icon Remover`, plus legacy/disabled Roblox camera & control scripts), 1 `StarterCharacterScripts` (`Health`) |
| `Workspace` | 26 | 50,733 B | 17 `AdminPanel` scripts, 7 `HD Admin` scripts, 2 documentation scripts (`READ ME VERY IMPORTANT  [DOCUMENTATION]`, `TODOLIST`) |
| `ReplicatedStorage` | 4 | 984 B | `Animation` + 3 `Models.NPCs.*.Interact` modules |
| `ReplicatedFirst` | 2 | 8,938 B | `Loading`, `Chat` |
| `StarterGui` | 2 | 1,207 B | `ScreenGui.Frame.Work`, `WalkThroughPlayers` |
| `StarterPack` | 2 | 16,258 B | `NoJump/Reset`, `AnimationOverload` |
| `Lighting` | 1 | 147 B | `Lighting.oof.naysayer.Interact` (anomalous model stored in Lighting) |

---

## 2. Top 30 Largest Scripts by Source Size

| ScriptID | Class | Lines | Bytes | Full Path |
|---|---|---:|---:|---|
| `SCR_0647` | `ModuleScript` | 14,320 | 561,663 | `ServerStorage.Plugins.Events` |
| `SCR_0118` | `ModuleScript` | 3,682 | 463,223 | `ServerStorage.Data.GifData` |
| `SCR_0102` | `ModuleScript` | 14,371 | 337,410 | `ServerStorage.BattleData.Movedex` |
| `SCR_0114` | `ModuleScript` | 755 | 259,233 | `ServerStorage.Data.LearnedMovesLiteral` |
| `SCR_0099` | `ModuleScript` | 1,051 | 233,382 | `ServerStorage.BattleData.Pokedex` |
| `SCR_0041` | `ModuleScript` | 4,968 | 162,727 | `ServerScriptService.ServerModules.BattleEngine` |
| `SCR_0106` | `ModuleScript` | 740 | 136,719 | `ServerStorage.Data.PokedexMisc` |
| `SCR_0116` | `ModuleScript` | 3,278 | 127,117 | `ServerStorage.Data.Trainers` |
| `SCR_0061` | `ModuleScript` | 4,281 | 122,482 | `ServerScriptService.ServerModules.PlayerDataService` |
| `SCR_0670` | `ModuleScript` | 4,277 | 122,252 | `ServerStorage.OwnerAdmin_Backups.PlayerDataService__ORIGINAL` |
| `SCR_0662` | `ModuleScript` | 2,411 | 99,547 | `ServerStorage.Plugins.Battle.Actions` |
| `SCR_0633` | `ModuleScript` | 2,964 | 91,495 | `ServerStorage.Plugins.Menu` |
| `SCR_0452` | `ModuleScript` | 2,541 | 85,559 | `ServerStorage.Stuff.PlayerChat` |
| `SCR_0616` | `ModuleScript` | 2,619 | 82,005 | `ServerStorage.Plugins.BattleGui` |
| `SCR_0103` | `ModuleScript` | 3,355 | 76,771 | `ServerStorage.BattleData.Items` |
| `SCR_0098` | `ModuleScript` | 2,989 | 76,321 | `ServerStorage.BattleData.Abilities` |
| `SCR_0654` | `ModuleScript` | 2,491 | 76,005 | `ServerStorage.Plugins.Battle` |
| `SCR_0117` | `ModuleScript` | 669 | 74,718 | `ServerStorage.Data.ItemMeta` |
| `SCR_0621` | `ModuleScript` | 1,475 | 50,955 | `ServerStorage.Plugins.NPCChat.InanimateInteract` |
| `SCR_0617` | `ModuleScript` | 1,700 | 50,472 | `ServerStorage.Plugins.BattleGui.MoveAnimations` |
| `SCR_0631` | `ModuleScript` | 1,655 | 49,732 | `ServerStorage.Plugins.PVP` |
| `SCR_0635` | `ModuleScript` | 1,652 | 49,238 | `ServerStorage.Plugins.Menu.Bag` |
| `SCR_0451` | `ModuleScript` | 1,607 | 47,768 | `ServerStorage.Stuff.PlayerList` |
| `SCR_0060` | `ModuleScript` | 1,515 | 45,167 | `ServerScriptService.ServerModules.ServerPokemon` |
| `SCR_0082` | `ModuleScript` | 1,021 | 43,974 | `ServerScriptService.ServerModules.OwnerAdmin.ClientUI` |
| `SCR_0044` | `ModuleScript` | 1,338 | 42,236 | `ServerScriptService.ServerModules.BattleEngine.BattlePokemon` |
| `SCR_0699` | `ModuleScript` | 1,433 | 41,468 | `StarterPlayer.StarterPlayerScripts.CameraScript.ClickToMove` |
| `SCR_0105` | `ModuleScript` | 1,465 | 38,086 | `ServerStorage.Data.Chunks` |
| `SCR_0638` | `ModuleScript` | 1,189 | 37,934 | `ServerStorage.Plugins.Menu.PC` |
| `SCR_0050` | `ModuleScript` | 1,088 | 34,844 | `ServerScriptService.ServerModules.DataService` |

---

## 3. Dynamic, Metaprogramming & Unusual Code Patterns (`VERIFIED`)

| Pattern | Script / Occurrence Count | Evidence & Technical Significance |
|---|---:|---|
| `require()` total calls | **332** | 2 numeric external asset requires (`3239236979` HD Admin, `512475604` RorianBraviary); 61 dynamic/computed path requires |
| `setmetatable` / `getmetatable` | **23 / 3** | OOP class prototypes (`Utilities.class`, `BattleEngine`, `ServerPokemon`, `PlayerData`, `BitBuffer`, `RoundedFrame`) |
| `_G` global table | **27 lines** | Cross-script global flags/hooks (see details below) |
| `shared` global table | **5 lines** | Shared runtime references |
| `getfenv` / `setfenv` | **3 lines** | Environment inspection/manipulation |
| `loadstring` | **0 lines** | Dynamic code execution check |
| Decimal-escaped / obfuscated strings | **1 lines** | Includes `\83\99\114\105\112\116\67\111\110\116\101\120\116` (`"ScriptContext"`) |
| `RunService.BindToRenderStep` / `RenderStepped` | **15 / 9** | Camera controllers (`DoorAndCameraController`, `CameraScript`), hoverboard/NPC/battle/sprite render loops |
| `game:BindToClose` | **1** | Server shutdown save flush |
| Hardcoded Discord Webhooks | **2 lines** | Legacy webhooks found in server scripts (tokens redacted in docs) |

### Specific Findings for `_G`, `shared`, `getfenv`, `loadstring`, Obfuscated Strings & Webhooks
- **`_G` (27 hits):**
  - `Workspace.AdminPanel:L7 -> _G.AdminList = {}`
  - `Workspace.AdminPanel:L8 -> _G.KickPlayerTopic = "KickPlayer"`
  - `Workspace.AdminPanel:L9 -> _G.ShutdownTopic = "Shutdown"`
  - `Workspace.AdminPanel:L12 -> table.insert(_G.AdminList,1,Admin.Value)`
  - `Workspace.AdminPanel:L29 -> if AdminModule.CheckAdmin(Player,_G.AdminList) then`
  - `Workspace.AdminPanel:L48 -> MessagingService:SubscribeAsync(_G.KickPlayerTopic,function(Message)`
  - `Workspace.AdminPanel:L58 -> MessagingService:SubscribeAsync(_G.ShutdownTopic,function(Message)`
  - `Workspace.AdminPanel.AdminModule:L18 -> if Player == nil or Adminmodule.CheckAdmin(Player,_G.AdminList) then`
  - `Workspace.AdminPanel.AdminModule:L31 -> MessagingService:PublishAsync(_G.KickPlayerTopic,KickTable)`
  - `Workspace.AdminPanel.AdminModule:L45 -> if Adminmodule.CheckAdmin(Player,_G.AdminList) then`
  - `Workspace.AdminPanel.AdminModule:L69 -> if not Adminmodule.CheckAdmin(Sender,_G.AdminList) then`
  - `Workspace.AdminPanel.AdminModule:L73 -> if Adminmodule.CheckAdmin(Player,_G.AdminList) then`
  - *(+15 additional hits recorded in `scratch/code_patterns_and_cycles.json`)*
- **`shared` (5 hits):**
  - `ServerScriptService.ServerModules.BattleEngine:L4061 -> if #other > 0 then -- exp shared pokemon`
  - `ServerStorage.Plugins.Battle.Actions:L533 -> addAction('The pokemon shared their pain!')`
  - `ServerStorage.Plugins.Battle.Actions:L1634 -> addAction(poke:getName() .. ' shared its power with the target!')`
  - `ServerStorage.Plugins.Battle.Actions:L1636 -> addAction(poke:getName() .. ' shared its guard with the target!')`
  - `ServerStorage.Plugins.Battle.Actions:L1675 -> addAction(ofpoke:getName() .. ' shared its ' .. Tools.getItem(args[4]).name .. ' with ' .. poke:getLowerName() .. '!')`
- **`getfenv/setfenv` (3 hits):**
  - `ServerScriptService.ServerModules.BattleEngine:L531 -> local selfBeforeCall = getfenv(fn)['self']`
  - `ServerScriptService.ServerModules.BattleEngine:L532 -> getfenv(fn)['self'] = obj`
  - `ServerScriptService.ServerModules.BattleEngine:L534 -> getfenv(fn)['self'] = selfBeforeCall`
- **`loadstring` (0 hits):**
  - `NOT FOUND` across all 735 scripts.
- **`obfuscated_escape` (1 hits):**
  - `ServerStorage.Plugins.Battle.Actions:L1935 -> pcall(function() game:GetService('\83\99\114\105\112\116\67\111\110\116\101\120\116').Name = tostring(os.time()-tick()/math.pi/math.exp(4.629)) end)`
- **`discord_webhook` (2 hits):**
  - `ServerScriptService.ServerModules.Network:L130 -> 'https://discordapp.com/api/webhooks/253213381601918976/<REDACTED>',`
  - `ServerScriptService.ServerModules.Snitchbot:L2 -> local channelURL = 'https://discordapp.com/api/webhooks/746045672968552560/<REDACTED>'`

---

## 4. Disabled Scripts Inventory (All 10 Disabled `BaseScript` Instances)

| ScriptID | Class | Lines | Bytes | Full Path | Status & Context |
|---|---|---:|---:|---|---|
| `SCR_0026` | `LocalScript` | 12 | 339 | `Workspace.HD Admin.ThumbnailCamera.LocalScript` | `Enabled = false` — Audited in Phase 11/13 (`LEGACY_SYSTEM_AUDIT.md`) |
| `SCR_0089` | `Script` | 42 | 1152 | `ServerScriptService.ShutdownWarning` | `Enabled = false` — Audited in Phase 11/13 (`LEGACY_SYSTEM_AUDIT.md`) |
| `SCR_0454` | `Script` | 55 | 1388 | `ServerStorage.Stuff.Lava v2.Script` | `Enabled = false` — Audited in Phase 11/13 (`LEGACY_SYSTEM_AUDIT.md`) |
| `SCR_0460` | `Script` | 33 | 739 | `ServerStorage.Stuff.icosahedron` | `Enabled = false` — Audited in Phase 11/13 (`LEGACY_SYSTEM_AUDIT.md`) |
| `SCR_0466` | `LocalScript` | 34 | 2386 | `ServerStorage.ThirdParty.RorianBraviary.RBModule.RorianBraviary.Transmitter` | `Enabled = false` — Audited in Phase 11/13 (`LEGACY_SYSTEM_AUDIT.md`) |
| `SCR_0467` | `LocalScript` | 33 | 2300 | `ServerStorage.ThirdParty.RorianBraviary.RBModule.SRorianBraviary.Transmitter` | `Enabled = false` — Audited in Phase 11/13 (`LEGACY_SYSTEM_AUDIT.md`) |
| `SCR_0698` | `LocalScript` | 227 | 6973 | `StarterPlayer.StarterPlayerScripts.CameraScript` | `Enabled = false` — Audited in Phase 11/13 (`LEGACY_SYSTEM_AUDIT.md`) |
| `SCR_0711` | `LocalScript` | 88 | 2572 | `StarterPlayer.StarterPlayerScripts.DisableCharacterCollision` | `Enabled = false` — Audited in Phase 11/13 (`LEGACY_SYSTEM_AUDIT.md`) |
| `SCR_0713` | `LocalScript` | 37 | 813 | `StarterPlayer.StarterPlayerScripts.R15 NoCollide` | `Enabled = false` — Audited in Phase 11/13 (`LEGACY_SYSTEM_AUDIT.md`) |
| `SCR_0716` | `LocalScript` | 321 | 10926 | `StarterPlayer.StarterPlayerScripts.[READ ME, OPEN ME] OLDMASTERCONTROL.ControlScript` | `Enabled = false` — Audited in Phase 11/13 (`LEGACY_SYSTEM_AUDIT.md`) |

---

## 5. Architecture of `.Interact` Scripts (470 Scripts across 63 Zones)
- `470` `ModuleScript` instances named `Interact` reside under `ServerStorage.MapChunks` (317), `ServerStorage.Indoors` (135), and `ServerStorage._LEGACY_MAP_BACKUP` (18), plus `3` under `ReplicatedStorage.Models.NPCs` and `1` under `Lighting.oof.naysayer`.
- Static scan across **100% of all 470 map/indoor/legacy `.Interact` scripts** confirmed they return pure dialogue string arrays/tables (0 executable functions or `require()` calls; the 4 hits on substring `"function"` were ordinary English words like `"functioning"` / `"functionality"` inside dialogue strings).
- Only **1 non-`.Interact` script** exists inside `MapChunks`/`Indoors`/`_LEGACY_MAP_BACKUP`: `SCR_0409` (`ServerStorage.MapChunks.chunk52.Union.Script`, 5 lines, 108 bytes).

## 6. Deep Per-Script & Subsystem Analysis Files
Detailed line-referenced analyses for every core script and subsystem are organized in `03_SCRIPT_ANALYSIS/SCRIPT_ANALYSIS/` and `05_SYSTEM_ARCHITECTURE/SYSTEM_DEEP_ANALYSIS/`.