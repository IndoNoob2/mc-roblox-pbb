# SYSTEM DEEP ANALYSIS 01: BOOT, FRAMEWORK, NETWORK & PERSISTENCE

## A. Purpose
Bootstrap the server (`_f`) and client (`_p`) frameworks, authenticate all client-server RPC traffic, replicate private assets/modules per player, and serialize/persist player profiles, Pokémon, PC boxes, and Ro-Powers.

## B. Entry Point
- **Server:** `ServerScriptService.SDriver` (`SCR_0085`) executes automatically on server start.
- **Client:** `ReplicatedFirst.Loading` (`SCR_0028`), `ReplicatedFirst.Chat` (`SCR_0029`), and `StarterPlayerScripts.Lunch` (`SCR_0712`) invoke `ReplicatedStorage.Remote.Launch:InvokeServer()` -> `ServerStorage.Driver` (`SCR_0610`).

## C. Dependencies
`ServerStorage.Utilities` (`RC4`, `Ascii85`, `Timing`, `FontDisplayService`, `CFrameInterpolator`), `Plugins.BitBuffer`, `ServerStorage.src.Assets`, `ServerModules.{Network,Context,DataService,DataPersistence,PlayerDataService,PCService,Misc,Notification,Marketplace,Date}`, `DataStoreService`, `RunService`, `HttpService`, `InsertService`.

## D. Data Flow
1. Server boot compiles 21 static `BattleData`/`Data` modules into `_f.Database` (`DataService`).
2. `PlayerAdded` loads `PlayerDataV1`, sharded `PCData`, and `ROPowerBackups` (or `Lighting.TestData`/`TestPC` in Studio) into `PlayerDataByPlayer[player]` (`PlayerDataService`).
3. Client fetches auth key (`GET('_gen')`), continue info, `etc`, and on-demand `DataRequest` bundles (`Chunk`, `Model`, `GifData`, `RuntimeModules`) cloned via `player.PlayerGui`.
4. Client sends `PDS:saveGame(etc)` manually, via 120s `Autosave`, or server triggers post-spin/dive/hoverboard/trade saves.

## E. Logic Flow
1. `SDriver` moves `workspace.chunk*`/`gym6` into `ServerStorage.MapChunks`, sets legacy `CustomPhysicalProperties(1,0.3,0.5)`, attaches `_f.levelCap = 80` and `_f.isDay()`, and installs `Network -> Context -> DataService -> Elo -> BattleEngine -> UsableItems -> PBStamps -> remaining ServerModules`.
2. `Context` branches on `PlaceId` (`5471671498` -> `battle`, `5471699911` -> `trade`, else `adventure`), pruning unused world models and publishing `ReplicatedStorage.Version.GameContext`.
3. `Misc:Launch` clones `Driver` + client modules once per player into `PlayerGui`. `Driver` builds local `_p`, installs honeypot metatable on `Plugins`, initializes plugins by `initPriority`, then destroys `Plugins` & `Utilities` ModuleScripts.
4. `PlayerDataService` routes 77 `publicFns` and 8 `publicEvents` on `PDS`, serializing `mainData` (v14) and `pcData` (v6) through `BitBuffer` Base64.

## F. State Management
- Authoritative player state lives in RAM inside `PlayerDataByPlayer[player]`.
- `PCService` opens transactional per-player snapshots (`pd.pcSession`) committed atomically on `closePC`.
- `Network` maintains `keys[player]` (strong table — never freed on leave).
- `Marketplace` maintains `purchaseHistory` (RAM-only — lost on restart).

## G. Event Flow
- `Players.PlayerAdded` -> load save + prefetch 8 GamePasses + bind `/skip` chat hook.
- `Players.ChildRemoved` -> `ROPowers_save()` + `pd:destroy()` (**no mainData save!**).
- `POST` / `GET` -> auth validation -> channel dispatch (`45` channels).
- `Notification_shard1..14.OnUpdate` -> `ShutdownEvent` broadcast.

## H. Validation
- `Network`: Validates 20-char Ascii85 auth key; 30 legacy remotes in `ReplicatedStorage.Remote` act as honeypots; `PDS` checks `publicFns`/`publicEvents` allowlists.
- `DataPersistence.safetyCheck`: Verifies 3 `;`, 4 `-`, no `,,`, and PC slot count parity before writing DataStore.
- **Confirmed Validation Gaps:** `PDS:giveTicketItems` unauthenticated, `PDS:getPartyPokeBalls` remote heal, `PDS:setHoverboard('Basic ...')` free unlock, `PDS:chooseName` unfiltered, `NaN` numeric bypasses, `PCService:close` missing healthy/non-egg party check, unvalidated `Doc` client writes.

## I. Failure Handling
- `getSaveData()` retries `LoadData` infinitely every `1.5s`.
- `saveGame()` retries `DataPersistence.SaveData` 3× (`0.1s` delay).
- Copy-on-write PC sharding writes new `PCData` shards before updating `PlayerDataV1` pointer to prevent partial-write corruption.
- `PlayerData:destroy()` crashes silently inside `pcall` due to typo `self.hony.foe` (`0061:L4255`).

## J. Persistence
15 DataStores (`PlayerDataV1`, `PCData`, `ROPowerBackups`, `PVPHourBattleHistoryV3`, `PVPWinStreak`, `EloRanks_*`, `EloMeta_*`, `TradeHistory`, `Doc`, `Banned`, `Notification_shard1..14`, `BannedPlayers`, arbitrary `AdminPanel`, plus disabled `Notification` and deprecated `PermanentPlayerData`/`StarterStats`). **No session locking and no `BindToClose`.**

## K. Output
Consistent server-authoritative player profile state, replicated chunks/DTOs, and Base64-compressed DataStore strings.

## L. Related Systems
Backbone of **every** gameplay subsystem (`BattleEngine`, `World/Chunks`, `UI/Menus`, `Economy`, `Trade/PvP`, `Mining`, `PBStamps`, `OwnerAdmin`).
