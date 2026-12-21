# CONDITIONAL FEATURE AUDIT (PHASE 11)

> **Verification Status:** `VERIFIED` — Every condition below is tied to exact source code predicates.

---

## 1. Time-Based & Calendar-Based Features (`VERIFIED`)
| Feature | Condition | Evidence |
|---|---|---|
| **Day / Night Cycle & Evolutions** | Day strictly `06:30 < t < 17:50`, Night `17:50..06:30` (`30×` real-time = 48 real min/day; overridable via `_f.OwnerAdminTimeOverride`) | `SDriver:L47-50`, `Misc:L430-449`, `Data.Evolution(time_of_day)` |
| **Friday Drifloon (`isDinWM`)** | Weekday == Friday AND `Date:getWeekId() > lastDrifloonEncounterWeek` (CDT, epoch `2015-10-24`) | `PlayerDataService:L3219-3223`, `Date:L3-8` |
| **Tuesday Trubbish (`isTinD`)** | Weekday == Tuesday AND `Date:getWeekId() > lastTrubbishEncounterWeek` | `PlayerDataService:L3225-3229` |
| **Daily Free Honey (`getHoney`)** | `Date:getDayId() > lastHoneyGivenDay` | `PlayerDataService:L3171-3175` |
| **Honey Tree Spawn & Expiry** | Active after `1h` (`3600s`) -> Teddiursa (`#216`) or chunk15 HoneyTree roll; expires after `24h` (`86400s`) | `PlayerDataService:L3147-3167,3196-3217` |
| **Rotating Poké Ball Emporium Stock** | 7 weekday pools (`Sun..Sat`) of 2–3 custom Type Balls each (`$2,000`) | `GetShop:L37-86` |
| **Foxy's Lucky Lotto Prizes** | 7 weekday × 5 award-level prize matrix (Saturday Lv.4 = Master Ball) | `PlayerDataService:L3235-3467` |
| **PvP BP/ELO Pairwise Cooldown** | `3,600s` (1 hour) between same pair in `PVPHourBattleHistoryV3` | `DataPersistence:L213-241` |
| **Ro-Power Timers** | `3,600s` duration; `-20s` soft-reset deduction on load | `PlayerDataService:L157,1764` |
| **Get Unstuck Cooldown** | `180s` between uses (`lastUnstuckTick`) | `Menu.Options`, `PlayerDataService:L4186` |

## 2. Badge, Story Event & Progression-Gated Features (`VERIFIED`)
| Gate Condition | Unlocked Content / Behavior | Evidence |
|---|---|---|
| `Badge 1` (`badges[1]`) | HM01 Cut (`getCutter`), Mart Tier 1 items | `PlayerDataService:L359`, `GetShop:L242` |
| `Badge 2` / `3` / `4` / `5` | Mart Tiers 2/3/4/5; **Badge 4** unlocks HM02 `Fly` (`MovesOutsideBattle`, 14 cities); **Badge 5** unlocks HM05 `Rock Smash` (`getSmasher`) | `GetShop:L244-256`, `PlayerDataService:L370`, `MovesOutsideBattle` |
| `Badge 6` (`badges[6]`) | HM06 `Rock Climb` (`getClimber`); server anti-exploit chunk gate for `chunk40` (Heatran), `chunk41` (Diancie, + `OpenJDoor`), `chunk44` (Beast Trio) | `PlayerDataService:L386`, `DataService:L870-891` |
| `completedEvents.ReceivedRTD` | Enables RTD teleportation menu (post-Gym 1) | `Menu.RTD`, `PlayerDataService` |
| `completedEvents.RunningShoesGiven` | Unlocks 26 studs/s sprint | `Plugins.RunningShoes` |
| `completedEvents.DamBusted` | Unlocks UMV Underwater Mining (`PDS:dive`) | `PlayerDataService:L2909` |
| `completedEvents.hasHoverboard` | Enables hoverboard mounting (bypassable via `setHoverboard('Basic ...')` bug!) | `PlayerDataService:L2268`, `Plugins.Hoverboard` |
| `Dex Owned >= 100 / 250 / 400 / 550` | Awards 4 Pokédex completion Roblox badges; increases Critical Capture multiplier $m$ (`0 -> 2.5`) | `PlayerDataService:L1584`, `BattleEngine:L4236` |

