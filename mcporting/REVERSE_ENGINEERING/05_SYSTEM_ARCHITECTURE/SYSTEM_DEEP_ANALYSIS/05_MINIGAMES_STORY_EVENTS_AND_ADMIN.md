# SYSTEM DEEP ANALYSIS 05: STORY CAMPAIGN, MINIGAMES, GYMS & ADMIN SYSTEMS

## A. Purpose
Orchestrate the 8-Gym Team Eclipse story campaign, side quests, minigames (Underwater Mining, Poké Ball Stamps, Rotom GBC, Gym Puzzles, Desert Castle `PuzzleJ`, RorianBraviary), and all administrative/moderation/developer tools.

## B. Entry Point
- **Story/Quests:** `Plugins.Intro` (`SCR_0622`), `Plugins.Events` (`SCR_0647`, 14,320L), `ServerModules.PlayerEvents` (`SCR_0056`, 116 keys), `InanimateInteract` (`SCR_0621`, 41 handlers).
- **Minigames:** Cloned on demand via `DataManager:loadModule` (`RuntimeModules.{Mining,PBStamps,RotomGBC,Gym3Puzzle,Gym5,Gym6,PuzzleJ}`) or `SDriver` (`RorianBraviary`).
- **Admin:** `Menu.Options` -> `OwnerAdmin` (`SCR_0066`–`0082`); `Workspace.AdminPanel` (`SCR_0001`); `Workspace.HD Admin.Settings.Loader` (`SCR_0022`); `SDriver` `/skip` (`SCR_0085:L154`).

## C. Dependencies
`PlayerDataService` (`indexToEvent` 104 events), `MiningService` + `Items` (54), `PBStamps.StampData` (832 stamps), `Data.Chunks`, `Data.Trainers`, `ServerModules.Misc` (`ToggleSubmarine`, `_f.OwnerAdminTimeOverride`), `Workspace.AdminPanel.*`, `Workspace.HD Admin.*`, `Snitchbot`, `MessagingService`, external `require(3239236979)` & `require(512475604)`.

## D. Data Flow
- **Story:** Client cutscenes/NPCs call `PDS:completeEvent(name, ...)` -> server validates prerequisites in `PlayerEvents[name]` -> grants rewards/badges/Pokémon -> sets `completedEvents[name] = true` -> posts `eventCompleted`.
- **Mining:** `PDS:dive` -> consumes `umvbattery` -> `ToggleSubmarine(true)` -> `MiningService` generates `14×10` grid -> client digs (Drill=1, Dynamite=2, collapse at 50) -> `PDS:finishDig` validates uncovered shapes and awards items.
- **PB Stamps:** `PDS:spinForStamp` rolls weighted 5-tier table (`48/33/10/6/3%`), appends to `pbStamps`, autosaves; `setStamps` validates inventory conservation & `ThreeStamps` pass limit (1 vs 3).
- **OwnerAdmin:** `OwnerAdmin:hello` -> `getUI` -> `catalog` -> `exec(cmdId, params)` -> `Permissions` (`542926867`) -> `Validator` (13 types) -> `Registry` (43 commands) -> `AuditLog`.

## E. Logic Flow
- **Campaign Coverage:** Covers Mitis Town -> Silvent (Gym 1) -> Brimber (Gym 2) -> Rosecove (Gym 3) -> Anthian (Gym 4 + Mining + PB Stamps + Lotto + RorianBraviary) -> Aredia (Gym 5 + Victini `PuzzleJ`) -> Fluoruma (Gym 6 + Shaymin/Heatran/Diancie/Beasts) -> Frostveil (Gym 7) -> Port Decca & Crescent Town (Gym 8a–k + Cresselia + Mew).
- **Known Broken Story Beats (`VERIFIED`):** `onLoad_chunk43` commented out (skips Route 14 Jake-Eclipse); `TessAfterGym` not in `indexToEvent` (replays every session); `onLoad_chunk52` checks `vPortDecca` instead of `vPortDe`; `ShipTickets` double-`s` typo + lowercase `:say`; `onLoad_chunk55` BoatMan trapped in `viaBoat`; `ReleaseMew` `Vector3.new(pos)` evaluates to `(0,0,0)`.
- **RotomGBC:** Skipped completely on touch devices (`not Utilities.isTouchDevice()`).
- **Admin Fragmentation:** 9 disconnected privilege systems coexist; `OwnerAdmin` is clean & strictly locked to `542926867`, while `AdminPanel` is severely broken and `HD Admin` retains legacy admins (`FunTools`, `minecraf_d`, VIP pass `11019625`).

## F. State Management
- Story flags in `PlayerData.completedEvents` (104 persisted, 12 unserialized); `RotomBit0..2` encode 3-bit integer `0..7`.
- Mining session in `pd.mineSession` (`MAX_MINES_PER_SESSION = 17`).
- `OwnerAdmin.AuditLog` stores bounded in-memory command audit entries.
- **BUG (`RorianBraviary`):** 4 server-wide globals (`ResultsPerPage`, `Page`, `KeyWord`, `Category`) shared across all players!

## G. Event Flow
`PDS:completeEvent`, `eventCompleted`, `SkipToBridge`, `PDS:dive/nextDig/finishDig`, `ToggleSubmarine`, `PDS:spinForStamp/setStamps`, `uPBSpins`, `RorianBraviary`, `OwnerAdmin`, `AdminPanel` (`MessagingService` `KickPlayer`/`Shutdown`).

## H. Validation & Security
- **CRITICAL EXPLOITS:** `PlayerEvents.GiveAurSArceus` (unauthenticated Lv.100 6×31 IV `cheatSpeed=999` Arceus); client-callable reward events (`BeatenOgre` 2 Master Balls, `BeatCyn`, `BeatenAniva`, `GivenCubchoo`, `GivenRCoffee`, `GSBallObtained`, `Eevee2Awarded`, `BoatIntro`, `GetCut`); `RorianBraviary` `require(512475604)` + unescaped Lua `:match` regex DoS + ignored `plyr` + 30Hz `SizeChange` flood; `AdminPanel` username auth + arbitrary DataStore corruption.
- **STRONG SECURITY:** `OwnerAdmin` strictly re-verifies `UserId == 542926867` on every server action and runs typed `Validator` checks.

## I. Failure Handling
- Mining resurface mutates `MinePoints` during `pairs` iteration (bug `0445:L656-658`).
- `VoltorbFlip` (`Stuff`) crashes immediately on `tile.Image == Backfaces[false]`.
- `OwnerAdmin` wraps command execution in `pcall` and returns structured `{ok, message}`.

## J. Persistence
104 `indexToEvent` bits, `pbStamps` array, `stampSpins`, earned items/Pokémon persist in `PlayerDataV1`; `AdminPanel` writes to `BannedPlayers` and arbitrary DataStores; `OwnerAdmin` audit log is RAM-only.

## K. Output
Story progression, badges, legendaries, fossils/plates/shards, decorative Poké Ball stamps, and live owner administration mutations.

## L. Related Systems
`PlayerDataService`, `DataService`, `BattleEngine`, `Plugins.Chunk`, `Plugins.Menu.Options`, `SDriver`.
