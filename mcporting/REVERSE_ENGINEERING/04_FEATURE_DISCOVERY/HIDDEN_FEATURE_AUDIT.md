# HIDDEN FEATURE AUDIT (PHASE 11)

> **Verification Status:** `VERIFIED` — Discovered via full-codebase regex/AST sweeps, dynamic-require tracing, string-dispatch inspection, and line-by-line review of all 244 core scripts.

---

## 1. Hidden Features Without Standard Player UI (`VERIFIED`)

| # | Hidden Feature | Trigger Mechanism | Exact Evidence | Technical Behavior |
|---|---|---|---|---|
| 1 | **Owner `/skip` & `/skipintro` Chat Command** | Chat `/skip` or `/skipintro` as `game.CreatorId` or in Studio | `SDriver` (`0085.luau:L154-192`), `Events` (`0647.luau:L61`) | Completes `MeetJake`, `MeetParents`, `ChooseFirstPokemon`, `JakeBattle1`; sets `trainerName = 'AurS'`; grants untradable Lv.6 Mudkip (`shinyChance=20000`), 10 Master Balls, 1 Bronze Brick, 5 Poké Balls; teleports to Route 1 bridge |
| 2 | **Unauthenticated `GiveAurSArceus` Event** | Any client invoking `PDS:completeEvent('GiveAurSArceus')` | `PlayerEvents` (`0056.luau:L261-274`), `ServerPokemon` (`0060:L122`) | Grants Lv.100 6×31 IV Arceus with `cheatSpeed = 999` that bypasses `isIllegal()`. Not in `indexToEvent`, so repeatable every session! |
| 3 | **Hidden `OwnerAdmin` Button & 43-Command Panel** | `Menu.Options` queries `OwnerAdmin:hello`; visible only to `UserId == 542926867` | `Menu.Options` (`0636:L337-361`), `OwnerAdmin` (`0066`–`0082`) | Dynamically downloads `OwnerAdmin.ClientUI` (1,021L) with 43 commands across Pokemon, Moves, Items, Economy, Quests, Player, World, Extras + live Inspector & Audit Log |
| 4 | **Developer Hotkeys `p`, `b`, `t`** | Keyboard presses by hardcoded `debug` accounts (`tbradm`, `lando64000`, `Player`, `Player1`, `Our_Hero`) | `Driver` (`0610.luau:L20,382-399`) | `p` calls `PDS:pdc` (daycare dump) & boots PC; `b` prints battle `queryState`; `t` executes `ServerScriptService.Test.TestFunction` |
| 5 | **Silvent `chunk3` Porygon PC Easter Egg** | Clicking hidden trigger inside Silvent PC (desktop only) | `Menu.PC` (`0638`), `Events` (`0647`) | Triggers `PCPorygonEncountered` (`indexToEvent #5`) encounter; inaccessible on touch devices |
| 6 | **30 Honeypot Remotes + `_p` Metatable Proxy Trap** | Firing legacy `ReplicatedStorage.Remote/*` or `require(Plugins)` | `Network` (`0052:L45-58`), `Driver` (`0610:L96-130`) | Silently logs exploit attempts + full stack trace to `DataStore('Doc').Reports` |
| 7 | **Obfuscated `ScriptContext` Client Rename** | Executed inside `Battle.Actions` | `Plugins.Battle.Actions` (`0662:L1935`) | `game:GetService('\83\99\114\105\112\116\67\111\110\116\101\120\116').Name = tostring(os.time()-tick()/...)` to confuse naive script dumpers |
| 8 | **Hidden `ServerStorage.MapChunks.HoverTest` Chunk** | Loaded only via `PlaySoloAssistant` `testPoint = -10` | `PlaySoloAssistant` (`0036:L251-253`) | Dedicated hoverboard test track chunk hidden in `ServerStorage.MapChunks` |
| 9 | **Hidden `HD Admin` Chat Commands (`!`)** | Prefix `!` chat commands & Cmdbar (despite `HD Icon Remover` hiding topbar button!) | `Workspace.HD Admin.Settings` (`0021`), `HD Icon Remover` (`0714`) | Legacy ranks still active for `"FunTools"` (HeadAdmin), `"minecraf_d"` (Mod), GamePass `11019625` (VIP) |
| 10 | **Studio Local Save Override (`Lighting.TestData` / `TestPC`)** | Running inside Roblox Studio (`RunService:IsStudio()`) | `DataPersistence` (`0039:L42-91`) | Silently bypasses all cloud DataStores and reads/writes `StringValue`s in `Lighting` |
| 11 | **Elemental Monkey Conditional Spawn (`chunk14`)** | Entering `chunk14` rolls `1/5` chance matching lead Pokémon's Grass/Fire/Water type | `DataService` (`0050:L892-920`) | Dynamically spawns Pansage, Pansear, or Panpour in `chunk14` |
| 12 | **Secret `Unown O-P-E-N` Party Key for Diancie (`chunk41`)** | Holding Unown (`#201`) formes `o`, `p`, `e`, `n` in party | `PlayerDataService:hasJKey` (`0061:L3135-3145`), `DataService` (`0050:L880`) | Sets `flags.hasjkey`, completes `OpenJDoor`, unlocks Diancie chamber in `chunk41` (also requires Badge 6) |
| 13 | **Helix Fossil Easter Egg & Unescapable Town Loop** | Interacting inside `RotomGBC` Lavender Town cutscene (desktop only) | `RuntimeModules.RotomGBC` (`0440`–`0444`) | Gen 1 *Pokémon Yellow* homage with custom collision loop |
| 14 | **Studio `PlaySoloAssistant` 47 Teleport TestPoints & `db_btl`** | Studio PlaySolo execution | `Test.PlaySoloAssistant` (`0036`), `Test.TestFunction` (`0034`) | 47 instant story/map jump points + seeded 42-Pokémon `TestPlayerData` + fake SpectateBoard spawner |
| 15 | **Modded Free-Spin / Battery Boosts** | Triggering `PBSIntro` or buying `UMV1/3` / `PBSpins1/5/10` | `PlayerEvents` (`0056:L247`), `PlayerDataService` (`0061:L551-579`) | `PBSIntro` awards **+100 spins** (NPC says 3); `UMV1`/`3`/`6` all grant **6** batteries; `PBSpins1/5/10` grant **5/10/50** spins |

