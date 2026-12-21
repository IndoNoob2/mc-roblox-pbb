# D1 Technical Dossier: Core Architecture, Boot, Framework, Persistence, DataService, PlayerDataService & Network

- **Target Place**: `Pengujian Beta` (PlaceId `96084932696793`)
- **Partition**: `D1_CORE_PERSISTENCE_NET` (**37 scripts**, **13,341 total lines** across `scratch/scripts/*.luau`, 100% read line-by-line)
- **Epistemic Tag Legend**: `VERIFIED` (directly observed in source), `PARTIALLY VERIFIED` (observed in D1, depends on other partitions for full context), `INFERRED` (deduced from observed patterns), `UNKNOWN`, `NOT FOUND` (explicitly searched/checked across all 37 D1 scripts and absent).
- **Source Provenance Note (`VERIFIED`)**: This codebase is a modified community revival fork of **Pokémon Brick Bronze** (originally by tbradm & lando64000), containing multiple historical layers:
  1. Original PBB "Overhaul" (`OVH`) server-authoritative MVC rewrite by `tbradm` (`0083.luau`, `0061.luau`).
  2. Community fan-continuation additions (Gyms 7–8, Frostveil, Port Decca, Crescent Town, Lotto/Ticket system, Cresselia/Mew, `bpstore`, `Funzy 9999` shouts) (`0050.luau:843-848`, `0054.luau:96,101`, `0061.luau:3235-3467,3696-3717`, `0062.luau:156-185`).
  3. 2020 open-source backup & asset-reupload release by `mrbobbilly` (dated `7/19/2020`, referencing `AdminPanel`) (`0018.luau:1-62`, `0019.luau:4`).
  4. Modern Luau / `Pengujian Beta` owner patches: `[OwnerAdmin]` hooks (`_f.OwnerAdminTimeOverride`, `_f.PlayerEventIndex`), owner `/skip` & `/skipintro` chat command (`trainerName = 'AurS'`), `Utilities.promptTextInput` modal (`UICorner`), `task.spawn` in `DataManager:preload`, modern audio IDs (`126156483544697`, `140125260739338`) (`0085.luau:154-192`, `0054.luau:437`, `0061.luau:3721`, `0090.luau:925-1112`, `0613.luau:494`, `0028.luau:292`, `0474.luau:4`).

---

## 1. Embedded Developer Documentation & Notes

### 1.1 `Workspace.READ ME VERY IMPORTANT  [DOCUMENTATION]` (`0018.luau`, 777L) [`VERIFIED`]
- **Author & Date**: `mrbobbilly` (`mrbobbilly#9131`), dated `7/19/2020` (`0018.luau:1,86`).
- **Key Operational & Provenance Claims (`0018.luau:1-62`)**:
  - Mega Pokémon back sprite animations in `GifData` are misaligned (`nFrames`, `fWidth`, `fHeight`, `framesPerRow` alignment issues; author gave up fixing them) (`0018.luau:4-7`).
  - Recommends reconstructing missing sprites via `http://play.pokemonshowdown.com/sprites/xyani/`, `http://play.pokemonshowdown.com/sprites/xyani-back/`, and `https://ezgif.com/gif-to-sprite` (`0018.luau:12-18`).
  - Notes that original developers (`Lando/tbradm`) deleted a large wave of Roblox assets on **May 20, 2020**; `mrbobbilly` backed up/reuploaded ~90% of decals/textures (~1/4 of `GifData` sprites) but could not reupload audios due to Robux cost (`0018.luau:23-38,83,667`).
  - Documents installing `Workspace.AdminPanel` (DataStore-backed kick/ban/shutdown; admin configured via `Admins.Admin.Value`) (`0018.luau:50-53`).
  - **SECURITY WARNING in doc (`0018.luau:55-58`)**: Explicitly warns about a **"fake admin gamepass pop up ... it's a virus and I have no clue where it's located"** still present somewhere in the place (not located in D1 scripts — flag for D5/D6 audit!).