## 3. Item, Party-Composition & Location-Gated Features (`VERIFIED`)
| Condition | Unlocked Content / Behavior | Evidence |
|---|---|---|
| Bag has `gracidea` | Spawns Shaymin in `chunk17` | `DataService:L831` |
| Bag has `oldrod` / `umvbattery` / `oddkeystone` / `skytrainpass` / `pokeflute` | Fishing, UMV dive, Spiritomb/keystone, Sky Train, Snorlax wake | `PlayerDataService:L2324,2818,2909,3112-3122` |
| Party has Unown `o`,`p`,`e`,`n` | Unlocks Diancie door (`hasJKey` -> `OpenJDoor`) | `PlayerDataService:L3135-3145` |
| Party has Tornadus (`#641`) + Thundurus (`#642`) | Spawns Landorus instead of duo in `chunk37` (`flags.landorusEnabled`) | `DataService:L855-869` |
| Party has 5 unique Flabébé-line flower formes | Greenhouse NPC awards `gracidea` | `PlayerDataService:L3486-3515` |
| Party has Ekans (`#23`) | Trade for `pokeflute` (`GiveEkans`; sets `gsEkans` if shiny) | `PlayerDataService:L3517-3531` |
| Party has Rotom | Unlocks appliance forme motorization (`hasRTM`, `motorize`) | `PlayerDataService:L3124,3533-3608` |
| Party lead type (Grass/Fire/Water) | `1/5` roll spawns Pansage/Pansear/Panpour in `chunk14` | `DataService:L892-920` |
| Party lead ability (`Synchronize`, `Suction Cups`, `Flame Body`/`Magma Armor`) | 50% nature copy, 100% fishing bite, 2× egg cycle speed | `ServerPokemon`, `Plugins.Fishing`, `PlayerDataService:L868` |
| Shiny Gengar + `gengariteh` | Custom Halloween Mega Gengar palette | `BattleEngine.Extension`, `BattleData.Items` |
| Location (`chunk` / `location_id`) | Moss Rock / Magnetic Field evolutions (`Ice Rock` unimplemented); Dark caves (`IsDark`), Rain (`Raining`), No-Fly (`NoFly`) | `Data.Evolution`, `Data.Chunks` |

## 4. Context, Device, Permission & Environment-Gated Features (`VERIFIED`)
| Condition | Effect | Evidence |
|---|---|---|
| **`PlaceId` (`ServerModules.Context`)** | `5471671498` -> `'battle'` (Colosseum + 2v2Board + SpectateBoard); `5471699911` -> `'trade'` (Trade Resort + Hatch); any other (incl. `96084932696793`) -> `'adventure'` (destroys `SubContexts`) | `Context` (`0063.luau:L1-66`) |
| **`UserId < 1` (Guests)** | Kicked in `'battle'`/`'trade'`, blocked from RTD, blocked from DataStore saving | `Context:L54`, `DataPersistence:L113`, `Menu.RTD` |
| **Touch / Phone Device** | `isPhone()` (`X <= 640`) hides `PlayerList`; `isTouchDevice()` **skips `RotomGBC` cutscene** & locks Silvent Porygon easter egg; `UserInputService:GetDeviceGravity()` required for Inkay evolution | `Driver:L356`, `Events:L6189`, `ServerPokemon` |
| **`RunService:IsStudio()`** | Activates `Lighting.TestData`/`TestPC` local saves, `PlaySoloAssistant`, `/skip`, disables `Banned` list & `DocIllegal` logging | `DataPersistence:L42`, `Driver:L213`, `SDriver:L157`, `Notification:L38` |
| **Hardcoded Identity Checks (9 Separate Surfaces)** | `542926867` (`OwnerAdmin`), `game.CreatorId` (`/skip`), `1084073`/`1123551` (`tbradm`/`lando64000` debug keys & `pdc`), `6803112` (`Assets` test override), `22875524` (`MetOwnerBadgeScript`), `31` staff badge UserIds, `FunTools`/`minecraf_d` (`HD Admin`), `Workspace.AdminPanel.Admins` | D1 & D6 dossiers |
| **GamePass Ownership (8 Passes)** | `MoreBoxes` (8→50 PC boxes), `ExpShare`, `ShinyCharm` (`/2`), `AbilityCharm` (`1/256` HA), `OvalCharm` (boosted breed + `0.85×` egg cycles), `StatViewer` (IV/EV view), `RoamingCharm`, `ThreeStamps` (1→3 stamps/mon) | `Assets.passId`, `PlayerDataService` |