---

## 2. Dynamic Dispatch & Runtime Object Generation Systems (`VERIFIED`)
1. **Runtime Framework Injection (`SDriver` -> `_f`, `Driver` -> `_p`):** Dynamically installs all `ServerModules` and `Plugins` into shared service-locator tables, then destroys client `Plugins` and `Utilities` ModuleScripts from `PlayerGui`.
2. **Dynamic `getfenv` Callback Binding (`BattleEngine:L531-534`):** Injects `self` dynamically into Showdown hook functions inside `Abilities`, `Movedex`, `Items`, and `Statuses`.
3. **String-Based RPC Dispatchers:**
   - `PDS` (`PlayerDataService`): `publicFns[fnName]` (77 methods) & `publicEvents[fnName]` (8 methods).
   - `BattleFunction` (11 verbs) & `BattleEvent` (7 C→S verbs + pipe-delimited S→C Showdown stream).
   - `OwnerAdmin.Registry`: dynamically scans `OwnerAdmin.Commands.*` folder children to register all 43 commands by string key.
   - `Plugins.Events`: dynamic chunk/door naming conventions (`onLoad_<chunkId>`, `onBeforeEnter_<roomId>`, `onDoorFocused_<doorId>`).
   - `DataRequest`: dynamic `RuntimeModules` loader (`DataManager:loadModule(name)`).
4. **Bounded Negative Search for Malware ("Fake Admin Gamepass Popup" in `0018.luau:L55-58`):**
   - Swept **100% of all 735 scripts** (`145,340` lines) for `MarketplaceService`, `Prompt*Purchase`, `InsertService`, `HttpService`, `loadstring`, and numeric `require()`.
   - **Result:** `NOT FOUND` in any local script source. The only opaque external code vectors remain `require(3239236979)` (`HD Admin.Settings.Loader`, paired with `VIP` GamePass `11019625` in `HD Admin.Settings`) and `require(512475604)` (`ThirdParty.RorianBraviary.RBModule`), both logged as `EXTERNAL` / `UNKNOWN`.