- **Asset Reference Catalog (`0018.luau:101-777`)**:
  - Lists original vs reuploaded Roblox library URLs across `ReplicatedFirst` (Intro music `288679016` / `594478911`, Loading icons `5219094385`, `5121651632`), `ReplicatedStorage` (NPC shirts/pants for Eclipse Admin, Leader Chad/Quentin/Sebastian, Bug Catcher, Camper, Dad, Jake, Jake's Dad/Mom, Lass, Linda, Pokemart Guy, Mom, Nurse, Old Lady/Man, Picnicker, Prof. Cyprus, Rich Boy, Student, Tess; Preload audio `292244949`, `257152251`, `534995636`), `ServerScriptService` (`BattleEngine` `380888758`, `BattleEloManager` crowns `5267082749`/`5267085254`/`5267086952`, `2v2Board` locks `335296862`/`5267100735`/`5267102890`, `DataService` cries 1–15 + Eclipse logo `5226446131` & grunt battle themes `435781330`/`435782001`), and `ServerStorage` (all city/route/gym music IDs, `Trainers` Eyes Meet themes, `Gym 5` pickaxe/shovel, `Mining` sprite sheets/icons, `PBStamps` UI & `StampData` sheets, `RotomGBC` noted as all images deleted except DPad `5267746574`, `src.Assets` place links `1459542529`/`5226417406`/`5226412639`, `UsableItemClient` Level Up `287531241`, `Avenir` font attempt `5224266569`).
  - Points out editable config spots: `Misc` shouts (`0018.luau:329`), `PlayerDataService` line 1585 name-tag icons (`0018.luau:335`), `ServerPokemon` line 24 illegal-Pokémon whitelist (`0018.luau:341`), and `src.Assets` animations/gamepasses/devproducts (`0018.luau:638-643`).

### 1.2 `Workspace.TODOLIST` (`0019.luau`, 26L) [`VERIFIED`]
- Dated `7/19/2020`, notes frustration with broken Mega back sprites and specifically lists: `abomasnow mega back`, `blastoise mega back`, `aggron`, `hoopa`, `volcanion` (`0019.luau:1-26`).

### 1.3 `ServerScriptService.OverhaulNotes` (`0083.luau`, 40L) [`VERIFIED`]
- Original PBB developer architectural notes (`OVH`):
  - **Architecture Goal**: *"New MVC structure where the Model is held on the Server"* (`0083.luau:5`).
  - **TODO items (`0083.luau:11-18`)**: Move all bans to server; `[Done]` shrink Battle requests by omitting side data until player clicks Pokémon (except `BattleGui:switchPokemon`); new illegal Pokémon check; Money/BP check.
  - **Egg Icon Threshold Migration (`0083.luau:20-37`)**:
    - 11-bit icon serialization (`0..2047`). Previously egg threshold was `1000`; raised to **`1450`** (leaving room for 436 more mons after Gen 7 ends at 1014, and 148 more eggs after 449 egg icons including cracks + fossilized egg).
    - Required edits listed: `PlayerDataService` (PC version 5 migration `+450`), `ServerPokemon`, `_p.Pokemon`, `Menu.PC`, `TradeGui`.

### 1.4 `ServerScriptService.OverhaulNotes.Structure notes` (`0084.luau`, 123L) [`VERIFIED`]
- Wire-format specification of server-to-client DTOs after the MVC overhaul:
  - **`etc` (loaded player data)**: `completedEvents` (`enableRTD`, `enableRun`), `repel`, `options`, `newGameFlag`, `location`, `daycareHasPokemon` (`0084.luau:3-11`).
  - **Party Pokémon DTO**: `nickname`, `icon` (stops here if egg), then `level`, `hp`, `maxhp`, `itemIcon`, `gender`, `usableMovesOutsideBattle`, `status` (`0084.luau:16-27`).
  - **Summary Pokémon DTO**: `egg`, `eggCycles < 5`, `eggCycles < 10`, `fossilEgg`, `eggIcon` (stops if egg); otherwise battle overrides (`statsOverride`, `spriteOverride`, `abilityOverride`, `typesOverride`), `num`, `nickname`, `name`, `status`, `hp`, `maxhp`, `hideXP`, `stats`, `level`, `nature`, `itemName`, ability, XP fields (`experience`, `expToNextLevel`, `expProgressRatio`), `gender`, `spriteData [cry]`, `shiny`, `types`, `ot`/`id`, `characteristic`, `moves` (`desc`, `category`, `basePower`, `accuracy`, `pp`, `maxpp`, `type`), and EV/IV viewer payload (`evProgressPercent`, `baseTriSize`, `evTriSize`, plus `basestats`, `ivs`, `evs` if pass owned) (`0084.luau:34-96`).
  - **Bag Item DTO**: `icon`, `quantity`, `name`, `description`, `canUse`, `sellPrice`, `battleKind` (`0084.luau:102-111`).

---

## 2. Server & Client Boot / Framework Architecture

### 2.1 Server Boot Sequence (`ServerScriptService.SDriver` `0085.luau` -> `SFramework` `0086.luau`) [`VERIFIED`]

```mermaid
flowchart TD
    A["SDriver.luau (0085) starts"] --> B["World Prep: move workspace.gym6 & workspace.chunk* -> ServerStorage.MapChunks"]
    B --> C["Reparent MapChunks.Regions/* -> MapChunks/<chunk>/Regions"]
    C --> D["Hide workspace.SpawnBox parts (Transparency=1); set CustomPhysicalProperties(1,0.3,0.5) on all ServerStorage BaseParts"]
    D --> E["Reparent SFramework (0086) -> ServerScriptService; _f = require(SFramework)"]
    E --> F["Attach _f.Utilities, _f.BitBuffer, _f.levelCap=80, _f.isDay(), _f.safelyGetDataStore, _f.safelyGetOrderedDataStore"]
    F --> G["Ordered Install (reparent -> SFramework, require): Network -> Context -> DataService -> Elo -> BattleEngine"]
    G --> H["Install UsableItemsServer -> _f.UsableItems; Init _f.PBStamps"]
    H --> I["Loop remaining ModuleScripts in ServerModules: Notification, DataPersistence, Marketplace, Date, Misc, PCService, PlayerEvents, Snitchbot, MiningService, ServerPokemon, PlayerDataService, OwnerAdmin, TradeManager"]
    I --> J["pcall bind RorianBraviary RPC; async InsertService:LoadAsset Heatran (656180015 / 656169938)"]
    J --> K["Connect PlayerAdded -> Owner/Studio /skip & /skipintro chat hook"]
```

1. **World & Storage Launch Prep (`0085.luau:4-36`)**:
   - Moves `workspace.gym6` and any `workspace` child matching `^chunk%d+` into `ServerStorage.MapChunks` (`0085.luau:7-14`).
   - Moves each child of `ServerStorage.MapChunks.Regions` into its matching chunk model renamed `'Regions'` (`0085.luau:17-23`).
   - Sets `Transparency = 1.0` on all children of `workspace.SpawnBox` (`0085.luau:26-28`).
   - Sets `CustomPhysicalProperties = PhysicalProperties.new(1, 0.3, 0.5)` (legacy physics) on every `BasePart` descendant of `ServerStorage` (`0085.luau:31-36`).
2. **Framework `_f` Bootstrap (`0085.luau:38-88`, `0086.luau:1`)**:
   - `SFramework` (`0086.luau:1`) is literally `return {}`; it is moved from `SDriver.SFramework` to `ServerScriptService.SFramework` so all installed modules call `local _f = require(script.Parent)` (`0085.luau:40-43`).
   - Populates globals on `_f`:
     - `_f.Utilities = require(storage:WaitForChild('Utilities'))` (`0085.luau:44`)
     - `_f.BitBuffer = require(storage:WaitForChild('Plugins'):WaitForChild('BitBuffer'))` (`0085.luau:45`)
     - `_f.levelCap = 80` (`0085.luau:46`)
     - `_f.isDay()` — Day is strictly `06:30 < min < 17:50` (`min > 6.5*60 and min < (17+5/6)*60`), Night is `17:50` to `06:30` inclusive (`0085.luau:47-50`).
     - `_f.safelyGetDataStore(n, s)` & `_f.safelyGetOrderedDataStore(n, s)` — returns a `fakeDataStore` stub (whose read/write methods error and `OnUpdate` is a no-op) if running in an unpublished/local Studio place (`0085.luau:52-88`).
3. **Module Installation Order (`0085.luau:90-115`)**:
   - `install(module, name)` reparents `module` into `SFramework` (`ServerScriptService.SFramework.<Name>`) and assigns `_f[module.Name] = require(module)` (`0085.luau:90-95`).
   - **Strict pre-ordered installs**: `Network`, `Context`, `DataService`, `Elo`, `BattleEngine` (`0085.luau:98-101`). Comment notes `BattleEngine` must precede `DataPersistence` (since `DataPersistence` attaches BP/streak methods directly onto `_f.BattleEngine` at `0039.luau:218-255`), and `Elo` must precede `BattleEngine`.
   - Installs `ServerStorage.src.UsableItemsServer` as `_f.UsableItems` (`0085.luau:104`).
   - Initializes `_f.PBStamps = require(storage.RuntimeModules.PBStamps){Utilities = _f.Utilities}` (`0085.luau:107`).
   - Loops `moduleFolder:GetChildren()` and installs every remaining `ModuleScript` in arbitrary `GetChildren()` order (`0085.luau:110-114`).
4. **Third-Party, Model Load & Owner `/skip` Hook (`0085.luau:118-192`)**:
   - `pcall` loads `ServerStorage.ThirdParty.RorianBraviary` and binds RPC `'RorianBraviary'` (`0085.luau:119-122`).
   - Loads `Heatran` model via `InsertService:LoadAsset` if absent in `ServerStorage.Models` (`656169938` if `game.CreatorId == 1084073` else `656180015`, capped at 3 retries with 0.5s delay; Beast Trio `668388587`/`668387748` is commented out) (`0085.luau:126-152`).
   - **Custom Modern Patch — Owner `/skip` / `/skipintro` (`0085.luau:154-192`)**: If `player.UserId == game.CreatorId` or `RunService:IsStudio()`, chatting `/skip` or `/skipintro` mutates `_f.PlayerDataService[player]` directly: completes `MeetJake`, `MeetParents`, `ChooseFirstPokemon`, `JakeBattle1`; sets `trainerName = 'AurS'` if empty; creates untradable Lv.6 `Mudkip` (`shinyChance = 20000`) in `party[1]`, sets `starterType = 'Water'`, marks Pokedex owned; adds `10x masterball`, `1x bronzebrick`, `5x pokeball`; posts `'SkipToBridge'` to client with `pd.trainerName`.

### 2.2 Server Context Branching (`ServerScriptService.ServerModules.Context` `0063.luau`) [`VERIFIED`]
- Waits `0.5s` (`0063.luau:1`), then compares `game.PlaceId` against:
  - `COLOSSEUM_ID = 5471671498` (both default and `CreatorId == 547358241` branch use identical IDs `0063.luau:2-8`).
  - `RESORT_ID = 5471699911`.
- **Three Modes (`0063.luau:16-52`)**:
  1. **`'battle'` (`placeId == 5471671498`)**: Clears `MapChunks`, `Indoors`, and `Models.BattleScenes`; moves `SubContexts.Colosseum.Skybox` -> `Lighting`, `WorldModel` -> `workspace`; enables `2v2Board` and `SpectateBoard` modules; moves `Colosseum.chunk` -> `MapChunks.colosseum`; moves `SingleFields` & `DoubleFields` -> `BattleScenes`; sets `Lighting.TimeOfDay = '14:00:00'`; destroys `SubContexts`.
  2. **`'trade'` (`placeId == 5471699911`)**: Clears `MapChunks` & `Indoors`; moves `SubContexts.Resort.WorldModel` -> `workspace`; moves `Resort.chunk` -> `MapChunks.resort`; sets `Lighting.TimeOfDay = '20:00:00'`; destroys `SubContexts`.
  3. **`'adventure'` (default — active on `Pengujian Beta` `96084932696793`)**: Destroys `SubContexts` (`0063.luau:50-51`).
- **Guest Gate (`0063.luau:54-61`)**: In non-adventure contexts (`battle`/`trade`), kicks any player with `UserId < 1`.
- **Client Broadcast (`0063.luau:63-66`)**: Creates `StringValue` `ReplicatedStorage.Version.GameContext = context`.

### 2.3 Client Boot Sequence (`ReplicatedFirst.Loading` `0028`, `ReplicatedFirst.Chat` `0029`, `Misc` Launch `0054`, `ServerStorage.Driver` `0610` -> `Plugins` `0611`) [`VERIFIED`]
1. **`ReplicatedFirst.Chat` (`0029.luau:1-8`)**: Registers `OnCreatingChatWindow` callback enabling both `ClassicChatEnabled = true` and `BubbleChatEnabled = true`.
2. **`ReplicatedFirst.Loading` (`0028.luau:1-327`)**:
   - Hooks `TeleportService.LocalPlayerArrivedFromTeleport` (`0028.luau:5-16`): checks `data.passcode == 'PBB_RTD_aPo5idk<'` (note `OVH` comment to change passcode); kicks on `data.userId ~= userId` mismatch; sets `forceContinue = true` and overrides splash title `text1`/`text2` (default `'PROJECT'` / `'BRONZE'`).
   - Builds fullscreen `LoadingGui` in `PlayerGui` (`IgnoreGuiInset = true`), preloads 14 image IDs as 1x1 hidden `ImageLabel`s (`288621494, 288621623, 288621744, 288621878, 191836102, 191836129, 191836172, 191836194, 191836210, 288652352, 288686590, 270154756, 313110711, 313609630`), renders spinning Pokéball (`152983735`), removes default Roblox loading screen (`0028.luau:76-235`).
   - Waits for `game:IsLoaded()`, disables all CoreGui (`SetCoreGuiEnabled(All, false)`) (`0028.luau:239-244`).
   - **Hardcoded Client-Side Ban Lists (`0028.luau:246-286`)**:
     - `removeBan` (wipes `ReplicatedStorage`, kicks, destroys player, errors): `66018099` (`HellolmNicholas`), `118163254` (`tdradm`), `88143416` (`Ichizure`), `53110875` (`B0oik`), `20520348` (`scapt`), `44910979` (`Iavavampire`), `16986914` (`Glacier5X55`), `145489345` (`dysekt22`), `120733888` (`OPRHolder`). (Several additional IDs commented out).
     - `ban` (wipes `ReplicatedStorage` and deadlocks infinitely on `Instance.new('BindableEvent').Event:wait()`): `108101178` (`MrStealYoRank`).
   - **Handshake with `Driver` (`0028.luau:288-327`)**: Waits for `ReplicatedFirst.Waiting` (`ObjectValue` created by `Driver` at `0610.luau:224-227`). If not arriving from teleport, preloads `288679016` and plays looped `Sound` `rbxassetid://126156483544697` (modern edited ID!) inside `LoadingGui` (`0028.luau:290-293`). Animates fade to black, sets `comTag.Value = gui`, renames `comTag.Name` to `'ForceContinue'` or `'Ready'`, and destroys itself.
3. **Secure Client Injection (`ServerModules.Misc` `0054.luau:66-83`)**:
   - External client bootstrapper (presumably `StarterPlayerScripts.Lunch` in D3 [`PARTIALLY VERIFIED`]) invokes `ReplicatedStorage.Remote.Launch:InvokeServer()`.
   - Server enforces one-time invocation via weak-key `launchedPlayers[player]` (second call kicks & destroys player) (`0054.luau:67-71`).
   - Clones `ServerStorage.Driver` (`0610.luau`), reparents clones of `Utilities`, `Plugins`, `src.Assets`, `src.UsableItemsClient` (renamed `'UsableItems'` inside `d.Plugins.Menu.Bag`), and `src.BattleUtilities` (inside `d.Plugins.Battle`), then parents `d` into `player.PlayerGui` (private client replication channel!) and returns `d` (`0054.luau:72-82`).
4. **Client Framework `_p` Initialization (`ServerStorage.Driver` `0610.luau` -> `Plugins` `0611.luau`)**:
   - **Debug Flag (`0610.luau:20`)**: `debug = (playerName == 'tbradm' or playerName == 'lando64000' or playerName == 'Player' or playerName == 'Player1')`.
   - **Reparenting & Anti-Spoof (`0610.luau:25-40`)**: Moves `script.Utilities` to `script.Parent`, requires it, encrypts `tostring(userId)` and `playerName` with `Utilities.rc4`, and binds `player.Changed` to kick if `UserId` or `Name` is altered in memory.
   - **Movement Lock & Context (`0610.luau:42-47`)**: Locks `MasterControl` (`WalkEnabled = false`, `Stop()`, `Hidden(true)`), reads `ReplicatedStorage.Version.GameContext.Value`.
   - **Client Network & Honeypot `_p` (`0610.luau:49-130`)**:
     - Moves `script.Plugins` (`0611.luau`, `return {}`) to `script.Parent`, creates local `_p = {}` and `_p.Network`.
     - **HONEYPOT TRAP (`0610.luau:96-130`)**: Requires `pluginsModule` into `__p` (NOT used by legitimate code!), sets `__p.name = '_p'`, and installs a locked metatable (`__metatable = 'nil'`) where `__index` builds chained name proxies, `__newindex` reports `'set <path> to <val>'` + stack trace to `Report`, and `__call` reports `'called <path>(<args>)'` + stack trace to `Report`! Any exploiter who `require()`s `Plugins` expecting `_p` gets silently logged to `Doc.Reports`!
   - **Plugin Loading, Priority Init & Module Destruction (`0610.luau:131-200`)**:
     - Attaches `Utilities`, `MasterControl`, `Animation`, `player`, `userId`, `storage`, `debug`, `traceback`, `context`, merges all keys from `Assets` (`placeId`, `animationId`, `productId`, `passId`, `badgeId`, `badgeImageId`, `musicId`).
     - Loads every child ModuleScript of `pluginsModule`; if a plugin returns a function, invokes `plugin(_p)` (`0610.luau:147-153`).
     - Installs `_p.random`/`_p.random2` (seeded by `rtick = tick()%1`) and `_p.Repel` (`repel` 100 steps, `superrepel` 200, `maxrepel` 250, RC4-encrypted IDs) (`0610.luau:154-183`).
     - Collects all plugins (except `'Chunk'`) having `.init`, sorts descending by `initPriority or 0`, and runs `plugin:init()` (`0610.luau:184-195`).
     - **Hiding Modules (`0610.luau:196-199`)**: Destroys `pluginsModule` and `utilModule` and clears their references so exploiters cannot easily inspect or re-require them from `PlayerGui`!
   - **Auth, Loading Sync & Game Entry (`0610.luau:201-294`)**:
     - Runs `Utilities.setupDestroyWatch()`, `MasterControl:InstallPlugins(...)`, `_p.Network:getAuthKey()`, `Utilities:layerGuis()`.
     - **Studio PlaySolo Shortcut (`0610.luau:213-222`)**: If `IsStudio()` and no `NetworkServer`, runs `ServerScriptService.Test.PlaySoloAssistant(_p)` with `playSolo = true`, `forceContinue = true`.
     - Otherwise creates `ReplicatedFirst.Waiting` and spins until `Loading` renames it to `'Ready'` or `'ForceContinue'`.
     - **BUG (`0610.luau:234`)**: `if context == 'Battle' then` checks capital `'Battle'`, whereas `Context` sets lowercase `'battle'` (`0063.luau:17`), skipping the 3 battle preloads (`453664439`, `454019829`, `314907282`).
     - If `context == 'adventure'` and not `forceContinue`, runs `_p.Intro:perform(loaded.Value, onLoad)`. Otherwise calls `PDS:continueGame`, loads `etc`, and enters `'battle'` (chunk `colosseum`, random radius ≤40 around `(-24.4, 3.5, -206.5)`, `_p.PVP:enable()`) or `'trade'` (chunk `resort`, random ±20 X/Z around `(10.8, 3.5, 10.1)`, `_p.TradeMatching:enableRequestMenu()`).
     - Enables `PlayerList` (if not phone `AbsoluteSize.X <= 640`), re-enables Roblox `Chat`, binds `ShutdownEvent` & `SystemChat`, unlocks `MasterControl`, enables `Menu` & `NPCChat`, starts `_p.WalkEvents:beginLoop()`.
   - **Debug Hotkeys (`0610.luau:382-399`)**: For `debug` accounts (`tbradm`, `lando64000`, `Player`, `Player1`) and `Our_Hero`: key `'p'` invokes `PDS:pdc` + boots PC UI; for `debug` only: `'b'` prints `currentBattle:sendAsync('queryState')`, `'t'` runs `ServerScriptService.Test.TestFunction(_p)`.

### 2.4 Core Utilities Suite (`ServerStorage.Utilities` `0090`–`0097` & `Plugins.BitBuffer` `0614`) [`VERIFIED`]
| Module | ScriptID | Key Capabilities & Constants |
| :--- | :--- | :--- |
| `Utilities` | `0090.luau` (1114L) | OOP (`class`, `subclass`, weak-value `debugInstances` registry + `setupDestroyWatch`/`debugClasses`); GUI layers (`BackGui`, `MainGui` + `FadeGui`, `FrontGui`, `SoundContainer`, `SimulatedCoreGui`, `topInset = max(64, GuiService:GetGuiInset().Y)`); `Create` DSL; `Tween` (`RenderStepped`/`Heartbeat` or `BindToRenderStep`); `FadeOut`/`FadeIn`/`FadeOutWithCircle`/`FadeInWithCircle` (`rbxassetid://317129150`); `lookAt`/`lookBackAtMe`; `Teleport` (R15 HipHeight fix) & `TeleportToSpawnBox` (`CFrame.new(3, 70, 389)` ±20 X/Z); `MoveModel`/`ScaleModel`; `Signal` (`BindableEvent` wrapper), `fastSpawn`, `Sync` (parallel barrier); `sound`/`loopSound` (intro+loop seam, special-cases `317469005` Eclipse battle music to `Volume = .45`); `weightedRandom`, `pageItemPairs`, `hsb`, `comma_value`, `toId`, `split`, `deepcopy`, `shallowcopy`, `trim`, `exclaim`, `aOrAn`, `map`, `GetNameColor`, `print_r`, `jsonEncode`/`jsonDecode`; **modern `promptTextInput` modal** (`0090.luau:925-1112`). |
| `Utilities.RC4` | `0097.luau` (85L) | Pure-Lua RC4 with hardcoded key **`'Rx-7i3zv,6Rg]~t'`** (`0090.luau:758`). **Stateless per call** (resets `i,j = 0,0`, uses local overlay `s` over KSA table `S`, so identical plaintext yields identical ciphertext). If any encrypted byte equals `0x00`, automatically promotes return value to a byte array (`astable = true`) unless `forceString` is truthy (`0097.luau:77-83`). `util.rc4equal` compares tables by re-running `rc4()`. |
| `Utilities.Ascii85` | `0091.luau` (236L) | Pure-Lua Ascii85 (`encode`, `decode`, all-zero -> `'z'`, no `<~` `~>` wrapper) + **`uid` (`id20`)** (`0091.luau:205-232`): strips `{}-` from `HttpService:GenerateGUID()`, pads short GUIDs with `'b3eaa1070acb43c8b0a39cfbdc343fa2'`, encodes 16 bytes in 4-byte groups into ~20-char Ascii85 string. |
| `Utilities.Timing` | `0092.luau` (411L) | 22 easing factories (`linear`, Quad/Cubic/Quart/Quint/Sine/Expo/Circ In/Out/InOut, `sineBack`, `easeInBack`, Newton-Raphson + bisection `cubicBezier`). |
| `Utilities.CFrameInterpolator` | `0096.luau` (79L) | Stravant's axis-angle SLERP CFrame interpolator `(c0, c1) -> (theta, fn(alpha, optAngleAlpha))`, handling `cosTheta >= 0.999` and `cosTheta <= -0.999` antipodal edge cases. |
| `Utilities.FontDisplayService` | `0093.luau` (422L) | Sprite-sheet bitmap text renderer (`Write` / `WriteToFrame`). Auto-substitutes `[Pp]okemon -> Pok[e']mon` and `Flabebe -> Flab[e']b[e']` (`0093.luau:68`). Supports word wrapping, `WritingToChatBox` overflow return, `Scaled` layout (`Left`/`Right`/`Center`), typewriter `AnimationRate`, `FadeAfter`. |
| `FontCreator` + `Avenir` | `0094.luau` (198L), `0095.luau` (147L) | Font atlas loader + `Avenir` bitmap atlas (`source = 'rbxassetid://5011545323'`, commented old `270154756`; `spaceWidth=20`, `lineSpacing=23`; maps A–Z, a–z, 0–9, punctuation, and special multi-char tokens `[e']`, `[M]`, `[F]`, `[$]` with descender/ascender `extensions`). |
| `Plugins.BitBuffer` | `0614.luau` (650L) | Stravant's BitBuffer modified by `tbradm`: LSB-first bit stream, Base64 (`A-Za-z0-9+/`, 6 bits/char), `Write/ReadUnsigned`, `Write/ReadSigned` (sign-magnitude, NOT two's complement!), `Write/ReadBool`, `Write/ReadString` (1-bit 7b/8b flag, `0x10` escape/terminator), `Write/ReadFloat`/`Float32`/`Float64` (custom `0.5` fix), `Write/ReadBrickColor` (6-bit palette + override `1005 -> 42` Deep orange), `Write/ReadRotation` (64-bit: 22s azimuth, 21s roll, 21s elevation), `Write/ReadCFrame` (3×Float32 + 64-bit rotation = 160 bits), and **static `BitBuffer.SetBit(str, bitPos, v)` / `BitBuffer.GetBit(str, bitPos)`** for O(1) random-access bitflags directly on Base64 strings. |

---

## 3. Network Layer & Anti-Exploit Audit

### 3.1 Transport & Authentication (`ServerModules.Network` `0052` + `Driver` `0610`) [`VERIFIED`]
- **Remotes Created (`0052.luau:8-13`)**:
  - `ReplicatedStorage.POST` (`RemoteEvent`) — one-way client↔server messaging.
  - `ReplicatedStorage.GET` (`RemoteFunction`) — request/response RPCs.
- **Session Auth Key Mechanism (`0052.luau:15,61-100`, `0610.luau:61-94`)**:
  1. During client boot, `Driver` calls `_p.Network:getAuthKey()`, invoking `GET:InvokeServer('_gen')` (`0610.luau:63-65,203`).
  2. Server checks `keys[player]`. If already set, logs `generateReport(player, 'requested auth twice')` and **kicks** the player (`0052.luau:81-85`). Otherwise generates `key = Utilities.uid()` (20-char Ascii85 GUID), stores `keys[player] = key`, and returns it (`0052.luau:86-88`).
  3. Every subsequent `POST:FireServer(auth, fnId, ...)` and `GET:InvokeServer(auth, fnId, ...)` validates `auth == keys[player]`; mismatch calls `generateReport` and drops the request (`0052.luau:62-65,94-97`).
  4. **Memory Leak Note (`VERIFIED`)**: `keys` (`0052.luau:15`) is a strong table (`local keys = {}`) and is **never cleaned up on `PlayerRemoving`**.
