# NETWORK & CLIENT-SERVER ARCHITECTURE (PHASE 6)

> **Verification Status:** `VERIFIED` — 100% static audit of all `41` static Remote/Bindable instances, runtime-created `POST`/`GET` multiplexed remotes, `45` `_p`/`_f` network channels, `85` `PDS` RPCs, `18` `BattleEvent`/`BattleFunction` handlers, `43` `OwnerAdmin` commands, `AdminPanel` remotes, `RorianBraviary` relays, and all `15` Roblox platform services.

---

## 1. Dual-Layer Transport Architecture

The project uses a **centralized authenticated RPC bus** created at runtime by `ServerModules.Network` (`SCR_0052`) alongside legacy/third-party static remotes:

1. **Primary Multiplexed Bus (`ReplicatedStorage.POST` & `ReplicatedStorage.GET`, `0052.luau:8-13`):**
   - Created dynamically by server boot (`SDriver` -> `Network`).
   - **One-Time Session Auth Handshake (`0052.luau:61-100`, `0610.luau:61-94`):**
     1. Client `Driver` invokes `GET:InvokeServer('_gen')` once during boot.
     2. Server generates a 20-char Ascii85 GUID (`Utilities.uid()`) and stores `keys[player] = key`. Calling `_gen` twice kicks the player and logs to `Doc.Reports`. Calling legacy `'generate'` kicks immediately (`honeypot`).
     3. Every client `POST:FireServer(auth, channelId, ...)` and `GET:InvokeServer(auth, channelId, ...)` checks `auth == keys[player]`; mismatches are logged to `Doc.Reports` and dropped.
     4. **Memory Leak (`VERIFIED`):** `keys[player]` (`0052.luau:15`) is never deleted on `PlayerRemoving`.
   - **Multiplexing (`45` logical channels):** Server registers callbacks via `_f.Network:bindEvent(ch, fn)` / `bindFunction(ch, fn)` and pushes via `post(ch, player, ...)` / `postAll(ch, ...)`. Client mirrors via `_p.Network:bindEvent/bindFunction/post/get`.
2. **Active Legacy `ReplicatedStorage.Remote` Remotes (Only 2 of 32 Are Active!):**
   - `ReplicatedStorage.Remote.Launch` (`RemoteFunction`, `0054.luau:66`) — one-shot client code injection into `player.PlayerGui` (second call kicks & destroys player!).
   - `ReplicatedStorage.Remote.GetWorldTime` (`RemoteFunction`, `0054.luau:284`) — returns `os.time()` for `Plugins.Date`.
   - **THE OTHER 30 REMOTES IN `ReplicatedStorage.Remote` ARE HONEYPOTS (`0052.luau:45-58`)!** Firing/invoking any of them logs `'fired old event / invoked old function "<name>"'` directly to `DataStore('Doc').Reports`!
3. **Private Instance Replication Channel (`PlayerGui` Cloning):**
   - `ServerModules.DataService` (`0050.luau`) and `Misc:Launch` (`0054.luau`) clone private `ServerStorage` instances (`Driver`, `Plugins`, `MapChunks`, `Indoors`, `RuntimeModules`, `Models`) directly into `player.PlayerGui` so only the targeted client receives them; client `DataManager` moves them to `workspace`/`ReplicatedStorage` and sends `ChunkReceived` for cleanup (3s delay / 30s server TTL fallback).
4. **Disconnected Parallel Remote Stacks:**
   - `Workspace.AdminPanel` (`0001.luau`) dynamically creates `RemoteEvent`s inside `ReplicatedStorage` (with mismatched names and `PlayerAdded` connection leaks).
   - `ServerStorage.ThirdParty.RorianBraviary.RBModule` (`0465.luau`) uses per-GUI `Relay` `RemoteFunction`s (flooded at ~30 Hz by `Transmitter` `0466.luau`).
   - `Workspace.HD Admin` loads remote module `require(3239236979)` which manages its own opaque remotes (`EXTERNAL`).
   - `ServerStorage.Indoors.chunk13.HMMusicRoom.Baby Grand Piano.RemoteActivation` & `SubContexts.Resort.WorldModel.Hatch.HatchButtonClicked` (localized world triggers).

---

## 2. Authority Model & Trust Boundaries Audit (`VERIFIED`)