- **Anti-Exploit Mechanisms & Obfuscated String Audit**:
  - **Obfuscated byte-escape strings (e.g., `\83\99...` / `ScriptContext`)**: **`NOT FOUND`** across all 37 scripts in D1. (Verified by complete line-by-line inspection of every D1 script.)
  - **Verified Anti-Exploit Traps in D1**:
    1. **Legacy Remote Honeypots (`0052.luau:45-58`)**: Every `RemoteEvent`/`RemoteFunction` inside `ReplicatedStorage.Remote` **except** `GetWorldTime` and `Launch` is hooked to log `generateReport(player, 'fired old event / invoked old function "<name>"')`.
    2. **Legacy Auth Honeypot (`0052.luau:89-92`)**: Invoking `GET` with `auth == 'generate'` logs `'sent old auth gen request'` and kicks the player.
    3. **Double-Launch Kick (`0054.luau:67-70`)**: Calling `Remote.Launch` more than once kicks and destroys the player.
    4. **Client `_p` Proxy Honeypot (`0610.luau:96-130`)**: `require(Plugins)` returns a fake `_p` trap that reports every `__newindex` and `__call` with full stack trace to `'Report'`.
    5. **Client Identity Tamper Kick (`0610.luau:31-40`)**: `player.Changed` verifies `UserId` and `Name` against RC4-encrypted copies; kicks on mismatch.
    6. **PDS Allowlist Enforcement (`0061.luau:126-143`)**: Calling any `PDS` function/event not in `publicFns`/`publicEvents` logs `generateReport`.
    7. **DataService Legendary Chunk Badge Gates (`0050.luau:870-891`)**: Blocks loading `chunk40` (Heatran), `chunk41` (Diancie, also requires `OpenJDoor`), and `chunk44` (Beast Trio) if player lacks Badge 6.
    8. **Egg Cycle Speed Gate (`0061.luau:857-863`)**: Silently drops `completedEggCycle` if elapsed time < `30s` (walking), `20s` (Basic hoverboard), or `15s` (deluxe hoverboard).
    9. **Report Persistence (`0052.luau:24-43`)**: All `generateReport` entries (`"<os.time()> Player \"<Name>\" (<UserId>) <args>"`) are appended to DataStore `'Doc'`, key `'Reports'`.
    10. **Hardcoded Discord Webhook (`0052.luau:126-138`)**: `network:postToDiscord(username, message)` posts JSON to `https://discordapp.com/api/webhooks/253213381601918976/5TemVYUCixQE0rq_7toYY8RVIGLuPqJHhNDs3zJSzoqtKGQzgT7iGfBxJDWQJA1TfqNT` (used by `PCService` on `pc:close` errors at `0055.luau:308`).

### 3.2 Complete Network Channel Registry (All Channels Bound or Posted in D1) [`VERIFIED`]

#### Server-Bound Functions (`network:bindFunction` & Legacy `RemoteFunction`)
| Channel | Source | Handler | Notes |
| :--- | :--- | :--- | :--- |
| `ReplicatedStorage.Remote.Launch` | `0054.luau:66` | Clones & injects `Driver` + client modules to `PlayerGui` | Legacy `RemoteFunction`; 1x per player (kicks on 2nd) |
| `ReplicatedStorage.Remote.GetWorldTime` | `0054.luau:284` | Returns `os.time()` | Legacy `RemoteFunction`; used by `Plugins.Date` (`0668.luau:16-19`) |
| `PDS` | `0061.luau:126` | Dispatches 77 `publicFns` on `PlayerDataByPlayer[player]` | Reports unauthorized `fnName` |
| `DataRequest` | `0050.luau:1086` | `DataService.fulfillRequest(player, ...)` | Batch multi-request endpoint (`Chunk`, `GifData`, `Module`, etc.) |
| `RorianBraviary` | `0085.luau:121` | `_RB.handleClientRequest` | Third-party minigame/feature in `ServerStorage.ThirdParty` |
| `ToggleSubmarine` | `0054.luau:120` | Attaches/removes `UMVModel` submarine weld | Destroys `pd.mineSession` on disable |
| `GetPlayerPlaceInstanceAsync` | `0054.luau:277` | `TeleportService:GetPlayerPlaceInstanceAsync(userId)` | Used for following friends across Main/Battle/Trade |

#### Server-Bound Events (`network:bindEvent`)
| Channel | Source | Handler | Notes |
| :--- | :--- | :--- | :--- |
| `Report` | `0052.luau:122` | `generateReport(player, ...)` | Client-submitted anti-exploit reports -> `Doc.Reports` |
| `PDS` | `0061.luau:135` | Dispatches 8 `publicEvents` on `PlayerDataByPlayer[player]` | Reports unauthorized `fnName` |
| `ShutdownEvent` | `0037.luau:17` | Re-sends active `scheduledShutdown` countdown to joining player | Paired with `Driver` client listener |
| `BattleRequest` | `0054.luau:204` | Relays `(from, to, settings)` + injects `teamPreviewIcons` | Injects `{myIcons, theirIcons}` on `accepted`/`joinBattle` |
| `TradeRequest` | `0054.luau:221` | Relays `(from, to, settings)` to `to` | Pure relay |
| `UpdateTitle` | `0054.luau:269` | Creates/replaces overhead `BillboardGui` title on Head | Commented `OVH TODO: REMOVE CLIENT INTERFACE` |
| `Doc` | `0054.luau:405` | Logs `n==4` -> `Doc['4']`, `n=='wish'` -> `Doc['wish3']` | Unvalidated client write to `Doc` DataStore! |

#### Client-Bound Events (`Driver` & `Plugins.PlayerData`) & Server->Client Posts Observed in D1
| Channel | Bound On Client | Posted By Server (in D1) | Payload |
| :--- | :--- | :--- | :--- |
| `ShutdownEvent` | `0610.luau:371` | `0037.luau:19,49,62` | `(timeRemaining, reason)` or `nil` to cancel |
| `SystemChat` | `0610.luau:403` | `0054.luau:112` | `(msg)` -> `StarterGui:SetCore('ChatMakeSystemMessage', ...)` |
| `PDChanged` | `0612.luau:26` | `0055.luau:303`, `0061.luau:505,627,912,1528` | Variadic `(k1, v1, k2, v2, ...)` (`money`, `bp`, `expShareOn`, `firstNonEggLevel`, `firstNonEggAbility`) |
| `eventCompleted` | `0612.luau:41` | `0061.luau:677` | `(eventName)` |
| `badgeObtained` | `0612.luau:45` | `0061.luau:1886` | `(badgeIndex)` |
| `bpAwarded` | `0612.luau:49` | `0061.luau:1535` | `(amount, newTotal)` |
| `ItemProductPurchased` | `0612.luau:103` | `0061.luau:586` | `(itemName, itemIcon)` |
| `SkipToBridge` | *(D3/D4)* | `0085.luau:190` | `(trainerName)` |
| `uPBSpins` | *(D4/D5)* | `0061.luau:570,574,578` | `(stampSpins)` |
| `rpActivate` | *(D4)* | `0061.luau:593` | `(group, level, RO_POWER_EFFECT_DURATION)` |
| `PCPassPurchased` | *(D4)* | `0061.luau:632` | `()` |
| `hatch` | *(D3/D4)* | `0061.luau:1474` | `{d_id, eggIcon, pSprite, pName, pIcon, pShiny}` |
| `UpdatePlayerlist` | *(D4)* | `0061.luau:1579` | `(playerName, badgeId, ownedPokemonOrRank)` |
| `eggFound` | *(D3)* | `0061.luau:2594` | `()` |

---

## 4. Complete `PlayerDataService` (`0061.luau`, 4,281L) & `GetShop` (`0062.luau`, 259L) Audit

### 4.1 Complete PDS RPC Catalog: All 77 `publicFns` (`0061.luau:23-115`) & 8 `publicEvents` (`0061.luau:116-125`) [`VERIFIED`]

#### Part A: `Network:bindFunction('PDS', ...)` — 77 `publicFns`
| # | Method | Lines | Arguments | Validations & Security Notes | Side Effects & Return Values |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | `getContinueScreenInfo` | `3728-3766` | `()` | Loads cached save via `getSaveData()`, filters `trainerName` via `Chat:FilterStringAsync` | Returns `false` if no save, else `(true, trainerName, badgeCount, ownedDexCount)` |
| 2 | `continueGame` | `467-480` | `()` | Rejects if `self.gameBegan` or no save data | Clears `loadedData`, runs `deserialize(data)`, `PC_deserialize(pcData)`, `onGameBegin()`; returns `(true, etc)` |
| 3 | `startNewGame` | `460-465` | `()` | Rejects if `self.gameBegan` | Sets `self.gameBegan = true`, runs `onGameBegin()`; returns `nil` (or `false` if already begun) |
| 4 | `saveGame` | `4186-4221` | `(etc)` | Rejects if not `gameBegan`, `userId < 1`, invalid `etc`/`etc.options`/`lastUnstuckTick`, or missing `etc.location` in `'adventure'` | Calls `serialize(etc)` & `PC_serialize()`, retries `DataPersistence.SaveData` up to 3× (`0.1s` delay), caches `self.lastSaveEtc = etc`; returns `bool` |
| 5 | `completeEvent` | `637-657` | `(eventName, ...)` | Rejects if already in `completedEvents`, not in `_f.PlayerEvents`, or `event.manual` | Invokes `PlayerEvents[eventName]` callback; sets `completedEvents[eventName] = true` unless `pseudo` or returns `false`; returns callback result |
| 6 | `getStarterData` | `723-738` | `()` | None | Returns array of 21 `{speciesName, GifData._FRONT[v]}` (Gen 1–7 starters) |
| 7 | `buyStarter` | `740-796` | `(species)` | Whitelist of 21 Gen 1–7 starter names | Pushes closure to `starterProductStack`, prompts `Assets.productId.Starter`, polls 40×0.5s (20s). Returns `'to'` on timeout (defers to PC), else `{d=decisionId, i=icon, s=shiny}` (Lv.5, `shinyChance=20000`) |
| 8 | `buyAshGreninja` | `798-851` | `()` | Checks `#self.party <= 5` (returns `'fp'`) | Prompts `Assets.productId.AshGreninja`, polls 20s. Creates Lv.36 Greninja (`forme='bb'`, `ot=12301`, `shinyChance=10000`, moves `watershuriken/aerialace/doubleteam/nightslash`); returns `'to'` or `{d, i, s}` |
| 9 | `roStatus` | `1774-1795` | `()` | None | Returns `{["1".."7"] = {level, secsLeft}, r = sortedRoamingPokemonIcons}` |
| 10 | `getParty` | `258-304` | `(context)` | None | If in battle (incl. 2v2 `TwoPlayerSide`), returns battle-ordered party DTOs; else `self.party` DTOs |
| 11 | `getPartyPokeBalls` | `306-316` | `()` | **CRITICAL EXPLOIT (`VERIFIED`)**: No location/battle check! | **Unconditionally calls `self:heal()`**; returns array of non-egg `p.pokeball or 1` |
| 12 | `getPokemonSummary` | `318-346` | `(index)` | Checks `pokemon` exists (handles battle & 2v2 index mapping) | Returns `pokemon:getSummary(battlePokemon or {})` |
| 13 | `getCutter` | `359-362` | `()` | Requires `self.badges[1]` | Returns first non-egg party mon name knowing `'cut'` |
| 14 | `getDigger` | `363-365` | `()` | None | Returns first non-egg party mon name knowing `'dig'` |
| 15 | `getHeadbutter` | `366-368` | `()` | None | Returns first non-egg party mon name knowing `'headbutt'` |
| 16 | `getSmasher` | `370-385` | `()` | Requires `self.badges[5]` | Clones `Models.BrokenRock` into `PlayerGui`; 1-in-3 (`random2(3)==2`) returns `rockSmashEncounter`; returns `(pName, model, enc)` |
| 17 | `getClimber` | `386-389` | `()` | Requires `self.badges[6]` | Returns first non-egg party mon name knowing `'rockclimb'` |
| 18 | `getHappiness` | `391-410` | `()` | Requires `getFirstNonEgg()` | Returns NPC dialogue lines tiered by happiness (`>=255, >=200, >=150, >=100, >=50, >0, 0`) |
| 19 | `getDex` | `412-414` | `()` | None | Returns Base64 `self.pokedex` bitfield string |
| 20 | `getCardInfo` | `416-424` | `()` | None | Returns `{name, dex=ownedCount, badges={0|1 x8}, money, bp}` |
| 21 | `getBagPouch` | `971-980` | `(n, context)` | No bounds check on `n` (errors if `self.bag[n]` nil) | Returns array of bag item DTOs for pouch `n` (1..5), adding `sell` if `context=='sell'` |
| 22 | `getTMs` | `982-1032` | `()` | None | Decodes `self.tms` & `self.hms` bitfields; returns list with per-party compatibility (`2`=known, `1`=learnable, `0`=cannot) |
| 23 | `getBattleBag` | `916-936` | `()` | Requires `self:isInBattle()` | Scans pouches 1–4 for items with `battleCategory`; returns 3-bucket array |
| 24 | `useItem` | `1091-1121` | `(itemId, targetIndex)` | Validates `itemId` string, target match vs `noTarget`, bag qty >=1 | Calls `_f.UsableItems[itemId].onUse(target)`, decrements item unless `nonConsumable`; for `*repel` returns `1`/`0` remaining; else `(used, targetPartyData)` |
| 25 | `giveItem` | `1123-1138` | `(itemId, pokemonIndex)` | Checks string/number, non-egg, `bagCategory <= 4`, bag qty >=1 | Consumes 1 from bag, returns previous held item to bag, sets `pokemon.item = item.num`; returns `(true, takenDTO, takenCat)` |
| 26 | `takeItem` | `1140-1150` | `(pokemonIndex)` | Checks number, non-egg, has held item | Increments bag by 1, clears `pokemon.item`; returns `(true, itemDTO, bagCategory)` |
| 27 | `tossItem` | `1152-1158` | `(itemId, amount)` | Checks string, number `>=1`, `bagCategory <= 4`, blocks `'masterball'`. (NaN gap!) | Decrements bag by `amount`; returns `bool` |
| 28 | `teachTM` | `1034-1089` | `(pokemonIndex, tmNum, isHM)` | Verifies valid machine, non-egg, owns TM/HM bit, species learnable, not already known | If `<4` moves, appends immediately (`return true`); else returns `(movesData, decisionId)` to replace slot 1–4 |
| 29 | `obtainItem` | `1370-1388` | `(id)` | Checks one-time UID in `self.currentObtainableItems` (generated by `DataService`) | Deletes UID; grants TM (`obtainTM`) or sets `obtainedItems` bit + adds 1 to bag; returns display name |
| 30 | `deleteMove` | `1160-1175` | `(pokemonIndex)` | Checks party slot, non-egg (`'eg'`), `#moves > 0` (`'0m'`), `#moves > 1` (`'1m'`) | Returns `(pokemon.name, {moves, d=decisionId})` to remove slot |
| 31 | `remindMove` | `1177-1262` | `()` | Chained 2-stage decision (pick mon -> pick move + payment: 1 Heart Scale or `30,000` Pokédollars) | Returns `{hsi, nhs, money, d=decisionId}` |
| 32 | `getShop` | `1265-1270` | `(shopId)` | Calls `GetShop(self, shopId)` | Caches `self.currentShop = items`; returns `(items, other)` |
| 33 | `maxBuy` | `1295-1297` | `(itemId)` | RC4-encrypted `itemId`; looks up in `self.currentShop` | Returns `'fb'` (qty>=99), `'nm'` (money<price), or `min(99-qty, floor(money/price))` |
| 34 | `buyItem` | `1299-1311` | `(itemId, qty)` | Validates via `maxBuyInternal`, `1 <= qty <= max` (NaN/non-number gap!) | Deducts `price*qty`, adds items; grants bonus `premierball` if `item.isPokeball and qty > 9`; returns `(true, givePremierBall)` |
| 35 | `bMaxBuy` | `1340-1342` | `(shopIndex)` | Indexes `self.currentShop[shopIndex]`, blocks `'BP*'` prefix | Returns `'ao'`/`'nm'`/`'tm'` for TMs, or `'fb'`/`'nm'`/maxQty for items |
| 36 | `buyWithBP` | `1344-1356` | `(shopIndex, qty)` | Validates via `bMaxBuyInternal`, `1 <= qty <= max` (NaN gap!) | Deducts `self.bp`, grants TM or item; returns `(true, self.bp)` |
| 37 | `sellItem` | `1358-1368` | `(itemId, qty)` | Plaintext `itemId`, `qty >= 1`, has `sellPrice`, bag qty `>= qty` (NaN gap!) | Calls `addMoney(qty*sellPrice)` (`'fw'` unreachable due to `>` bug!), decrements bag; returns `self.money` |
| 38 | `makeDecision` | `1390-1398` | `(id, ...)` | Validates numeric `id` in `self.decision_data` | Executes one-shot callback; marks `decision_data[id] = false` unless callback returns `false`; returns results |
| 39 | `openPC` | `1400-1408` | `()` | Closes existing `pcSession`; blocks if `isInBattle()` | Creates `_f.PCService:new(self)`, returns `getStartPacket()` |
| 40 | `cPC` | `1410-1415` | `(fn, ...)` | Checks `fn` in `pc.public` allowlist (`nameBox`, `setWPaper`, `getSummary`, `nickname`, `getItem`, `takeItem`) | Dispatches to `pcSession[fn](...)` |
| 41 | `closePC` | `1417-1424` | `(id, ch)` | Checks `pcSession` & optional `pc.id == id` | Calls `pc:close(ch)`, clears `self.pcSession`; returns `bool` |
| 42 | `getDCPhrase` | `2598-2609` | `()` | None | Returns `{p1Name, p2Name, compatCode 1..4}`, `p1Name`, or `true` (0 deposited) |
| 43 | `takeEgg` | `2611-2620` | `()` | Checks `daycare.manHasEgg`, `#self.party < 6` (`'full'`) | Clears `manHasEgg`, calls `self:breed(dp[1], dp[2])`, appends egg to `self.party`; returns `true` |
| 44 | `getDCInfo` | `2626-2643` | `()` | Caps deposited XP at `_f.levelCap` (80) | Returns `{p={name, gen, lvl, inc}[], m=money, f=(#party>=6)}` |
| 45 | `leaveDCPokemon` | `2645-2665` | `(index)` | Checks `#dp < 2`, valid non-egg (`'eg'`), at least 1 other healthy non-egg remains (`'oh'`) | Removes from party, sets `depositedLevel`, heals, adds to `daycare.depositedPokemon`; returns `pokemon.name` |
| 46 | `takeDCPokemon` | `2667-2685` | `(index)` | Checks `#party < 6`, valid `dp[index]`, deducts `100 + 100*growth` | Caps XP at Lv.80, calls `forceLearnLevelUpMoves`, moves back to party; returns `true` |
| 47 | `countBatteries` | `2818-2821` | `()` | None | Returns bag quantity of `'umvbattery'` (pouch 5) or `0` |
| 48 | `hasFossil` | `2836-2852` | `()` | Checks 11 fossil IDs in pouch 1 & `p.fossilEgg` in party | Returns `(hasFossil, hasFossilEgg)` |
| 49 | `reviveFossil` | `2853-2901` | `(fossilIdOrPartyIndex)` | String -> checks 11 fossil map & bag; Number -> checks party `fossilEgg` | String: 2-stage decision (confirm consumes fossil -> Lv.10 mon `shinyChance=20000` -> nickname -> party/PC). Number: clears `fossilEgg = nil` (unfreezes egg for hatching) |
| 50 | `dive` | `2909-2913` | `()` | Requires `Context=='adventure'`, `completedEvents.DamBusted`, consumes 1 `'umvbattery'` | Starts `_f.MiningService:new(self)`, returns `ms:next()` |
| 51 | `nextDig` | `2914-2917` | `()` | Requires active `self.mineSession` | Returns `self.mineSession:next()` |
| 52 | `finishDig` | `2918-2921` | `(...)` | Requires `mineSession.mGrid` | Returns `self.mineSession.mGrid:Finish(self, ...)` |
| 53 | `nSpins` | `2924-2926` | `()` | None | Returns `self.stampSpins` |
| 54 | `spinForStamp` | `2944-2961` | `()` | Requires `self.stampSpins >= 1` | Decrements `stampSpins`, rolls `_f.PBStamps.getRandomStamp`, adds to `pbStamps`, async autosaves via `lastSaveEtc`; returns `stamp` |
| 55 | `stampInventory` | `2978-3024` | `(pokemonSlot)` | Valid non-egg party mon | Returns `(sortedInventory, pData, ownsThreeStampsPass)` |
| 56 | `setStamps` | `3025-3109` | `(pokemonSlot, stampIds)` | Enforces `maxStamps` (3 with `ThreeStamps` pass else 1), validates net inventory conservation (`q >= 0`) | Updates `self.pbStamps` quantities & `pokemon.stamps` |
| 57 | `hasOKS` | `3112-3114` | `()` | None | Returns `bool` (has `'oddkeystone'` in pouch 1) |
| 58 | `hasSTP` | `3116-3118` | `()` | None | Returns `bool` (has `'skytrainpass'` in pouch 5) |
| 59 | `hasFlute` | `3120-3122` | `()` | None | Returns `bool` (has `'pokeflute'` in pouch 5) |
| 60 | `hasRTM` | `3124-3133` | `()` | None | Returns count (`0`, `1`, or `2` capped) of non-egg `'Rotom'` in party |
| 61 | `hasJKey` | `3135-3145` | `()` | Checks party for Unown (`#201`) formes `o`, `p`, `e`, `n` | Sets `self.flags.hasjkey = has`; returns `bool` |
| 62 | `getHoneyData` | `3147-3167` | `()` | Expires honey after `24h`, attracts mon after `1h` (`2`=Teddiursa #216, `3`=other, `1`=waiting, `0`=none) | Returns `{canget=canGetHoney(), status=0..3, has=hasHoneyInBag}` |
| 63 | `getHoney` | `3171-3175` | `()` | Checks `Date:getDayId() > self.lastHoneyGivenDay` | Updates `lastHoneyGivenDay`, adds 1 `'honey'` |
| 64 | `isDinWM` | `3219-3223` | `()` | Friday & `Date:getWeekId() > lastDrifloonEncounterWeek` | Sets `self.flags.DinWM = true`; returns `bool` |
| 65 | `isTinD` | `3225-3229` | `()` | Tuesday & `Date:getWeekId() > lastTrubbishEncounterWeek` | Sets `self.flags.TinD = true`; returns `bool` |
| 66 | `buySushi` | `3469-3484` | `()` | Deducts `5000` Pokédollars (`'nm'` if insufficient) | Weighted random reward: 10 each `cheri/chesto/rawst/pecha/aspear` berry, 5 `prismscale` (5/55 = 9.09%); returns `item.name` |
| 67 | `getGreenhouseState` | `3486-3515` | `()` | Checks for `'gracidea'` (`f=3`), else checks 5 unique Flabébé-line non-Eternal formes in party (`f=1` if <5) | If 5 unique formes, returns `{f=2, e=atLeastOneEvolved, d=decisionId}` which awards `'gracidea'` |
| 68 | `giveEkans` | `3517-3531` | `()` | Slot number, not `completedEvents.GiveEkans`, `pokemon.num == 23` (Ekans) | Returns `decisionId`: removes Ekans, completes `'GiveEkans'` (and `'gsEkans'` if shiny), gives `'pokeflute'` |
| 69 | `motorize` | `3533-3608` | `(forme, slot)` | Requires Rotom in `slot` (or sole Rotom in party); toggles back to base if same forme | Removes old Rotom appliance move, learns new (`fan->airslash`, `frost->blizzard`, `heat->overheat`, `mow->leafstorm`, `wash->hydropump`) or returns move-replace decision; guarantees `thundershock` if 0 moves left |
| 70 | `buyTicket` | `3231-3233` | `()` | Deducts `3000` Pokédollars (`'nm'` if insufficient) | **Does NOT set any flag!** |
| 71 | `giveTicketItems` | `3235-3467` | `(awardlevel)` | **CRITICAL EXPLOIT (`VERIFIED`)**: Zero check that `buyTicket` was paid or lottery was played! | Grants daily weekday-indexed prize for `awardlevel` 1–5 directly to bag (see table below) |
| 72 | `hover` | `2207-2266` | `()` | Destroys old board; clones `Models.Hoverboards[currentHoverboard]` or `'Basic Grey'` | Welds hoverboard under character (`offset=3.2` R6 or `.2+root.Y/2+HipHeight` R15), sets NetworkOwner; returns `hoverboard` model |
| 73 | `setHoverboard` | `2268-2282` | `(style)` | **EXPLOIT (`VERIFIED`)**: Any `'Basic *'` bypasses ownership check and auto-completes `'hasHoverboard'`! | Checks `ownedHoverboards` if not `'Basic '`, completes `'hasHoverboard'`, sets `self.currentHoverboard = style` |
| 74 | `ownsHoverboard` | `2284-2291` | `(name)` | None | Returns `bool` whether `name` is in `self.ownedHoverboards` |
| 75 | `purchaseHoverboard` | `2293-2317` | `(name, dEtc)` | Returns `'ao'` if already owned; **NOTE**: does NOT validate `name` against catalog! | Prompts `Assets.productId.Hoverboard`, polls 20s; on receipt completes `'hasHoverboard'`, adds to `ownedHoverboards`, equips, calls `saveGame(dEtc)` |
| 76 | `getWtrOp` | `2324-2331` | `()` | Checks `'oldrod'` in pouch 5 (Surf comment unimplemented) | Returns `{ord = true}` or `{}` |
| 77 | `pdc` | `2334-2338` | `()` | Hardcoded UserId gate: `1084073` (tbradm) or `1123551` (lando64000), else `error()` | Debug prints daycare deposited Pokémon `[1]` and `[2]` |

#### Part B: `Network:bindEvent('PDS', ...)` — 8 `publicEvents`
| # | Method | Lines | Arguments | Validations & Security Notes | Side Effects |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | `chooseName` | `426-428` | `(tName)` | **EXPLOIT/BUG (`VERIFIED`)**: No type check, length check, or `FilterStringAsync` at call time! | Sets `self.trainerName = tName` directly |
| 2 | `completedEggCycle` | `853-891` | `()` | Time gate: `>=30s` walking, `>=20s` Basic hoverboard, `>=15s` deluxe hoverboard | Calls `Daycare_tryBreed()`; decrements non-fossil `eggCycles` by `(1 or 2 for Flame Body/Magma Armor) * (1 + ROPowers_getPowerLevel(2))`; adds happiness `(2,2,1)` to non-eggs; calls `checkForHatchables()`; adds `256` XP to each Day Care Pokémon |
| 3 | `rearrangeParty` | `893-914` | `(indices)` | Blocks if `isInBattle()`; validates strict bijection `1..#self.party` | Reorders `self.party`; posts `PDChanged` (`firstNonEggLevel`, `firstNonEggAbility`) |
| 4 | `keepEgg` | `2622-2624` | `()` | None | Sets `self.daycare.manHasEgg = false` (discards unclaimed Day Care egg) |
| 5 | `resetFishStreak` | `1488-1490` | `()` | None | Sets `self.fishingStreak = 0` |
| 6 | `slatherHoney` | `3196-3217` | `()` | Blocks if active honey `<24h` old; consumes 1 `'honey'` | Weighted random from `chunk15['Route 10'].HoneyTree`, `shinyChance=20000`, HA `1/512` (`==69`) if `AbilityCharm`; stores `self.honey = {slatheredAt, foe}` |
| 7 | `purchaseRoPower` | `1683-1686` | `(group, level)` | Blocks if `ROPowers_getPowerLevel(group) > 0`; no bounds check on `group`/`level` | Prompts `Assets.productId.RoPowers[group][level]` |
| 8 | `unhover` | `2319-2322` | `()` | None | Destroys `self.hoverboardModel` and clears reference |

#### Lottery Prize Table in `giveTicketItems` (`0061.luau:3235-3467`) [`VERIFIED`]
| Day | Level 1 | Level 2 | Level 3 | Level 4 | Level 5 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Monday** | `moomoomilk` | `umvbattery` | `oldamber` | `diancite` | `mewtwonitey` |
| **Tuesday** | `umvbattery` | `ppup` | `heartscale` | `steelixite` | `mewtwonitex` |
| **Wednesday** | `waterstone` | `umvbattery` | `ppup` | `diancite` | `luckyegg` |
| **Thursday** | `moomoomilk` | `razorclaw` | `oldamber` | `destinyknot` | `sharpedonite` |
| **Friday** | `firestone` | `thunderstone` | `rarecandy` | `ovalstone` | `latiosite` |
| **Saturday** | `umvbattery` | `waterstone` | `kingsrock` | **`masterball`** | `latiasite` |
| **Sunday** | `thunderstone` | `moomoomilk` | `machobrace` | `zinc` | `audinite` |

---

### 4.2 Complete `PlayerData` In-Memory Schema (`0061.luau:154-225, 1976-1989`) [`VERIFIED`]
- **Constants**: `MAX_MONEY = 9999999`, `MAX_BP = 9999`, `RO_POWER_EFFECT_DURATION = 3600` (60×60s), `RUN_FULL_CHECK = false` (`0061.luau:154-158`).
- **Class Defaults (`0061.luau:160-180`)**:
  - `gameBegan = false`, `trainerName = ''`, `pokedex = ''` (Base64 bitfield: 2 bits/dex#: `num*2-1` seen, `num*2` owned), `money = 0`, `bp = 0`, `obtainedItems = ''` (Base64 bitfield by `ObtainableItemNumber`), `tms = ''` (Base64 bitfield by TM#), `hms = ''` (Base64 bitfield by HM#), `defeatedTrainers = ''` (Base64 bitfield by Battle#), `expShareOn = false`, `lcht = 0` (Float64 timestamp, last-checked/cooldown timer), `lastDrifloonEncounterWeek = 0`, `lastTrubbishEncounterWeek = 0`, `lastHoneyGivenDay = 0`, `fishingStreak = 0`, `starterType = ''`, `stampSpins = 0`, `currentHoverboard = ''`.
- **Constructor Instance Fields (`0061.luau:181-225`)**:
  - `player`, `userId = player.UserId`, `trainerName = player.Name`
  - `pc = PC:new()` -> `{currentBox = 1, maxBoxes = 8 (50 with MoreBoxes pass; overflow up to 63), boxes = {[1..50]={}}, boxNames = {}, boxWallpapers = {}}`; each occupied slot stores `{iconInt, shinyBool, serializedServerPokemonString}` (`0061.luau:1976-1989,2010`)
  - `party = {}` (array of 1..6 `_f.ServerPokemon` instances)
  - `bag = {{},{},{},{},{}}` (5 pouches: 1=Items, 2=Medicine, 3=Poké Balls, 4=Berries, 5=Key Items; each entry `{num, quantity}`, cap `99`)
  - `badges = {}` (`[1..8] = true`)
  - `completedEvents = {}` (`[eventName] = true`)
  - `daycare = {depositedPokemon = {}, manHasEgg = false}` (up to 2 `ServerPokemon` with `.depositedLevel`)
  - `ownedGamePassCache = {}` (`[passId] = true`, async-prefetched on join for `userId > 0`)
  - `rtick = tick()%1` (per-player RNG offset for `:random`/`:random2`)
  - `roPowers = {powerLevel = {0×7}, lastPurchasedAt = {0×7}}`
  - `flags = {}` (transient session authorizations: `gotAbsol`, `landorusEnabled`, `hasjkey`, `DinWM`, `TinD`)
  - `lastCompletedEggCycle = tick()`
  - `decision_data = {}`, `decision_count = 0`
  - `starterProductStack = {}`, `ashGreninjaProductStack = {}`, `hoverboardProductStack = {}`, `lottoticketProductStack = {}`
  - `pbStamps = {}` (array of `{sheet, n, color, style, quantity, id}`)
  - `ownedHoverboards = {}` (array of hoverboard style names)
- **Dynamic Runtime Fields Assigned Post-Init**: `gameBeganExtras`, `loadedData`, `lastSaveEtc`, `currentChunk`, `currentObtainableItems`, `currentShop`, `pcSession`, `mineSession`, `hoverboardModel`, `honey = {slatheredAt, foe}`, `absolMeta`, `adventureLocationData`, `tradeCancelData`.

---

### 4.3 Exact Save / Load Serialization Formats (`0061.luau`, `0612.luau`, `0039.luau`) [`VERIFIED`]

#### A. `PlayerDataV1` Main Save String (`mainData`, Current Version = **`14`**, `0061.luau:3768-4165`)
Outer envelope in DataStore `PlayerDataV1[tostring(userId)]`:
```
<offset>[<nReqKeys>]<SECTION_1>;<SECTION_2>;<SECTION_3>;<SECTION_4>
```
Exact 3 semicolons (`;`) verified by `DataPersistence.safetyCheck` (`0039.luau:8`):
1. **`SECTION_1` (`basic-pokedex-defeatedTrainers-tms-hms`)** — 4 hyphens (`-`), verified by `safetyCheck` (`0039.luau:12`):
   - `basic` = `BitBuffer:ToBase64()` packed LSB-first:
     - `u6`: `version` (`14`)
     - `String`: `trainerName`
     - `8 × Bool`: `badges[1..8]`
     - `u24`: `money` (`<= 9,999,999`)
     - *(v3+)* `u14`: `bp` (`<= 9,999`)
     - `u10`: `maxEventIndex` (`0..1023`), followed by `maxEventIndex × Bool` for `indexToEvent[1..maxEventIndex]`
     - *(v1+)* `Bool`: `expShareOn`
     - *(v2+)* `String`: `starterType`
     - *(v4+)* `Bool`: `hasRepel` -> if true: `u2` `repel.kind`, `u8` `math.ceil(repel.steps/2)` (**BUG**: client already divided by 2 at `0612.luau:138`, so steps are quartered on save and doubled on load!)
     - *(v10+)* `u12`: `lastDrifloonEncounterWeek` (max 4095); `u15`: `lastHoneyGivenDay` (max 32767); `Bool`: `hasHoney` -> if true: `Float64` `slatheredAt`, `String` `honey.foe:serialize(true)`
     - *(v5+)* `Bool`: `daycare.manHasEgg`; up to 2× (`Bool` present -> `String` `poke:serialize(true)`, `u7` `depositedLevel`; stops on first `false`)
     - *(v6+)* `Bool` `autosaveEnabled`, `Bool` `reduceGraphics`, `Float64` `lastUnstuckTick`
     - *(v7..v11 ONLY; removed in v12)*: `3` (v7-8) or `6` (v9-11) slots of `Bool` -> if true, `65` bits skipped on load (`0061.luau:4044-4053`)
     - *(v8+)* `Float64`: `lcht`
     - *(v11+)* `u12`: `lastTrubbishEncounterWeek` (max 4095)
     - *(v13+)* `u10`: `stampSpins` (max 999); `u10`: `#pbStamps`; loop `{u4 sheet, u5 n, u5 color, u3 style, u7 quantity(<=99)}`
     - *(v14+)* `String`: `currentHoverboard`; `u5`: `#ownedHoverboards`; loop `String` hoverboard name
   - `pokedex` = Base64 bitfield (`bit 2n-1` = seen `#n`, `bit 2n` = owned `#n`)
   - `defeatedTrainers` = Base64 bitfield (bit `battleId`)
   - `tms` = Base64 bitfield (bit `tmNum`)
   - `hms` = Base64 bitfield (bit `hmNum`)
2. **`SECTION_2` (`party`)**: Comma-separated (`,`) list of up to 6 `ServerPokemon:serialize()` strings (`0061.luau:3875-3882`).
3. **`SECTION_3` (`bag`)**: `<obtainedItems>-<bagItemsBase64>` (`0061.luau:3884-3900`):
   - `obtainedItems` = Base64 bitfield (bit `ObtainableItemNumber`)
   - `bagItemsBase64` = `BitBuffer`: `u10` `#stuff`, then loop `{u10 itemNum, u7 quantity(<=99)}` (only items with `quantity > 0`).
4. **`SECTION_4` (`location`)**: Base64 `BitBuffer` generated client-side in `Plugins.PlayerData:getEtc()` (`0612.luau:152-175`) (in `battle`/`trade` contexts, server preserves `self.adventureLocationData` `0061.luau:3904-3908`):
   - `CFrame` (160 bits: `3×Float32` pos + `22s/21s/21s` rot; relative to top room's `model.Base.Position` if indoors; `gym5` Y<80 clamped to `(-130, 83, 350)` facing -Z)
   - `String`: `chunk.id`
   - Loop per stacked room: `Bool(true)`, `String` `room.id`, and if stack depth `i > 1`: `CFrame` (`exitCFrame - prevRoom.model.Base.Position`)
   - Terminator: `Bool(false)`.

#### B. `PCData` Save String (`pcData`, Current Version = **`6`**, `0061.luau:2063-2204`)
Format: `<metaBase64>;<commaSeparatedSerializedPokemon>`
- `metaBase64` (`BitBuffer`):
  - `u6`: `version` (`6`)
  - *(v2+)* `Bool`: `pc.maxBoxes >= 50`
  - `u6` *(v3+; u5 in v0-2)*: `pc.currentBox`
  - *(v6+)* `Bool`: `hasBoxNames` -> `u6 maxIdx` -> loop `Bool` -> `String` `boxNames[i]`
  - *(v6+)* `Bool`: `hasBoxWallpapers` -> `u6 maxIdx` -> loop `Bool` -> `u5` `boxWallpapers[i]` (1..22)
  - `u11` *(v1+; u10 in v0)*: `nStoredPokemon`
  - Loop `nStoredPokemon` times: `u11` *(v1+; u10 v0)* `icon` (Note: v<5 migrates `icon > 1000` by `+450` for egg threshold shift `1000->1450`), `Bool` `shiny`, `u6` `boxNum`, `u5` `slotPosition` (1..30).
- After `;`: `nStoredPokemon` comma-separated `ServerPokemon:serialize(true)` strings.

#### C. `ROPowerBackups` Save String (Version = **`0`**, `0061.luau:1709-1772`)
- **Current Format (`len <= 20`, 97 bits = 17 Base64 chars)**: `u6` `version (0)` + 7× (`u13(0)` if inactive, else `Bool(level==2)` + `u12` seconds remaining `0..3600`). On restore, **deducts 20 seconds** (`s = ReadUnsigned(12) - 20`) *"for the shiny soft-resetters"* (`0061.luau:1764`).
- **Legacy Format (`len > 20`)**: 7× (`Bool isLv2`, `Float64 pTime`).

#### D. Complete `indexToEvent` Table (104 Entries, `0061.luau:3613-3720`, Exposed as `_f.PlayerEventIndex`) [`VERIFIED`]
| # | Event | # | Event | # | Event | # | Event |
| :-: | :--- | :-: | :--- | :-: | :--- | :-: | :--- |
| 1 | `MeetJake` | 27 | `LighthouseScene` | 53 | `BeatSanta` | 79 | `TERt14` |
| 2 | `MeetParents` | 28 | `ProfAfterGym3` | 54 | `NiceListReward` | 80 | `RBeastTrio` |
| 3 | `ChooseFirstPokemon` | 29 | `JakeAndTessDepart` | 55 | `G5Shovel` | 81 | `PBSIntro` |
| 4 | `JakeBattle1` | 30 | `RotomBit0` | 56 | `G5Pickaxe` | 82 | `hasHoverboard` |
| 5 | `PCPorygonEncountered` | 31 | `RotomBit1` | 57 | `Shaymin` | 83 | `Eevee2Awarded` |
| 6 | `ParentsKidnappedScene` | 32 | `RotomBit2` | 58 | `RJO` | 84 | `TessBattle2` |
| 7 | `BronzeBrickStolen` | 33 | `JTBattlesR9` | 59 | `RJP` | 85 | `vFrostveil` |
| 8 | `JakeTracksLinda` | 34 | `GivenLeftovers` | 60 | `GJO` | 86 | `BeatCyn` |
| 9 | `BronzeBrickRecovered` | 35 | `Jirachi` | 61 | `GJP` | 87 | `DefeatTEinFC` |
| 10 | `IntroducedToGym1` | 36 | `MeetAbsol` | 62 | `PJO` | 88 | `TalkToTess` |
| 11 | `GivenSawsbuckCoffee` | 37 | `ReachCliffPC` | 63 | `PJP` | 89 | `GivenCubchoo` |
| 12 | `ReceivedRTD` | 38 | `BlimpwJT` | 64 | `BJO` | 90 | `TessAndWayne` |
| 13 | `EeveeAwarded` | 39 | `MeetGerald` | 65 | `BJP` | 91 | `vDeccaT` |
| 14 | `RunningShoesGiven` | 40 | `G4FoundTape` | 66 | `Victini` | 92 | `vPortDe` |
| 15 | `GroudonScene` | 41 | `G4GaveTape` | 67 | `TEinCastle` | 93 | `TessPortDecca` |
| 16 | `JakeBattle2` | 42 | `G4FoundWrench` | 68 | `Snorlax` | 94 | `ShipTickets` |
| 17 | `TalkToJakeAndSebastian` | 43 | `G4GaveWrench` | 69 | `GiveEkans` | 95 | `BeatenOgre` |
| 18 | `IntroToUMV` | 44 | `G4FoundHammer` | 70 | `vAredia` | 96 | `Cresselia` |
| 19 | `TestDriveUMV` | 45 | `G4GaveHammer` | 71 | `gsEkans` | 97 | `LottoIntro` |
| 20 | `ReceivedBWEgg` | 46 | `SeeTEship` | 72 | `RNatureForces` | 98 | `BoatIntro` |
| 21 | `DamBusted` | 47 | `GeraldKey` | 73 | `Landorus` | 99 | `DefeatTyroneInCT` |
| 22 | `JakeStartFollow` | 48 | `TessStartFollow` | 74 | `Heatran` | 100 | `vCrescentTown` |
| 23 | `JakeEndFollow` | 49 | `TessEndFollow` | 75 | `OpenJDoor` | 101 | `Mew` |
| 24 | `GivenSnover` | 50 | `DefeatTEinAC` | 76 | `Diancie` | 102 | `BeatenAniva` |
| 25 | `KingsRockGiven` | 51 | `EnteredPast` | 77 | `FluoDebriefing` | 103 | `GivenRCoffee` |
| 26 | `RosecoveWelcome` | 52 | `LearnAboutSanta` | 78 | `vFluoruma` | 104 | `GSBallObtained` |

*(Note: `RotomBit0..2` encode a 3-bit integer `0..7` via `getRotomEventLevel`/`setRotomEventLevel` `0061.luau:4223-4242`. Pseudo-events synthesized on load: `GetCut` if HM1 bit set, `GetOldRod` if `oldrod` in pouch 5 `0061.luau:4150-4161`.)*

---

### 4.4 Complete Shop Catalogs (`PlayerDataService.GetShop` `0062.luau`, 259L) [`VERIFIED`]
1. **Default Poké Mart (`shopId == nil` or unrecognized, `0062.luau:237-258`)** — Badge-gated (`self:countBadges()`):
   - **0 Badges**: `pokeball` (200), `potion` (300), `antidote` (100), `paralyzeheal` (150)
   - **≥1 Badge**: `greatball` (600), `superpotion` (700), `awakening` (250), `burnheal` (250), `iceheal` (250), `escaperope` (550), `repel` (350)
   - **≥2 Badges**: `hyperpotion` (1,200), `revive` (1,500), `superrepel` (500)
   - **≥3 Badges**: `ultraball` (1,200), `fullheal` (600), `maxrepel` (700)
   - **≥4 Badges**: `maxpotion` (2,500)
   - **≥5 Badges**: `fullrestore` (3,000)
2. **Poké Ball Emporium (`shopId == 'pbemp'`, `0062.luau:37-86`)**:
   - Permanent: `pokeball` (200), `greatball` (600), `ultraball` (1,200), `masterball` (`'r50'` -> 50 R$ DevProduct `'MasterBall'`), `netball` (1,000), `luxuryball` (1,000), `quickball` (1,000), `duskball` (1,000). *(Commented out: October `pumpkinball` 2,500.)*
   - Rotating Daily Custom Type Balls (`dailyBalls[WeekdayNum + 1]`, all **2,000** Pokédollars):
     - Sun (1): `toxicball`, `insectball`, `icicleball`
     - Mon (2): `skyball`, `zapball`
     - Tue (3): `fistball`, `flameball`, `dracoball`
     - Wed (4): `spookyball`, `pixieball`
     - Thu (5): `earthball`, `stoneball`, `dreadball`
     - Fri (6): `colorlessball`, `splashball`
     - Sat (7): `mindball`, `meadowball`, `steelball`
3. **Stone & Mega Stone Shop (`shopId == 'stnshp'`, `0062.luau:87-155`)**:
   - **All 18 Type Gems** (5,000 each): `firegem`, `watergem`, `electricgem`, `grassgem`, `icegem`, `fightinggem`, `poisongem`, `groundgem`, `flyinggem`, `psychicgem`, `buggem`, `rockgem`, `ghostgem`, `dragongem`, `darkgem`, `steelgem`, `normalgem`, `fairygem`.
   - **8 Evolution Stones** (3,000 each): `waterstone`, `firestone`, `leafstone`, `thunderstone`, `moonstone`, `icestone` *(note: originally Winter 2016 `NiceListReward` gated at 30,000, now unlocked unconditionally at 3,000!)*, `duskstone`, `dawnstone`.
   - **32 Mega Stones**:
     - 10,000: `ampharosite`, `beedrillite`, `slowbronite`, `pidgeotite`, `banettite`, `scizorite`, `heracronite`, `pinsirite`, `altarianite`, `aerodactylite`, `alakazite`, `lopunnite`, `cameruptite`, `mawilite`, `manectite`, `houndoominite`, `gardevoirite`, `medichamite`
     - 15,000: `venusaurite`, `blastoisinite`, `charizarditex`, `charizarditey`
     - 20,000: `lucarionite`, `aggronite`, `salamencite`, `tyranitarite`, `metagrossite`, `blazikenite`, `swampertite`, `sceptilite`, `gengarite`, `galladite`
4. **Pokédollar BP-Equivalent Store (`shopId == 'bpstore'`, `0062.luau:156-186`)** *(community fork addition!)*:
   - EV Resets (`hpreset`, `attackreset`, `defensereset`, `spatkreset`, `spdefreset`, `speedreset`) 2,000; `rarecandy` 20,000; `razorclaw`, `affectionribbon` 48,000; `airballoon`, `weaknesspolicy`, `eviolite`, `scopelens` 50,000; `focussash`, `bindingband`, `widelens`, `assaultvest` 60,000; `flameorb`, `toxicorb` 80,000; `shinystone` 90,000; `lifeorb` 100,000; `machobrace` 120,000; `upgrade`, `metalcoat` 150,000; `abilitycapsule`, `luckincense` 200,000.
5. **Battle Colosseum BP Shop (`shopId == 'bp'`, `0062.luau:187-235`)** — Priced in **BP** (unencrypted IDs):
   - 20 BP: 6 EV resets; 32 BP: `sawsbuckcoffee`; 48 BP: `razorfang`, `razorclaw`, `affectionribbon`, `airballoon`, `weaknesspolicy`, `eviolite`, `scopelens`, `focussash`, `bindingband`, `widelens`, 8 incenses (`sea`, `lax`, `rose`, `pure`, `rock`, `odd`, `wave`, `full`); 60 BP: `assaultvest`, `flameorb`, `toxicorb`; 76 BP: `duskstone`, `dawnstone`, `shinystone`; 100 BP: `lifeorb`; 120 BP: `machobrace`; 150 BP: `upgrade`, `metalcoat`; 200 BP: `luckincense`, `abilitycapsule`.

### 4.5 Breeding, Trade & Day Care Mechanics Inside `PlayerDataService` (`0061.luau:2341-2814`) [`VERIFIED`]
- **Breeding Compatibility (`getBreedChance` `0061.luau:2342-2377`)**: Rejects Undiscovered egg groups, Eternal Floette (`670` forme `'e'`), 2 Dittos, same-gender (w/o Ditto), genderless (w/o Ditto), mismatched egg groups. Egg spawn chance per cycle (normal / `OvalCharm`): same species + diff OT = `70% / 88%`; same species + same OT OR diff species + diff OT = `50% / 80%`; diff species + same OT = `20% / 40%`.
- **Egg Generation (`breed` `0061.luau:2379-2585`)**: Supports Nidoran (`29`/`32`), Volbeat/Illumise (`313`/`314`), Manaphy->Phione (`490->489`), all 9 breeding incenses, Pumpkaboo size weights (`30% s / 50% nil / 15% L / 5% S`), Flabébé flower weights (`40% r / 30% o / 20% y / 9% w / 1% b`), Alolan mother forme inheritance, Light Ball Volt Tackle Pichu, egg moves + shared parental level-up moves + Lv.1 moves, 3 IVs inherited (5 with `destinyknot`), Power item guaranteed IV inheritance, `everstone` nature inheritance, HA (`1/512` normal, `1/256` with `AbilityCharm`, roll `== 69`), 80% non-Ditto mother ability slot + Pokéball inheritance (excl. Master Ball `4` & Cherish Ball `24`), `shinyChance = 20000`, `OvalCharm` cuts `eggCycles` to `math.ceil(eggCycles * 0.85)`.
- **Atomic Trade Rollback (`performTrade`/`sealTrade`/`cancelTrade` `0061.luau:2706-2814`)**: Strips nicknames & stamps on traded Pokémon (returning sender's stamps to sender's `pbStamps`), overflows excess received Pokémon into PC (`overflowAllowed = true`, up to Box 63), triggers trade evolution decision (`generateEvolutionDecision(2)`), returns `(saveStr, pcStr, evolutions)` alongside an undo closure stack `self.tradeCancelData` if trade fails to persist.

### 4.6 Verified Bugs & Security Vulnerabilities in `PlayerDataService` & Related D1 Modules [`VERIFIED`]
1. **Unauthenticated Lottery Item Mint (`0061.luau:3235-3467`)**: `PDS:giveTicketItems(1..5)` grants Mega Stones & Master Balls infinitely for free without checking `buyTicket`.
2. **Remote Anywhere-Heal (`0061.luau:306-316`)**: `PDS:getPartyPokeBalls()` unconditionally calls `self:heal()`.
3. **RoPower Purchase Activates ALL 7 Powers at Once (`0474.luau:102-111` + `0061.luau:589-610`)**: All RoPower IDs in default `Assets` are `1057673873`; inner `break` only exits `list`, so outer loop activates all 7 groups & calls `ROPowers_save()` 7 times.
4. **UMV Battery & PBSpins Product Over-Grants (`0061.luau:552-579`)**: `UMV1`/`UMV3`/`UMV6` all give `6` batteries; `PBSpins1`/`5`/`10` give `+5`/`+10`/`+50` spins. `Assets.productId.LottoTicket` (`0061.luau:541`) is `nil` (undefined in `Assets`).
5. **Free Hoverboard Unlock (`0061.luau:2268-2282`)**: `PDS:setHoverboard('Basic ...')` bypasses ownership check and completes `'hasHoverboard'`.
6. **Unfiltered `chooseName` (`0061.luau:426-428`)**: Client can set arbitrary non-string/profane `trainerName` in memory.
7. **NaN Money/BP/Qty Validation Bypass (`0061.luau:1153,1301,1351,1359,1525-1527`)**: Lua `NaN` fails `<` / `>` checks; `buyItem` also omits `type(qty) ~= 'number'`.
8. **Repel Steps Halved Every Save (`0612.luau:138` + `0061.luau:3805,3999`)**: Client divides by 2, server divides by 2 again, load only multiplies by 2.
9. **Repel `etc.repel.more` Always `nil` on Load (`0061.luau:4001` vs `4103`)**: Checked before bag is deserialized.
10. **Full-Wallet Check Dead (`0061.luau:1526`)**: `self.money > MAX_MONEY` can never trigger because `addMoney` clamps via `math.min`.
11. **`destroy()` Typo Crashes Cleanup (`0061.luau:4255`)**: `self.hony.foe` instead of `self.honey.foe` throws inside `pcall` on player leave, leaking `pcSession` and `mineSession`.
12. **`PC_HasSpace()` Always True (`0061.luau:1995`)**: Loops `p = 1, 50` on 30-slot boxes.
13. **`PC_fixIcons()` Broken Field (`0061.luau:2051`)**: References `self.boxes` instead of `self.pc.boxes`.
14. **`PCService:close` Missing Party Health/Egg Check (`0055.luau:196`)**: `-- TODO: check healthiness/eggness of new party` — client can deposit all healthy non-egg Pokémon into PC.
15. **`Driver` Context Case Bug (`0610.luau:234`)**: `context == 'Battle'` never matches `'battle'`.
16. **`Notification` Global Cleanup Window Typo (`0037.luau:187`)**: Comment says 1 hour, code uses `360` seconds (6 minutes).
17. **`Autosave:queueSave()` Incomplete Stub (`0653.luau:57-69`)**: Waits for `canSave()`, then clears thread without saving.
18. **Unvalidated Client `Doc` Writes (`0054.luau:389-405`)**: Any authenticated client can spam `Doc` (`4` or `'wish'`) DataStore updates.

---

## 5. Persistence, DataStore, PC, DataService & Notification Audit

### 5.1 Complete DataStore Inventory (`VERIFIED`)
| DataStore Name | Scope | Key Pattern | Operations | Source | Status & Semantics |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `PlayerDataV1` | default | `tostring(userId)` | `GetAsync`, `SetAsync` | `0039.luau:97,137,149` | **ACTIVE**. Stores `<offset>[<nReqKeys>]<mainData>`. Guests (`userId < 1`) blocked from saving (`0039.luau:113`). |
| `PCData` | default | `tostring(userId)..'_'..(i+offset)` | `GetAsync`, `SetAsync` | `0039.luau:98,131,163` | **ACTIVE**. Sharded at `STRING_LEN_LIMIT = 259,900` chars/key (`0039.luau:102`). |
| `ROPowerBackups` | default | `tostring(userId)` | `GetAsync`, `SetAsync` | `0039.luau:196-205` | **ACTIVE**. Base64 BitBuffer of active Ro-Powers saved on purchase & `ChildRemoved`. |
| `PVPHourBattleHistoryV3` | default | `versusId` | `GetAsync`, `SetAsync` | `0039.luau:213,220,241` | **ACTIVE**. Unix timestamp of last BP-eligible PvP battle between player pair (`TIME_BETWEEN_BP_AWARDS = 3600s`). Defaults to `true` on DS error (`0039.luau:228`). |
| `PVPWinStreak` | default | `tostring(userId)` | `IncrementAsync`, `SetAsync(id, 0)`, `GetAsync` | `0039.luau:214,246-255` | **ACTIVE**. Attached onto `_f.BattleEngine` (`incrementStreak`, `resetStreak`, `getStreak`). |
| `Doc` | default | `'Reports'`, `'4'`, `'wish3'`, `'1113941'` | `UpdateAsync` | `0052.luau:5,34`; `0054.luau:391,398,418` | **ACTIVE**. `'Reports'` = anti-exploit reports; `'4'` = UserId list; `'wish3'` = `[id] = a1` (`wish`/`wish2` noted full); `'1113941'` = illegal Pokémon log (`_f.DocIllegal`, disabled in Studio). |
| `Banned` | default | `'List'` | `GetAsync` | `0037.luau:38` | **ACTIVE** (non-Studio only). Dictionary `[tostring(userId)] = true`; retries every `2s` on boot until loaded. |
| `Notification_shard<1..14>` | default | `'Inbox'` | `OnUpdate`, `UpdateAsync` | `0037.luau:97,104,181`; `0038.luau:9,18` | **ACTIVE** (listener only; `sendNotification` unbound). Uses `DataShard` picking 1 of 14 shards randomly via `GenerateGUID() % 14 + 1`. Relies on deprecated DataStore v1 `OnUpdate`! |
| `Notification` | `tostring(userId)` | `'Inbox'` | `OnUpdate`, `UpdateAsync` | `0037.luau:6,121,134,177` | **DISABLED** (`subscribePlayerNotifications = false`; `Whisper`/`QuestInvite` stubs empty). |
| `PermanentPlayerData` | default | `tostring(userId)` | `GetAsync`, `UpdateAsync` | `0039.luau:99,175-191`; `0613.luau:167-199` | **DEPRECATED / COMMENTED OUT**. |
| `StarterStats` | default | `'Original'`, `'Additional'` | `UpdateAsync` | `0039.luau:259-317` | **DEPRECATED / COMMENTED OUT** (included old `game.OnClose` flush). |

### 5.2 Chunking, Atomicity, Retry, Studio Mode & Locking Analysis (`VERIFIED`)
- **Copy-on-Write PC Sharding (`0039.luau:120-144`)**:
  - Computes `nReqKeys = math.ceil(#pcData / 259900)`.
  - If `nReqKeys > offsetByPlayer[player]` (from previous load/save), advances `offset = offsetByPlayer[player] + keysByPlayer[player] + 1`; otherwise writes at `offset = 0`!
  - Writes all `PCData` shards (`id..'_'..(i+offset)`) **first**, then atomically updates pointer `PlayerDataV1[id] = offset..'['..nReqKeys..']'..mainData`. Prevents partial-write corruption of the previously active PC shards if any `PCDataStore:SetAsync` fails mid-save! (Note: orphaned old offsets are never garbage-collected.)
- **Pre-Write Safety Check (`0039.luau:7-37`)**: Rejects saving if `mainData` doesn't have 3 `;` (err `1`), section 1 doesn't have 4 `-` (err `2`), `pcData` contains `,,` (err `-1`), or `pcData` BitBuffer header `nStoredPokemon` disagrees with comma count after `;` (err `-2`).
- **Studio Local Persistence Mode (`0039.luau:42-91`)**: When `RunService:IsStudio()`, completely bypasses Roblox DataStores and reads/writes `Lighting.TestData` and `Lighting.TestPC` (`StringValue`s). If `Persistence.PlaySolo` is true, refuses to overwrite `TestData`/`TestPC`.
- **Retry & Error Handling**:
  - `PlayerData:getSaveData()` (`0061.luau:4168-4184`): **Infinite retry loop** every `1.5s` until `DataPersistence.LoadData` succeeds; caches result in `self.loadedData` on `PlayerAdded` (`0061.luau:215`).
  - `PlayerData:saveGame()` (`0061.luau:4212-4220`): Retries `DataPersistence.SaveData` up to **3 times** with `0.1s` wait.
  - `DataPersistence.SaveData` / `LoadData` (`0039.luau:131-168`): Single `pcall` per key, no exponential backoff.
- **Session Locking**: **`NOT FOUND`**. No lock token, no `UpdateAsync` version compare, no `MemoryStoreService` / `MessagingService` lock. Concurrent joins or rapid server hops between Main/Colosseum/Resort can cause last-write-wins overwrites!
- **`game:BindToClose` / Save-on-Leave**: **`NOT FOUND`**. Only `data:ROPowers_save()` executes on `Players.ChildRemoved` (`0061.luau:4270-4278`). Main save relies strictly on manual Save, client `Autosave` (`0653.luau`, every `120s` / retry `30s` when `canSave()`), post-spin/dive/hoverboard server autosaves (using `self.lastSaveEtc`), and trade completion.

### 5.3 `PCService` (`0055.luau`, 322L) & `DataService` (`0050.luau`, 1088L) Architecture (`VERIFIED`)
- **`PCService` (`0055.luau`)**:
  - Session snapshot (`getStartPacket` `0055.luau:30-89`) assigns sequential `pid`s to party (`box=0`) and PC (`box=1..maxBoxes`, slots `1..30`) Pokémon; egg flag computed as `pokemon[1] < 1450` (`0055.luau:45`).
  - Lazy deserialization of PC Pokémon (`getPokemon` `0055.luau:121-142`) into `self.dpc[pid]`, marking mutations in `self.updated[pid]`.
  - `close(changes)` (`0055.luau:173-314`): validates `changes.m` (unique `pid`, unique destinations, no overwriting unmoved slots; `box == -1` is release limbo), reverts Shaymin Sky -> Land on PC deposit (`0055.luau:233,241`), executes `changes.h` heals, clamps `currentBox` to `1..maxBoxes`, posts `PDChanged`, calls `checkForHatchables(true)`, reports errors to Discord.
- **`DataService` (`0050.luau`) & `Plugins.DataManager` (`0613.luau`)**:
  - Builds in-memory `_f.Database` at server boot from `GifData`, `Chunks`, `ObtainableItems`, `Trainers`, `Pokedex`, `Movedex`, `Items`, `Cries`, `AltCries`, `PokedexMisc`, `Evolution`, `Experience`, `MoveDesc`, `ItemMeta`, `TMs`, `LearnedMovesLiteral` (`0050.luau:39-380`).
  - Applies runtime patches: 17 cry audio sheets (`0050.luau:104-107`), Pumpkaboo/Gourgeist scaled sprites (`0.8/0.9/1.0/1.1`), alt-forme inheritance of `baseExp`/`evYield`/`captureRate`/`baseHappiness`/`eggCycles`/`eggIcon`/`expRate`, custom learned move tables (`FemaleMeowsticLearnedMoves`, `ShayminSkyLearnedMoves`, `DarkPalkiaLearnedMoves`), HM `Rock Climb` (`431`) & TM `Aurora Veil` (`694`) machine lists (`0050.luau:344-380`).
  - `completeBattle(num, ch)` (`0050.luau:431-522`) caches trainer parties and deterministically fills missing IVs (`6/13/19/25/31` by difficulty 1–5), abilities (`(level+pindex)%2+1`), natures (`(num+level+Name[1]:byte())%25+1`), and gender.
  - `DataRequest` (`0050.luau:557-1084`) replicates private instances (`Chunk`, `Grass`, `Model`, `Module` from `RuntimeModules`) by cloning into `player.PlayerGui` (client `DataManager` clones into `workspace`/`ReplicatedStorage` and sends `ChunkReceived` for cleanup after 3s, with a 30s server TTL fallback).
  - **Chunk-Load World Spawns (`0050.luau:831-922`)**: `chunk17` Shaymin (requires `gracidea`), `chunk25` Snorlax, `chunk34` Victini, `chunk54` Cresselia, `chunk57` Mew, `chunk37` Tornadus & Thundurus (or Landorus if both `#641` & `#642` in party), `chunk40` Heatran (Badge 6 gate), `chunk41` Diancie (Badge 6 + `OpenJDoor` gate), `chunk44` Beast Trio (Badge 6 gate), `chunk14` elemental monkey (`1/5` roll matching lead Pokémon's Grass/Fire/Water type -> Pansage/Pansear/Panpour). Commented-out seasonal events: Oct 2016 White Haunters (`hallow` forme), Winter 2016 Santa (`chunk5`/`15`/`11` by `userId%3+1`, 20:00–06:00).
  - `LocalIndoorsOrigin` (`0050.luau:957-969`): allocates a 5×5 grid of player-isolated indoor origins at `Vector3.new(x*200, 400, y*200)` (`x,y in 1..5`, fallback `(0, 400, 0)` if >25 players).

---

## 6. External IDs, Monetization, Time & Misc Services

### 6.1 Complete `ServerStorage.src.Assets` (`0474.luau`, 272L) Dump [`VERIFIED`]

#### Default Branch (Production / Current Place)
- **`musicId`**: `ContinueScreen = 140125260739338` *(commented old: `424126550`)* (`0474.luau:3-5`).
- **`placeId`**: `Main = 5359699923`, `Battle = 5471671498`, `Trade = 5471699911` (`0474.luau:8-12`).
- **`animationId` (R6 — `0474.luau:13-64`)**: `IntroSleep = 5701433086`, `IntroSit = 5701437935`, `NPCIdle = 5701442594`, `NPCWalk = 180426354`, `NPCWave = 5701447295`, `NPCDance1 = 5225414792`, `NPCDance2 = 5225468522`, `NPCDance3 = 5225475405`, `NPCBreakDance = 306148721`, `NurseBow = 5701452376`, `Run = 5701227498`, `RodIdle = 5701459580`, `RodCast = 5701466431`, `RodReel = 5701469360`, `ThrowBall = 5701472430`, `FlipSign = 487020329`, `cmJump = 5701476768`, `cmHats = 5701482163`, `profChange = 5701487324`, `profTurn = 511931937`, `absolIdle = 511928988`, `absolRun = 511929158`, `absolSniff = 511929493`, `palkiaIdle = 4547282641`, `palkiaHover = 511934380`, `palkiaRoarAir = 511931215`, `palkiaRoarGround = 511931439`, `dialgaIdle = 511929887`, `dialgaHover = 511929684`, `dialgaRoarAir = 511930285`, `dialgaRoarGround = 511930447`, `EatSushi = 5701497294`, `Sit = 5701502334`, `Carry = 5701507783`, `heatranIdle = 656121515`, `heatranRoar = 656121835`, `jhatIdle = 666202798`, `jhatAction = 4650383815`, `raikouRun = 668565694`, `enteiRun = 668566185`, `suicuneRun = 668566581`, `h_idle = 5701512586`, `h_mount = 5701515398`, `h_forward = 5701518044`, `h_backward = 5701521582`, `h_left = 5701525000`, `h_right = 5701529448`.
- **`animationId` (R15 — `0474.luau:66-82`)**: `R15_IntroSleep = 5454963042`, `R15_IntroWake = 5454965590`, `R15_IntroTossClock = 5454971775`, `R15_Idle = 5454979527`, `R15_Run = 5454984332`, `R15_ThrowBall = 5454987200`, `R15_Sit = 5454990357`, `R15_Sushi = 5454993346`, `R15_RodIdle = 5454997527`, `R15_RodCast = 5454999597`, `R15_RodReel = 5455002179`, `R15_Carry = 5455004889`.
- **`productId` (`0474.luau:85-112`)**: `Starter = 1056322923`, `TenBP = 1056323860`, `FiftyBP = 1056324755`, `UMV1 = 1056326163`, `UMV3 = 1056326993`, `UMV6 = 1056327731`, `_10kP = 1056329484` (20 R$), `_50kP = 1056330156` (85 R$), `_100kP = 1056330764` (150 R$), `_200kP = 1056332434` (275 R$), `PBSpins1 = 1056334226`, `PBSpins5 = 1056335138`, `PBSpins10 = 1056336440`, `AshGreninja = 1056337796`, `Hoverboard = 1056338819`, `MasterBall = 1056340168`, `RoPowers = {{1057673873,1057673873}, {1057673873,1057673873}, {1057673873,1057673873}, {1057673873,1057673873}, {1057673873}, {1057673873}, {1057673873}}`.
- **`passId` (`0474.luau:115-124`)**: `ExpShare = 11019559`, `MoreBoxes = 11020960`, `ShinyCharm = 11019463`, `AbilityCharm = 11019399`, `OvalCharm = 11019443`, `StatViewer = 11020940`, `RoamingCharm = 11019427`, `ThreeStamps = 11020976`.
- **`badgeId` (`0474.luau:126-139`)**: `Gym1 = 192383323`, `Gym2 = 288091396`, `Gym3 = 472476117`, `Gym4 = 512924091`, `Gym5 = 620490478`, `Gym6 = 668968355`; `DexCompletion = {{100, 687781576}, {250, 687782030}, {400, 687782269}, {550, 688159425}}`. (Gyms 7–8 have no `badgeId`!)
- **`badgeImageId` (`0474.luau:140-149`)**: `[1]=5598105574`, `[2]=5598105490`, `[3]=5598111508`, `[4]=5598105305`, `[5]=5598106203`, `[6]=5598105158`, `[7]=5697811186`, `[8]=5697811019`.
- **`game.CreatorId == 6803112` Test Override (`0474.luau:153-269`)**: Replaces all `animationId`s with legacy tbradm test IDs (e.g. `IntroSleep = 292317409`, `R15_Carry = 640441925`), omits `_10kP.._200kP` from `productId`, and sets distinct `RoPowers` IDs (`{1057677209,1057681884}`, `{1057677809,1057683330}`, `{1057678370,1057684545}`, `{1057679031,1057686237}`, `{1057680078}`, `{}`, `{1057680882}`).
- **Group IDs in D1**: **`NOT FOUND`** (only CreatorIds `1084073`, `6803112`, `547358241` and UserIds `1084073`, `1123551` + 31 staff badge UserIds in `0061.luau:1596-1633` are referenced).

### 6.2 Monetization (`Marketplace` `0040.luau` + `MarketClient` `0629.luau` + `PlayerDataService` `0061.luau`) [`VERIFIED`]
- **`MarketplaceService.ProcessReceipt` (`0040.luau:8-22`)**: Deduplicates via **in-memory** `purchaseHistory[PlayerId..'_'..PurchaseId]` (not DataStore-persisted). Finds online player with matching `UserId` & loaded `PlayerData`, calls `pd:onDevProductPurchased(ProductId)` (`0061.luau:519-621`), returns `PurchaseGranted` (or `NotProcessedYet` if player/PD missing).
- **GamePass & Asset Purchases (`0040.luau:24-35`)**: Connects both `PromptPurchaseFinished` and `PromptGamePassPurchaseFinished` -> `pd:onAssetPurchased(id)` (`0061.luau:623-635`: awards `expshare` + turns `expShareOn = true`; unlocks `pc.maxBoxes = 50` + posts `PCPassPurchased`).
- **Ownership Verification (`0061.luau:1539-1559`)**: `PlayerData:ownsGamePass(passId, mustReturnInstantly)` checks `ownedGamePassCache` (also pre-populated on `onGameBegin` from existing Charm key items in pouch 5 `0061.luau:487-494`), then tries `UserOwnsGamePassAsync`, falling back to legacy `PlayerOwnsAsset`.
- **`MarketClient` (`0629.luau:1-15`)**: Thin client wrapper exposing `promptProductPurchase(devProductId)` and `promptPurchase(passId)` (`PromptGamePassPurchase`).

### 6.3 World Time & Calendar (`Date` `0051`/`0668` + `Misc` `0054`) [`VERIFIED`]
- **`Date` (`0051.luau` server, `0668.luau` client)**:
  - Fixed CDT offset: `os.time() - 5*3600` (client fetches `os.time()` via `Remote.GetWorldTime:InvokeServer()`).
  - Epoch: `RELEASE_DATE = 2015-10-24 00:00:00` (`0051.luau:3-8`).
  - `getWeekdayName` -> `(floor(t/86400)+4)%7` (`0=Sunday..6=Saturday`).
  - `getWeekId` (12-bit) -> `floor(((t - RELEASE_DATE)/86400 + 6)/7)` (used for Friday Drifloon & Tuesday Trubbish).
  - `getDayId` (15-bit) -> `floor((t - RELEASE_DATE)/86400)` (used for daily Honey).
  - `getDate` -> full breakdown table + `TimeString`.
- **`Misc` (`0054.luau`, 451L)**:
  - **Day/Night Cycle (`0054.luau:430-449`, `'adventure'` only)**: Every `10s`, checks `_f.OwnerAdminTimeOverride` (`[OwnerAdmin]` hook). If nil, computes `t = os.time() * 30` (`simulatedSecondsPerSecond = 30`, so **1 full 24h in-game day = 48 real minutes**), sets `Lighting.TimeOfDay = hour..':'..minute..':00'`. Combined with `_f.isDay()` (`0085.luau:47-50`) and `DataManager` (`0613.luau:78-94`), Day is `06:31–17:49` (~22.6 real min) and Night is `17:50–06:30` (~25.4 real min).
  - **System Shouts (`0054.luau:90-115`)**: Broadcasts every `5 minutes` (`300s`) via `SystemChat`; mentions `"Funzy 9999"`, `"#pb-reports"`, `"8 gyms"`, RTD, Reduced Graphics, Trade rules/stamps, Colosseum 1-hour BP cooldown.
  - **Submarine (`ToggleSubmarine` `0054.luau:118-200`)**: Hides character parts/hats, welds `ServerStorage.Stuff.UMVModel` to `HumanoidRootPart`, returns `(motorWeld, Bubbles)`; on disable restores character and destroys `pd.mineSession`.
  - **Character & Workspace Hygiene (`0054.luau:24-50,298-304`)**: Strips all `Sound`s from worn hats (`Accoutrement`) and deletes any `Accoutrement` dropped into `workspace`.
  - **Commented-Out Legacy Features**: `Storage.Launcher` anti-disable watcher (`0054.luau:52-63`), client-entrusted `AwardBadge` (`0054.luau:289-295`), `Remote.WBag` Wearable Bags R6 torso/Pokéball weld (`0054.luau:305-388`).

---

## 7. Complete Per-Script Summary Table (All 37 D1 Scripts) [`VERIFIED`]

| ScriptID | Full Path | Lines | Purpose | Key Functions / Exports | Dependencies | State Read / Written | Hidden / Conditional / Bug Findings | Bedrock Porting Notes |
| :--- | :--- | :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| `0018.luau` | `Workspace.READ ME VERY IMPORTANT  [DOCUMENTATION]` | 777 | `mrbobbilly` 7/19/2020 open-source backup guide & asset ID index | Comment-only doc | None | None | Warns of unlocated "fake admin gamepass popup virus"; notes May 20, 2020 PBB asset wipe & broken Mega backs | Reference doc only; do not port |
| `0019.luau` | `Workspace.TODOLIST` | 26 | Short sprite fix note (7/19/2020) | Comment-only doc | None | None | Lists broken sprites: Abomasnow/Blastoise mega back, Aggron, Hoopa, Volcanion | Do not port |
| `0028.luau` | `ReplicatedFirst.Loading` | 327 | Custom animated loading splash & teleport receiver | `LocalPlayerArrivedFromTeleport`, `Tween`, `create`, `tileBackgroundTexture` | `TeleportService`, `ReplicatedFirst`, `ContentProvider`, `StarterGui` | Reads teleport data; creates `LoadingGui`, sets `ReplicatedFirst.Waiting` -> `Ready`/`ForceContinue` | Hardcoded passcode `'PBB_RTD_aPo5idk<'`; client-side `removeBan` (9 users) & deadlock `ban` (`MrStealYoRank`); modern audio `126156483544697` | Replace with Bedrock Resource Pack loading screen + UI title overlay |
| `0029.luau` | `ReplicatedFirst.Chat` | 8 | Enables Classic + Bubble chat | `RegisterChatCallback(OnCreatingChatWindow)` | `Chat` | Chat window config | None | Bedrock has native chat |
| `0037.luau` | `ServerScriptService.ServerModules.Notification` | 199 | Global shutdown/ban listener & DataStore banlist | `ShutdownEvent`, `globalNotificationReceived`, `shutdown`, `newPlayer`, `sendNotification` (local) | `_f.Network`, `_f.Context`, `DataShard`, `DataStoreService`, `Players` | Reads `Banned.List`, `Notification_shard*.Inbox`; kicks banned/shutdown players | Uses deprecated DS `OnUpdate`; `subscribePlayerNotifications = false`; cleanup bug `360s` vs comment 1hr; `sendNotification` unbound | Replace with Bedrock Script API admin command + world dynamic properties |
| `0038.luau` | `ServerScriptService.ServerModules.Notification.DataShard` | 21 | Random 14-shard DataStore selector | Anonymous factory `(name, scope) -> DataStore` | `_f.safelyGetDataStore`, `HttpService` | Opens `name..'_shard'..(1..14)` | Random per server via GUID mod 14 | Not needed on Bedrock |
| `0039.luau` | `ServerScriptService.ServerModules.DataPersistence` | 319 | DataStore persistence layer for saves, PC, Ro-Powers, PvP | `SaveData`, `LoadData`, `ROPowerSave`, `safetyCheck`; attaches `PVPBattleAwardsBP`, `incrementStreak`, `resetStreak`, `getStreak` onto `_f.BattleEngine` | `_f.BitBuffer`, `_f.BattleEngine`, `DataStoreService`, `RunService` | `PlayerDataV1`, `PCData`, `ROPowerBackups`, `PVPHourBattleHistoryV3`, `PVPWinStreak` (or `Lighting.TestData`/`TestPC` in Studio) | **No session locking; no `BindToClose`**; CoW offset PC chunking (`259,900B`); `PermanentPlayerData`/`StarterStats` deprecated | Map to Bedrock `world.setDynamicProperty` / `player.setDynamicProperty` (32KB/key limit -> keep sharding!) |
| `0040.luau` | `ServerScriptService.ServerModules.Marketplace` | 37 | Robux DevProduct & GamePass receipt dispatcher | `ProcessReceipt`, `PromptPurchaseFinished`, `PromptGamePassPurchaseFinished` | `_f.PlayerDataService`, `MarketplaceService`, `Players` | In-memory `purchaseHistory` (not persisted!); delegates to `pd:onDevProductPurchased` / `onAssetPurchased` | `purchaseHistory` lost on restart; dual GamePass+Asset hook | Replace with in-game currency / NPC unlocks / Bedrock Marketplace if applicable |
| `0050.luau` | `ServerScriptService.ServerModules.DataService` | 1088 | Master static DB compiler & `DataRequest` server | `_f.Database`, `completeBattle`, `Database:getBattle`, `DataService.fulfillRequest` | `_f.Utilities`, `_f.BitBuffer`, `_f.PlayerDataService`, 15 `ServerStorage.Data`/`BattleData` modules | Populates `_f.Database`; updates `PlayerData.currentChunk`, `currentObtainableItems`, `flags.landorusEnabled`; clones into `PlayerGui` | Badge-6 exploit gates on chunks 40/41/44; custom `Cresselia` (chunk54) & `Mew` (chunk57); commented Oct/Winter 2016 events; 5×5 `LocalIndoorsOrigin` grid | Port static JSON tables directly into BP TypeScript modules; no dynamic PlayerGui cloning needed |
| `0051.luau` | `ServerScriptService.ServerModules.Date` | 129 | Server calendar/CDT epoch utility | `getWeekdayName`, `getWeekId`, `getDayId`, `getDate` | `os.time` | Stateless | Hardcoded `RELEASE_DATE = 2015-10-24`, CDT `-5h` | Use JS `Date` / `Date.now()` in `@minecraft/server` |
| `0052.luau` | `ServerScriptService.ServerModules.Network` | 140 | Central RPC/event router & auth/honeypot security | `bindEvent`, `bindFunction`, `post`, `postAll`, `get`, `GenerateReport`, `postToDiscord` | `_f.safelyGetDataStore`, `_f.Utilities.uid`, `ReplicatedStorage`, `HttpService` | Creates `POST`/`GET`; writes `Doc.Reports`; leaks `keys[player]` table | Legacy `Remote/*` honeypots; `generate` kick; hardcoded Discord webhook; **no `\83\99` obfuscation** | Not needed as RPC layer in Bedrock (Script API runs server-side with UI forms/scriptevents) |
| `0054.luau` | `ServerScriptService.ServerModules.Misc` | 451 | Client launcher, day/night, shouts, submarine, PvP/trade relays, Doc logs | `Remote.Launch`, `GetWorldTime`, `ToggleSubmarine`, `BattleRequest`, `TradeRequest`, `UpdateTitle`, `GetPlayerPlaceInstanceAsync`, `Doc`, `_f.DocIllegal` | `_f.Utilities`, `_f.Network`, `_f.Context`, `_f.PlayerDataService` | Reads `_f.OwnerAdminTimeOverride`; writes `Lighting.TimeOfDay`, `Doc['4'/'wish3'/'1113941']`, character welds | `[OwnerAdmin]` time override hook; `30x` day/night (48 min/day); unvalidated client `Doc` write; 5-min `Funzy 9999` shouts; commented `WBag` & `AwardBadge` | Port day/night via `world.setTimeOfDay` in `system.runInterval`; port submarine as rideable/model swap |
| `0055.luau` | `ServerScriptService.ServerModules.PCService` | 322 | Transactional PC box session controller | `getStartPacket`, `nameBox`, `setWPaper`, `getPokemon`, `getSummary`, `nickname`, `getItem`, `takeItem`, `close`, `destroy` | `_f.Utilities`, `_f.ServerPokemon`, `_f.Database`, `_f.Network`, `Chat` | Mutates `PlayerData.party`, `pc.boxes`, `boxNames`, `boxWallpapers`, `currentBox`, `bag` | Missing party health/egg validation (`TODO` line 196); converts Shaymin Sky->Land on deposit; egg threshold `1450`; posts errors to Discord | Port PC logic as server-side TS class driven by `@minecraft/server-ui` `ActionFormData` |
| `0061.luau` | `ServerScriptService.ServerModules.PlayerDataService` | 4281 | Authoritative player state, 77 RPCs, 8 events, save/load, breeding, stamps, hoverboards, lottery | See Section 4.1–4.5 (all 85 RPCs + internal methods) | `_f.*`, `Region`, `Assets`, `UsableItemsClient`, `Chunks.roamingEncounter`, `Chat`, `MarketplaceService`, `BadgeService` | Owns all `PlayerDataByPlayer[player]` state; exports `_f.PlayerEventIndex` | Multiple critical bugs/exploits (Section 4.6): free `giveTicketItems`, free heal `getPartyPokeBalls`, all-7 RoPower bug, `self.hony` typo, repel double-halving, `PC_HasSpace` loop 50, 31 staff badges, `[OwnerAdmin]` export | Core domain model for Bedrock BP; fix all 18 bugs and replace BitBuffer strings with compact JSON/chunked dynamic properties |
| `0062.luau` | `ServerScriptService.ServerModules.PlayerDataService.GetShop` | 259 | Shop inventory generator (`pbemp`, `stnshp`, `bpstore`, `bp`, PokéMart) | Anonymous `(self, shopId) -> items` | `_f.Utilities.rc4`, `_f.Date` | Reads `self:countBadges()`, weekday | Includes community `bpstore` (Pokedollar BP items + Rare Candy 20k) & 32 Mega Stones + weekday balls; Ice Stone ungated | Direct data-table port to TS shop catalog |
| `0063.luau` | `ServerScriptService.ServerModules.Context` | 68 | PlaceId -> `'adventure'`/`'battle'`/`'trade'` world bootstrapper | Returns `context` string | `ServerStorage.SubContexts`, `ReplicatedStorage.Version`, `2v2Board`, `SpectateBoard` | Clears/swaps `MapChunks`/`Indoors`/`BattleScenes`; sets `Version.GameContext`; kicks guests outside adventure | `COLOSSEUM_ID=5471671498`, `RESORT_ID=5471699911`; identical `CreatorId==547358241` branch | Single-world Bedrock port can host Colosseum/Resort as separate dimension/regions |
| `0083.luau` | `ServerScriptService.OverhaulNotes` | 40 | Original `tbradm` MVC overhaul notes & egg icon math | Returns doc string | None | None | Explains 11-bit icon space & `1000 -> 1450` egg threshold migration | Reference doc only |
| `0084.luau` | `ServerScriptService.OverhaulNotes.Structure notes` | 123 | DTO schema notes (`etc`, party, summary, bag) | Comment-only doc | None | None | Documents server->client wire fields | Reference doc for TS interface definitions |
| `0085.luau` | `ServerScriptService.SDriver` | 198 | Master server entry script & `_f` bootstrapper | `install`, `_f.isDay`, `_f.safelyGetDataStore`, `safeLoadModel`, `/skip` chat handler | `ServerStorage`, `ServerModules`, `InsertService`, `DataStoreService`, `Players` | Organizes `MapChunks`/`Regions`/`SpawnBox`/physics; builds `_f`; spawns `Heatran`; `/skip` mutates PD | Custom modern owner `/skip` & `/skipintro` command (`trainerName='AurS'`, Lv.6 Mudkip, 10 Master Balls); Studio `fakeDataStore` | Equivalent to BP `main.ts` bootstrapper |
| `0086.luau` | `ServerScriptService.SDriver.SFramework` | 1 | Shared server `_f` table anchor | `return {}` | None | Shared server namespace | Reparented to `ServerScriptService` by `SDriver` | Replace with standard ES module imports |
| `0090.luau` | `ServerStorage.Utilities` | 1114 | Shared client/server utility & UI toolkit | `class`, `subclass`, `Create`, `Tween`, `Fade*`, `Teleport`, `Signal`, `fastSpawn`, `Sync`, `sound`/`loopSound`, `weightedRandom`, `rc4`, `Write`, `promptTextInput`, etc. | `Timing`, `CFrameInterpolator`, `Ascii85`, `FontDisplayService`, `RC4`, `HttpService` | Creates 5 `ScreenGui`s on client; tracks live class instances (`debugInstances=true`) | Hardcoded RC4 key `'Rx-7i3zv,6Rg]~t'`; modern `promptTextInput` modal (`UICorner`); Eclipse music `317469005` vol `.45` | Port pure TS helpers (`weightedRandom`, `toId`, math); drop Roblox GUI/Tween/RC4 |
| `0091.luau` | `ServerStorage.Utilities.Ascii85` | 236 | Ascii85 codec + 20-char GUID generator | `encode`, `decode`, `uid` (`id20`) | `HttpService:GenerateGUID` | Stateless | Fallback hex pad `'b3eaa1070acb43c8b0a39cfbdc343fa2'` | Use simple counter/UUID in TS |
| `0092.luau` | `ServerStorage.Utilities.Timing` | 411 | Easing curves & CSS cubic-bezier solver | 22 easing factories (`linear`..`cubicBezier`) | `math` | Stateless | Commented jQuery easing reference block | Optional if animating entities/particles |
| `0093.luau` | `ServerStorage.Utilities.FontDisplayService` | 422 | Sprite-sheet bitmap text renderer | `Preload`, `WriteToFrame`, `Write` | `FontCreator`, `ContentProvider`, `RenderStepped` | Creates `ImageLabel` glyph grids | Auto-replaces `Pokemon`->`Pok[e']mon`, `Flabebe`->`Flab[e']b[e']` | Bedrock uses native font / JSON UI / actionbar / forms |
| `0094.luau` | `ServerStorage.Utilities.FontDisplayService.FontCreator` | 198 | Bitmap font atlas loader & string sizer | `load`, `transformCharacter`, `getCharBounds`, `getStringSize` | Child font modules | Caches `loadedFonts` | Read-only proxy metatables | Not needed on Bedrock |
| `0095.luau` | `ServerStorage.Utilities.FontDisplayService.FontCreator.Avenir` | 147 | Avenir glyph atlas coordinate table | Returns font metadata table | None | Static table | Reuploaded atlas `rbxassetid://5011545323` (old `270154756`); special tokens `[e']`, `[M]`, `[F]`, `[$]` | Not needed on Bedrock |
| `0096.luau` | `ServerStorage.Utilities.CFrameInterpolator` | 79 | Stravant axis-angle SLERP CFrame interpolator | Returns `(c0, c1) -> (theta, interpFn)` | `CFrame`, `Vector3` | Stateless | Handles `cosTheta >= 0.999` & `<= -0.999` | Not needed on Bedrock |
| `0097.luau` | `ServerStorage.Utilities.RC4` | 85 | Pure-Lua stateless-per-call RC4 cipher | Returns `factory(salt) -> fn(data, astable, forceString)` | `math` | Stateless per call (copy-on-write S-box) | Auto-switches return to byte table if ciphertext contains `0x00` | Drop obfuscation on Bedrock (server-only TS) |
| `0474.luau` | `ServerStorage.src.Assets` | 272 | Master external Roblox asset ID catalog | `musicId`, `placeId`, `animationId` (R6/R15), `productId`, `passId`, `badgeId`, `badgeImageId` | `game.CreatorId` | Static config table | `CreatorId == 6803112` override; all default `RoPowers` set to `1057673873`; missing `LottoTicket`; modern `ContinueScreen = 140125260739338` | Replace with Bedrock RP sound/animation/texture manifest |
| `0610.luau` | `ServerStorage.Driver` | 418 | Master client bootstrapper, `_p` builder & honeypot | `_p.Network`, `_p.random`/`random2`, `_p.Repel`, `notifyShutdown`, `SystemChat`, debug hotkeys | `Utilities`, `Plugins`, `Assets`, `MasterControl`, `ReplicatedFirst.Waiting`, `PlaySoloAssistant` | Builds `_p`, destroys `Plugins`/`Utilities` ModuleScripts, starts `Intro`/`Menu`/`NPCChat`/`WalkEvents` | Honeypot metatable on `Plugins`; RC4 `player.Changed` kick; **`context == 'Battle'` case bug**; PlaySolo hook; debug keys `p`/`b`/`t` | Bedrock client is vanilla + RP JSON UI; no client script injection |
| `0611.luau` | `ServerStorage.Plugins` | 1 | Client honeypot target module | `return {}` | None | Turned into `_p` trap by `Driver` | Never holds real `_p` (real `_p` is local in `Driver`) | Not needed on Bedrock |
| `0612.luau` | `ServerStorage.Plugins.PlayerData` | 366 | Client player state mirror & `etc`/location codec | `formatMoney`, `completeEvent`, `getEtc`, `loadEtc`, `save`; binds `PDChanged`, `eventCompleted`, `badgeObtained`, `bpAwarded`, `ItemProductPurchased` | `_p.Network`, `_p.BitBuffer`, `_p.DataManager`, `_p.Events`, `_p.Menu`, `_p.Autosave` | Syncs client `money`, `bp`, `badges`, `completedEvents`, `location`, `repel` | `getEtc` halves repel steps (causing double-halve bug); `gym5` Y<80 safety teleport; `SpawnRegion`/`mining` unstuck recovery; single-arg `math.min(newTotal)` | Eliminated on Bedrock (server owns state directly) |
| `0613.luau` | `ServerStorage.Plugins.DataManager` | 507 | Client chunk, sprite, DB & runtime-module loader/cache | `loadChunk`, `getSprite`, `queueSpritesToCache`, `getData`, `getItemBundle`, `preloadModule`, `loadModule`, `preload`, `request`, `setLoading` | `_p.Network`, `_p.Chunk`, `ContentProvider`, `Lighting` | Caches `sprites`, `data`, `cachedModules`; loads chunks into `workspace` | `cleanCache()` short-circuited (`do return end`); grass mesh `12212520->510670078` upgrade; modern `task.spawn` in `preload`; Night `17:50-06:30` mirror | Bedrock streams chunks natively; port lighting/music triggers via region checks |
| `0614.luau` | `ServerStorage.Plugins.BitBuffer` | 650 | Bit-level serializer + Base64 random-access bitflags | `Create`, `Write/ReadUnsigned`, `Signed`, `String`, `Bool`, `Float`/`32`/`64`, `BrickColor`, `Rotation`, `CFrame`, `To/FromBase64`, static `SetBit`/`GetBit` | `BrickColor`, `CFrame` | Per-instance bit array | Custom `0.5` float fix; BrickColor `1005->42` hack; sign-magnitude signed ints; `0x10` string escape | Optional for dense bitflags in Bedrock, or use JSON/Base64 Uint8Array |
| `0629.luau` | `ServerStorage.Plugins.MarketClient` | 15 | Client purchase prompt helper | `promptProductPurchase`, `promptPurchase` | `MarketplaceService` | None | None | Not needed on Bedrock |
| `0653.luau` | `ServerStorage.Plugins.Autosave` | 123 | Client periodic autosave loop & floppy UI animation | `enable`, `disable`, `canSave`, `attemptSave`, `queueSave`, `animateSuccessfulAutosave` | `_p.PlayerData`, `_p.Menu`, `_p.MasterControl`, `_p.NPCChat`, `_p.Battle` | Tracks `enabled`, `lastSuccessfulAutosave` | `AUTOSAVE_INTERVAL = 120s`, retry `30s`; `queueSave()` is an incomplete no-op stub | Replace with server-side periodic `system.runInterval` save |
| `0668.luau` | `ServerStorage.Plugins.Date` | 129 | Client mirror of `ServerModules.Date` using server clock | `getWeekdayName`, `getWeekId`, `getDayId`, `getDate` | `ReplicatedStorage.Remote.GetWorldTime` | Stateless | Invokes server `GetWorldTime` on every unparameterized call | Not needed on Bedrock (server-side only) |