| Domain | Intended Authority | Actual Authority in Source | Critical Trust-Boundary Gaps (`VERIFIED`) |
|---|---|---|---|
| **Player Data, Inventory, Money, BP** | Server (`PlayerDataService`) | Mostly Server | **CRITICAL:** `PDS:giveTicketItems(1..5)` mints infinite free Mega Stones & Master Balls (`0061:L3235-3467`); `PDS:getPartyPokeBalls()` heals anywhere (`0061:L306-316`); `PDS:setHoverboard('Basic ...')` free unlock (`0061:L2268`); `PDS:chooseName` unfiltered (`0061:L426`); `NaN` bypass in `buyItem`/`sellItem`/`tossItem`/`buyWithBP`; `PDS:completeEvent('GiveAurSArceus')` prints Lv.100 6×31 IV `cheatSpeed=999` Arceus (`0056:L261`) |
| **Battle Simulation** | Server (`BattleEngine`) | Server | **MEDIUM:** 90-second PvP turn timer is strictly client-enforced; `tryRun` unconditionally returns `true` |
| **PC Storage** | Server (`PCService`) | Hybrid | **HIGH:** Party health/non-egg invariant is enforced client-side only (`PCService:L196` `TODO`) |
| **Trading** | Server (`TradeManager`) | Hybrid | **CRITICAL:** `untradable` check is client-only (`0061:L2701`); server doesn't verify `ready`/5s anti-scam lock; non-atomic P1/P2 DataStore save (`TradeManager:L295`) |
| **World Movement, Encounters, Repel, Eggs** | Hybrid | Client-triggered, Server-gated | Client counts steps (`WalkEvents`) & calls `PDS:completedEggCycle` (server enforces 30s/20s/15s cooldown) and wild battle requests; client sends `etc.location` CFrame on save |
| **Admin Systems** | Server | Fragmented across 9 checks | `OwnerAdmin` strictly server-enforced (`UserId == 542926867`); `AdminPanel` uses spoofable/weak username matching from replicated `Workspace` folder & arbitrary DataStore editor; `HD Admin` delegates server execution to opaque `require(3239236979)` |
| **Telemetry / Anti-Exploit** | Server | Unthrottled Client -> DS | `Report` (`0052:L122`) and `Doc` (`0054:L405`) allow any authenticated client to spam `DataStore('Doc'):UpdateAsync` without rate limits |
| **RorianBraviary Shop** | Third-Party | Broken Server Globals | `relay.OnServerInvoke` ignores `plyr` (`0465:L328`), uses 4 global variables across all players, allows regex DoS via `:match(KeyWord)` and clone DoS via `ResultsPerPage` |

---

## 3. Roblox Platform Service Integrations Audit (`VERIFIED`)

| Roblox Service | Scripts Using | Exact Architectural Role |
|---|---:|---|
| `Players` | 86 | Player lifecycle, character rigs, UserId/Name identity |
| `RunService` | 55 | `RenderStepped`/`BindToRenderStep` (15 binds), `IsStudio()` branching (Studio local save mode, `/skip`, `PlaySoloAssistant`) |
| `ReplicatedStorage` | 51 | `POST`/`GET`, legacy `Remote` honeypots, `Version.GameContext`, shared models & Mitis PBR templates |
| `UserInputService` / `ContextActionService` | 32 / 10 | Touch/mouse/keyboard input, mobile detection, Inkay `GetDeviceGravity()` |
| `DataStoreService` | 11 | 15 DataStores (`PlayerDataV1`, `PCData`, `EloRanks_*`, etc.) |
| `MarketplaceService` | 6 | `ProcessReceipt`, `UserOwnsGamePassAsync`, `PromptProductPurchase`, `PromptGamePassPurchase`, `GetProductInfo` (`ShutdownWarning`) |
| `BadgeService` | 6 | Gym 1–6 badges, Dex 100/250/400/550 badges, `JoinBadgeScript`, `MetOwnerBadgeScript` |
| `HttpService` | 7 | `JSONEncode`/`Decode`, `GenerateGUID` (Ascii85 `uid` & `DataShard`), **2 hardcoded Discord webhooks** (`Network:L130`, `Snitchbot:L2`), `RorianBraviary` (`google.com` probe, commented `roblox.plus`) |
| `TeleportService` | 4 | RTD cross-place teleports (`Main=5359699923`, `Battle=5471671498`, `Trade=5471699911`), friend-follow `GetPlayerPlaceInstanceAsync`, `LocalPlayerArrivedFromTeleport` (`passcode = 'PBB_RTD_aPo5idk<'`) |
| `MessagingService` | 3 | `Workspace.AdminPanel` cross-server `KickPlayer` & `Shutdown` topics (`_G.KickPlayerTopic`, `_G.ShutdownTopic`) |
| `MemoryStoreService` | **0** | `NOT FOUND` (hence zero cross-server session locking) |
| `InsertService` | 3 | Runtime `LoadAsset` for `Heatran` (`656180015`/`656169938`), `Diancie`/`Groudon` (`664719910`/`664720287`), and `RorianBraviary` catalog items |
| `TextChatService` / `Chat` | 0 / 8 | Legacy chat (`Enum.ChatVersion.LegacyChatService`); `Chat:FilterStringAsync` for trainer names & nicknames |
| `CollectionService` | **0** | `NOT FOUND` in gameplay scripts (only Studio UI tags) |
