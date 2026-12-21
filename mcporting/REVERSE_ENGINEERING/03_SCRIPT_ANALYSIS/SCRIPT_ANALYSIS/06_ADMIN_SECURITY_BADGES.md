# D6 Technical Dossier — Admin Systems, Security/Anti-Exploit, Badges & Backups

- **Target Place:** `Pengujian Beta` (`placeId: 96084932696793`)
- **Scope:** Partition `D6_ADMIN_SECURITY_BADGES` (50 assigned Luau scripts: `0001`–`0017`, `0020`–`0026`, `0057`, `0066`–`0082`, `0087`–`0089`, `0670`–`0674`) plus explicit cross-reference `0714` (`StarterPlayer.StarterPlayerScripts.HD Icon Remover`) and live-comparison / trust-boundary cross-references (`0018`, `0037`, `0052`, `0054`, `0055`, `0056`, `0058`, `0060`, `0061`, `0062`, `0085`, `0636`, `0637`, `0693`).
- **Evidence Standard:** Every claim cites exact script `fullPath` (and dump file ID), function/symbol name, and line numbers, tagged with `VERIFIED` / `PARTIALLY VERIFIED` / `INFERRED` / `UNKNOWN` / `NOT FOUND`.
- **Security Hygiene:** Live/legacy Discord webhook tokens discovered in source are redacted (`<REDACTED>`).

---

## Executive Summary

Static reverse engineering reveals **three full admin frameworks** (`OwnerAdmin`, `Workspace.AdminPanel`, `Workspace.HD Admin`) plus **four additional privileged/moderation surfaces** embedded in core PBB modules (`SDriver /skip`, `Notification` sharded ban/shutdown, `PlayerData:pdc`, and `PlayerEvents.GiveAurSArceus`) coexisting in the same place (`VERIFIED`):

| Subsystem | Scripts | Status | Authorization Basis | Security Posture |
|---|---:|---|---|---|
| **`ServerModules.OwnerAdmin`** | 17 (+5 backups) | Active (`SDriver` auto-install) | Strict server-side `UserId` allowlist (`[542926867]`) over authenticated `_f.Network` | **Strong** (strict validation, rate limit, owner-only UI delivery, audit log, TextService filtering) |
| **`Workspace.AdminPanel`** | 17 | Active unless `Disabled` (`UNKNOWN` runtime flag) | Username string match (`Player.Name`) against replicated `Workspace.AdminPanel.Admins` | **Critical Risk & Severely Broken** (username auth, `PlayerAdded` remote-connect leak, DataStore corruption bug, mismatched remote names, inverted join-ban check, kicks admin on ban) |
| **`Workspace.HD Admin` + Icon Remover** | 7 + 1 | Active unless `Disabled` (`UNKNOWN` runtime flag) | External `require(3239236979)`; legacy usernames (`FunTools` HeadAdmin, `minecraf_d` Mod), GamePass `11019625` (VIP), place Creator (Owner) | **High Risk** (external dynamic `require`, unpruned legacy staff usernames, VIP GamePass grants `Cmdbar` + Rank 1) |
| **`Snitchbot`, Badges & `ShutdownWarning`** | 4 (+1 client) | Mixed (`ShutdownWarning` reportedly disabled; `UNKNOWN` from raw `.luau` alone) | Hardcoded legacy UserId `22875524` (`MetOwnerBadgeScript`), hardcoded legacy webhook (`Snitchbot`), unauthenticated Asset-Name polling (`ShutdownWarning`) | **Medium–High Risk** (exposed legacy webhook tokens, tight polling rate-limit DoS if enabled, honeypot conflict on `ShuttingDownEvent`) |

---

## 1. `OwnerAdmin` Custom Suite (`ServerModules.OwnerAdmin` + 16 Sub-Modules)

### 1.1 Architecture & Data Flow (`VERIFIED`)

`ServerScriptService.ServerModules.OwnerAdmin` (`0066.luau`) is automatically discovered, moved under `SFramework`, and required as `_f.OwnerAdmin` by `ServerScriptService.SDriver` (`0085.luau:90-95, 110-114`). It is a self-contained, server-authoritative admin suite built on top of the game's existing `_f.Network` session-key transport (`0052.luau:61-108`) with zero new top-level `RemoteEvent`/`RemoteFunction` instances.

```mermaid
flowchart LR
    Opt["Plugins.Menu.Options (0636.luau)"] -->|"Network:get('OwnerAdmin','hello')"| Net["ServerModules.Network (0052.luau)"]
    Opt -->|"Network:get('OwnerAdmin','getUI')"| Net
    ClientUI["PlayerGui.OwnerAdminClient (cloned 0082.luau)"] -->|"Network:get('OwnerAdmin', action, ...)"| Net
    Net -->|"bindFunction('OwnerAdmin')"| Entry["OwnerAdmin (0066.luau)"]
    Entry -->|"isOwner(player)"| Perm["Permissions (0076.luau)"]
    Perm -->|"Unauthorized != hello"| Report["Network.GenerateReport -> DataStore 'Doc'/Reports"]
    Entry -->|"isRateLimited(player)"| RL["Tumbling Window 40 req / 10s"]
    Entry -->|"bootstrap / catalog / inspect / players"| Cat["Catalog (0081.luau)"]
    Entry -->|"run(cmdId, rawArgs, opts)"| Reg["Registry (0080.luau)"]
    Entry -->|"history"| Audit["AuditLog (0077.luau)"]
    Reg -->|"validateArgs()"| Val["Validator (0078.luau)"]
    Reg -->|"pcall(def.run, ctx, cleanArgs)"| Cmds["8 Command Modules (0067-0074.luau)"]
    Cmds --> Help["Helpers / api (0079.luau)"]
    Help --> Game["PlayerDataService / ServerPokemon / Network / Lighting"]
    Reg -->|"AuditLog:add()"| Audit
```

#### Core Module Inventory (`VERIFIED`)

1. **`ServerScriptService.ServerModules.OwnerAdmin` (`0066.luau`, 148L)** — Server entry point & dispatcher:
   - Wires `Config`, `Permissions`, `AuditLog`, `Validator`, `Helpers` (aliased `api`, with `api.Catalog = Catalog` attached at L23), `Registry`, and `Catalog` (L16–23).
   - Loads all `ModuleScript` children of `OwnerAdmin.Commands` alphabetically via `Registry:loadFolder(script:WaitForChild('Commands'))` (L35).
   - Implements fixed-window per-player rate limiting (`isRateLimited`, L38–48, weak-key `buckets` table, `40` requests per `10s`).
   - Exposes 8 server actions in `actions` (L51–103):
     - `hello(player)` (L53–55): returns `true` (used by `Menu.Options` to decide whether to render the `"Owner Admin"` button).
     - `getUI(player)` (L58–69): clones `script.ClientUI` into `player.PlayerGui` named `'OwnerAdminClient'` (idempotent if already present) and returns the cloned `ModuleScript`. Non-owners never receive the UI code.
     - `bootstrap(player)` (L71–83): returns `{version, categories, commands = Registry:describe(), players = Catalog:listPlayers(), ownerUserId = player.UserId, context = _f.Context, pouches, types, limits}`.
     - `players(player)` (L85–87): returns `Catalog:listPlayers()`.
     - `catalog(player, kind, query, filters, targetUserId)` (L89–91): returns `Catalog:search(...)`.
     - `inspect(player, targetUserId)` (L93–95): returns `Catalog:inspect(targetUserId)`.
     - `run(player, commandId, args, options)` (L97–99): returns `Registry:run(player, commandId, args, options)`.
     - `history(player)` (L101–103): returns `AuditLog:list(150)`.
   - Binds `_f.Network:bindFunction('OwnerAdmin', ...)` (L106–125) with `pcall` around `actions[action]`.
   - Prints `[OwnerAdmin] v1.0.0 ready: 43 commands registered` on boot (L127).
   - Creates `ServerStorage.OwnerAdminStudioTest` (`BindableFunction`) **only when `RunService:IsStudio()` is true** (L131–145) for Studio Command Bar testing.

2. **`OwnerAdmin.Config` (`0075.luau`, 68L)** — Central constants:
   - `VERSION = '1.0.0'` (L11).
   - `OWNER_USER_IDS = { [542926867] = 'Owner' }` (L14–16).
   - `RATE_LIMIT = { MAX = 40, WINDOW = 10 }` (L19).
   - `REPORT_COOLDOWN = 60` seconds (L22).
   - `AUDIT_LOG_SIZE = 300` entries in RAM (L25).
   - `MAX_SEARCH_RESULTS = 80` per catalog query (L28).
   - `LIMITS` (L31–44): `MAX_MONEY = 9999999`, `MAX_BP = 9999`, `MAX_ITEM_QTY = 99`, `MAX_LEVEL = 100`, `MAX_IV = 31`, `MAX_EV = 252`, `MAX_EV_TOTAL = 510`, `MAX_HAPPINESS = 255`, `MAX_STAMP_SPINS = 999`, `MAX_ANNOUNCE_LEN = 200`, `MAX_NICKNAME_LEN = 12`, `MAX_REASON_LEN = 120`.
   - `CATEGORIES` (L47–56): 8 UI sidebar tabs in order `Pokemon`, `Moves`, `Items`, `Player`, `Economy`, `Quests`, `World`, `Extras`.
   - `POUCHES` (L59): `{'Items', 'Medicine', 'Poké Balls', 'Berries', 'Key Items'}`.
   - `TYPES` (L62): 18 Pokémon types in `ServerPokemon:getTypes` numeric order (`Bug`..`Water`).
   - `RO_POWERS` (L65): 7 Ro-Power group labels (`Experience Boost`, `Egg Hatching Boost`, `Money Boost`, `EV Boost`, `Shiny Chance Boost`, `Legendary/Roaming Boost`, `Power 7`).

3. **`OwnerAdmin.Permissions` (`0076.luau`, 35L)** — Authorization & intrusion reporting:
   - `Permissions:isOwner(player)` (L12–18): validates instance type, `Players` membership, numeric `UserId >= 1`, and membership in `Config.OWNER_USER_IDS`.
   - `Permissions:reportUnauthorized(player, action)` (L21–31): throttled per player via weak-key `lastReport` (`Config.REPORT_COOLDOWN = 60`s); emits `warn(...)` and calls `_f.Network.GenerateReport(player, 'attempted OwnerAdmin action "' .. tostring(action) .. '"')` (which appends to `DataStore('Doc')` key `'Reports'`, verified in `0052.luau:24-43`).

4. **`OwnerAdmin.AuditLog` (`0077.luau`, 64L)** — In-memory ring buffer:
   - `summarize(v, depth)` (L10–28): formats instances, player target tables, DB entries, nested tables (max depth 1, max 8 fields), and truncates strings at 60 chars.
   - `AuditLog:add(owner, commandId, args, ok, message)` (L30–52): prepends `{time = os.time(), owner, command, args, ok, message}`, trims at `Config.AUDIT_LOG_SIZE` (300), and prints `[OwnerAdmin] ...` to server Output. Intentionally RAM-only (no DataStore writes).
   - `AuditLog:list(limit)` (L54–60): returns up to `limit` (default 100; `actions.history` asks for 150) newest-first entries.

5. **`OwnerAdmin.Validator` (`0078.luau`, 309L)** — Strict server-side argument schema sanitizer:
   - Guarantees commands never see raw client values; `Validator:validateArgs(cmd, raw)` (L281–305) checks required/default/empty handling and converts every argument through 13 typed validators (`types`, L160–272):
     - `number` (L162–169): rejects NaN/`±inf`, enforces `integer`, `min`, `max`.
     - `string` (L171–177): trims whitespace, enforces `minLen`, `maxLen` (default 100).
     - `boolean` (L179–182): strict `type(v) == 'boolean'`.
     - `choice` (L184–189): verifies value matches static `spec.options` or cached dynamic list `spec.choices`.
     - `player` (L191–202): resolves `UserId` via `Players:GetPlayerByUserId`, fetches `pd = _f.PlayerDataService[player]`; unless `spec.requireData == false`, requires `pd ~= nil` and `pd.gameBegan == true`. Returns `{player, pd, userId, name}`.
     - `pokemon` (L204–208, lookup L118–130): resolves by National Dex number or normalized `toId` string; rejects `entry.baseSpecies` (base species only — blocks direct Mega/alt-forme injection).
     - `move` (L210–214, lookup L131–139): resolves by move number or id; enforces `1 <= num <= 1023` (10-bit `ServerPokemon:serialize` limit) and rejects `entry.isZ` / `entry.isMax`.
     - `item` (L216–221, lookup L140–147): resolves by item number or id; enforces `1 <= num <= 1023` (10-bit serialize limit) and `entry.bagCategory` unless `spec.bagOnly == false`.
     - `event` (L223–226, L106–115): verifies string exists in `_f.PlayerEventIndex` (exposed by `PlayerDataService`, `0061.luau:3721`).
     - `chunk` (L228–231, L148–152): verifies string exists in both `_f.Database.ChunkData[id]` and `ServerStorage.MapChunks:FindFirstChild(id)`.
     - `partySlot` (L233–237): integer `1..6`.
     - `stats` (L239–253): 6-element integer array, each within `[spec.min or 0, spec.max or 255]`, optional sum cap `spec.total` (e.g., 510 for EVs).
     - `moves` (L255–270): table of up to 4 entries validated via `getMoveEntry`, deduplicated by `e.id`, capped by `spec.max or 4`.
   - 7 lazy-cached dynamic choice builders (`dynamicBuilders`, L35–97): `natures` (1–25 via `ServerPokemon.getNature`), `balls` (`ServerPokemon.balls`), `hoverboards` (`ServerStorage.Models.Hoverboards` children), `pouches` (1–5), `types` (18), `badges` (1–8), `roPowers` (1–7).

6. **`OwnerAdmin.Helpers` (`0079.luau`, 162L)** — Shared `api` façade wrapping base game systems:
   - `clamp` (L17–19); `filterBroadcast(text, fromPlayer)` (L22–29) using `TextService:FilterStringAsync(..., Enum.TextFilterContext.PublicChat):GetNonChatStringForBroadcastAsync()`.
   - `pdChanged(player, ...)` (L32–34) -> `_f.Network:post('PDChanged', player, ...)`.
   - `syncLead(pd)` (L37–42) -> pushes `firstNonEggLevel` & `firstNonEggAbility` via `PDChanged`.
   - `systemChat(player, text)` (L44–46) -> `_f.Network:post('SystemChat', player, text)`.
   - `describePokemon(p)` (L49–56), `prettyName(s)` (L59–62, decodes `[e']`/`[E']` to `é`/`É`).
   - `applyNickname(p, text)` (L66–74): delegates to `p:giveNickname(text)` (`ServerPokemon:filterNickname`); reverts to previous nickname if Roblox filter strips all non-`#`/whitespace chars.
   - `canSetAbilitySlot(p, slot)` (L77–85) & `setAbilitySlot(p, slot)` (L109–127): mutates `p.hiddenAbility` / `p.swappedAbility` against `p:getAbilityConfig()`.
   - `getPartyPokemon(pd, slot, allowEgg)` (L88–93), `getItemQuantity(pd, itemEntry)` (L96–99).
   - `setLevel(p, level)` (L102–106): sets `p.level`, recalculates `p.experience = p:getRequiredExperienceForLevel(level)` and `p:calculateStats()`.
   - `saveTarget(owner, target)` (L132–147): for self (`target.player == owner`), returns `{type = 'save'}` `clientAction` so the owner's client captures location/options `etc` and calls `_p.PlayerData:save()`; for other players, refuses if `isInBattle()`/`isInTrade()`, calls `pd:saveGame(pd.lastSaveEtc)` if they saved earlier in the session, or otherwise sends a `SystemChat` asking them to save manually.
   - `getAllLoadedTargets()` (L149–158): lists all connected players with `pd and pd.gameBegan`.

7. **`OwnerAdmin.Registry` (`0080.luau`, 202L)** — Command registration & execution pipeline:
   - `register(def)` (L31–54): validates unique string `id`, `run` function, valid category (fallback `'Extras'`), valid parameter types, default `persistence = 'permanent'`.
   - `loadFolder(folder)` (L56–76): alphabetically loads all `ModuleScript`s in `Commands`, invokes `factory(api)` under `pcall`.
   - `describe()` (L87–122): strips functions and resolves dynamic `choice` lists so `ClientUI` builds forms dynamically.
   - `run(owner, id, rawArgs, options)` (L125–198):
     1. Checks command existence and `def.contexts` against `_f.Context` (L127–133).
     2. Runs `Validator:validateArgs(def, rawArgs)` (L135–139); logs failures to `AuditLog`.
     3. If `def.blockInBattle`, rejects if ANY `player`-typed argument has `v.pd:isInBattle()` or `v.pd:isInTrade()` (L142–154).
     4. Executes `pcall(def.run, ctx, args)` where `ctx = {_f, owner, ownerPd, api}` (L156–168).
     5. If `result.ok and def.persistence == 'permanent' and options.saveNow`, calls `api.saveTarget(owner, v)` for each unique `player` argument (L182–194).
     6. Records execution in `AuditLog:add(...)` (L196) and returns `{ok, message, persistence, data, clientAction, sync, saveWarning}`.

8. **`OwnerAdmin.Catalog` (`0081.luau`, 269L)** — Read-only search, player list & inspector:
   - Lazily builds sorted caches for `pokemon` (base species only, by Dex #), `move` (validated moves, alphabetical), `item` (bag items only, alphabetical), `chunk` (validated map chunks, sorted numerically by `chunkN` then alphabetical) (L30–74).
   - `learnsetFor(speciesValue)` (L77–98): flattens `_f.Database.LearnedMoves[e.num]` (`levelUp`, `machine`, `egg`, `tutor`) into a move-number set.
   - `search(kind, query, filters, targetUserId)` (L172–185): supports `pokemon` (filter: `type`), `move` (filters: `type`, `category`, `learnableFor`), `item` (filter: `pouch`), `event` (filter: `status` = `done`/`todo` relative to `targetUserId`), `chunk`; caps query length at 40 chars and results at `MAX_SEARCH_RESULTS = 80`.
   - `listPlayers()` (L187–195): sorted `{userId, name, displayName, loaded}`.
   - `inspect(targetUserId)` (L198–265): full read-only snapshot (`trainerName`, `money`, `bp`, `stampSpins`, `currentChunk`, `inBattle`, `inTrade`, `badges[1..8]`, `dexSeen`/`dexOwned`, `questsDone`/`questsTotal`, `hoverboards`, `party[1..6]` with species/level/shiny/nature/ability/item/hp/happiness/IVs/EVs/moves, and `bag[1..5]` item lists).

9. **`OwnerAdmin.ClientUI` (`0082.luau`, 1,021L)** — Schema-driven owner GUI:
   - Delivered **exclusively** to owner's `PlayerGui` via `actions.getUI` (`0066.luau:58-69`), required by `Plugins.Menu.Options:openOwnerAdmin()` (`0636.luau:467-491`).
   - Builds `ScreenGui` (`OwnerAdminGui`, `DisplayOrder = 50`, `ResetOnSpawn = false`, auto-rescaled via `UIScale` clamped `0.45..1.25`) with dark theme (`bg = RGB(22,24,31)`, amber accent `RGB(255,176,46)`) (L14–29, L885–975).
   - Header bar (L901–930): target player picker, `Player Info` inspector button, `History` viewer button, `Auto-save after SAVES: ON/OFF` toggle (defaults `true`, L125), Close button.
   - Sidebar (L933–951): live command search box + 8 category buttons + persistence legend (`SAVES`/`TEMP`/`VIEW`).
   - Form builder (L524–845): dynamically constructs widgets for all 13 parameter types (`number`, `string`, `boolean`, `choice`, `player`, `pokemon`, `move`, `item`, `event`, `chunk`, `stats` with `All 31`/`Clear` helpers, `moves` 1–4 pickers with contextual `Learnable by <species>` filter chip, `partySlot` 2x3 live party grid).
   - Client safety UX (L830–842): automatically prompts a confirmation modal for `cmd.confirm`, `cmd.danger`, OR **any `permanent` command targeting a player other than the owner**.
   - Executes server-approved `clientAction`s (`clientActions`, L355–454):
     - `save`: calls `_p.PlayerData:save()` if not in battle/trade (L357–364).
     - `walkSpeed`: calls `_p.RunningShoes:setSpeedMultiplier('OwnerAdmin', m)` or `removeSpeedMultiplier('OwnerAdmin')` if `m == 1` (L366–374).
     - `teleportCFrame`: calls `Utilities.Teleport(action.cframe)` (L376–380).
     - `teleportChunk`: adventure-only; closes UI, disables walk, unequips Hoverboard, fades to black, teleports to SpawnBox, tears down indoor cam/RoomMusic/current chunk, calls `_p.DataManager:loadChunk(action.chunk)`, resets camera, then teleports to `thenCFrame` or calls `_p.Menu.options:getUnstuck(true)` (with fallback downward raycast onto `chunk.map:GetBoundingBox()` if `getUnstuck` moved `< 5` studs), fades back in, re-enables walk (L382–434).
     - `enableFeatures`: calls `_p.RunningShoes:enable()` for `'RunningShoesGiven'` and `_p.Menu.rtd:enable()` for `'ReceivedRTD'` (L436–442).
   - Executes `applySync(sync)` (L456–464): clears `_p.PlayerData.completedEvents[e]` for `sync.resetEvents` and `_p.PlayerData.badges[b]` for `sync.removeBadges` on the owner's local mirror.

---

### 1.2 Exact Authorization & Trust Rules (`VERIFIED`)

| Rule | Implementation | Exact Citation |
|---|---|---|
| **Allowed UserIds** | Single hardcoded owner: **`542926867`** (`'Owner'`) | `OwnerAdmin.Config` (`0075.luau:14-16`) |
| **Permission Levels** | Binary (Owner vs Non-Owner). No sub-admin / moderator tiers. | `OwnerAdmin.Permissions` (`0076.luau:12-18`) |
| **`game.CreatorId` check** | **NOT USED.** Ownership is strictly `Config.OWNER_USER_IDS[id] ~= nil`, NOT `game.CreatorId`. | `OwnerAdmin.Permissions` (`0076.luau:12-18`) |
| **Studio bypass** | **NONE.** `id < 1` is explicitly rejected (`guests / local test players never qualify`), so local multi-client Studio players (`-1`, `-2`) are denied. `RunService:IsStudio()` only mounts `ServerStorage.OwnerAdminStudioTest` (`BindableFunction`), which still enforces `Permissions:isOwner(p)`. | `0076.luau:15-17`, `0066.luau:131-145` |
| **Connection & Type Validation** | `typeof(player) == 'Instance'`, `player:IsA('Player')`, `player.Parent == Players`, `type(id) == 'number' and id >= 1`. | `0076.luau:13-16` |
| **Transport Authentication** | Bound via `_f.Network:bindFunction('OwnerAdmin', ...)`, which first verifies per-player one-time session key `auth == keys[player]` before reaching OwnerAdmin. | `0066.luau:106`, `0052.luau:71-100` |
| **Unauthorized Handling** | Action `'hello'` quietly returns `false`; any other action calls `Permissions:reportUnauthorized` (60s cooldown `warn` + `_f.Network.GenerateReport` -> `DataStore('Doc')` key `'Reports'`) and returns `{ok=false, message='Not authorized.'}`. | `0066.luau:108-113`, `0076.luau:21-31` |
| **Rate Limiting** | Fixed 10-second tumbling window per owner, max `40` requests per window; checked after `isOwner`. | `0066.luau:38-48, 114-116`, `0075.luau:19` |
| **Client UI Isolation** | `ClientUI` stays in `ServerScriptService`; cloned to `PlayerGui` only after server verifies `isOwner` in `actions.getUI`. | `0066.luau:58-69`, `0636.luau:339-341, 472` |

---

### 1.3 Complete Command Catalog (43 Commands Across 8 Modules) (`VERIFIED`)

> **Common conventions:**
> - `TARGET` = `{key='target', type='player', required=true}` (requires `pd.gameBegan == true` unless noted `requireData=false`).
> - `SLOT` = `{key='slot', type='partySlot', required=true}` (integer `1..6`).
> - When `persistence == 'permanent'` and UI toggle `saveNow` is ON, `Registry:run` (`0080.luau:182-194`) automatically invokes `api.saveTarget(owner, target)` after command success (emitting `clientAction={type='save'}` for self, or `pd:saveGame(pd.lastSaveEtc)` / `SystemChat` prompt for others).

#### A. `Commands.Pokemon` (`0067.luau`, 6 commands)

| Command ID (Lines) | Persistence & Guards | Arguments & Constraints | Exact Game-State Mutations | Network / Client Side Effects |
|---|---|---|---|---|
| **`pokemon.give`** (L51–120) | `permanent`, `blockInBattle` | `target` (req), `species` (`pokemon`, req, base species only), `level` (`1..100`, int, def `5`), `shiny` (bool, def `false`), `nature` (`natures`, opt), `ability` (`keep`/`1`/`2`/`hidden`, def `keep`), `ivMode` (`random`/`perfect`/`custom`, def `random`), `ivs` (`stats` `0..31`, opt), `evs` (`stats` `0..252`, total `<=510`, opt), `moves` (`moves` max 4, opt), `item` (`item`, opt), `pokeball` (`balls`, def `1`), `nickname` (`string` `<=12`, opt), `untradable` (bool, def `false`), `allowRestricted` (bool, def `false`) | Checks `pd:PC_HasSpace()`; checks `_f.ServerPokemon.isIllegal` unless `allowRestricted`; builds `pd:newPokemon(data)`; applies `api.setAbilitySlot`, `api.applyNickname`, `p:calculateStats()`, `p.hp = p.maxhp`; places in party or PC via `pd:caughtPokemon(p)` (which also calls `pd:onOwnPokemon(p.num)`). | `PDChanged` (`firstNonEggLevel`, `firstNonEggAbility` via `api.syncLead`); `UpdatePlayerlist` (via `onOwnPokemon` -> `updatePlayerListEntry(true)`, may award Dex badges). **Note:** If `allowRestricted=true` and owner `542926867` is not in `ServerPokemon`'s legacy `whitelist` (`0060.luau:22-48`), `ServerPokemon:new` sets `pd.hasIllegalPokemon = true` and logs to `DataStore('Doc')/'1113941'`. Also minor ordering bug: `newPokemon` runs before `setAbilitySlot` check (L105–107). |
| **`pokemon.edit`** (L121–179) | `permanent`, `blockInBattle` | `target`, `slot` (non-egg), `level` (`1..100`), `nature` (`natures`), `shiny` (`keep`/`yes`/`no`, def `keep`), `ability` (`keep`/`1`/`2`/`hidden`, def `keep`), `ivs` (`0..31`), `evs` (`0..252`, total `<=510`), `happiness` (`0..255`), `item` (`item`), `removeItem` (bool, def `false`), `nickname` (`<=12`), `clearNickname` (bool, def `false`) | Pre-checks `api.canSetAbilitySlot` before any write; mutates `p.nature`, `p.shiny`, ability flags, `p.ivs`, `p.evs` (clears `p.evsFiltered`), `p.happiness`, `p.item`, `p.nickname` (via `applyNickname`), `api.setLevel` or `p:calculateStats()`. Refuses if 0 fields changed. | `PDChanged` (`firstNonEggLevel`, `firstNonEggAbility` via `api.syncLead`). |
| **`pokemon.remove`** (L180–203) | `permanent`, `blockInBattle`, `danger`, `confirm` | `target`, `slot` (eggs allowed) | Refuses to remove the last non-egg party Pokémon (`nonEggCount(pd) <= 1`). Calls `table.remove(pd.party, a.slot)` and `p:destroy()`. | `PDChanged` (`firstNonEggLevel`, `firstNonEggAbility` via `api.syncLead`). |
| **`pokemon.heal`** (L204–216) | `permanent`, `blockInBattle` | `target` | Calls `pd:heal()` (restores HP, clears status, restores all move PP to `maxpp`). | None (party HP fetched on demand via `PDS.getParty`). |
| **`pokemon.maxParty`** (L217–239) | `permanent`, `blockInBattle`, `confirm` | `target`, `level` (`1..100`, int, def `50`) | Loops `pd.party`: for every non-egg, runs `api.setLevel(p, a.level)` and `p.hp = p.maxhp`. | `PDChanged` via `api.syncLead`. |
| **`pokemon.hatchEggs`** (L240–259) | `permanent`, `blockInBattle` | `target` | Sets `p.eggCycles = 1` on every non-fossil egg (`p.egg and not p.fossilEgg`) in `pd.party`. Fails if 0 eggs. | None (triggers normal hatch on next client egg cycle). |

#### B. `Commands.Moves` (`0068.luau`, 5 commands)

| Command ID (Lines) | Persistence & Guards | Arguments & Constraints | Exact Game-State Mutations | Network / Client Side Effects |
|---|---|---|---|---|
| **`moves.setMoveset`** (L32–53) | `permanent`, `blockInBattle` | `target`, `slot` (non-egg), `moves` (`moves`, req, 1–4 unique moves), `learnableOnly` (bool, def `false`) | Optional `Catalog.learnsetFor` validation; overwrites `p.moves = {{id=...}, ...}` (implicit full PP since `pp` is nil -> `maxpp`). | None. |
| **`moves.teach`** (L54–89) | `permanent`, `blockInBattle` | `target`, `slot` (non-egg), `move` (`move`, req), `replace` (`1..4`, int, opt), `learnableOnly` (bool, def `false`) | Rejects duplicates; optional learnset check; appends `{id = a.move.id}` if `<4` moves and no `replace`, else replaces `p.moves[a.replace]` (or appends if slot empty). | None. |
| **`moves.forget`** (L90–107) | `permanent`, `blockInBattle` | `target`, `slot` (non-egg), `moveIndex` (`1..4`, int, req) | Rejects if move slot empty or `#p.moves <= 1`; calls `table.remove(p.moves, a.moveIndex)`. | None. |
| **`moves.giveTM`** (L108–128) | `permanent` | `target`, `number` (`1..110`, int, req), `isHM` (bool, def `false`) | Verifies existence in `_f.Database.Machines.hms`/`tms`; calls `pd:obtainTM(a.number, a.isHM)` (sets bit in `pd.hms`/`pd.tms`). | None. |
| **`moves.giveAllTMs`** (L129–144) | `permanent`, `confirm` | `target` | Loops all `Machines.tms` and `Machines.hms`, calling `pd:obtainTM(num, false/true)`. | None. |

#### C. `Commands.Items` (`0069.luau`, 5 commands)

| Command ID (Lines) | Persistence & Guards | Arguments & Constraints | Exact Game-State Mutations | Network / Client Side Effects |
|---|---|---|---|---|
| **`items.give`** (L30–46) | `permanent`, `blockInBattle` | `target`, `item` (`item`, req, bag items only), `quantity` (`1..99`, int, def `1`) | Rejects if current qty `>= 99`; calls `pd:addBagItems({id = a.item.id, quantity = a.quantity})` (capped at 99). | None (bag fetched via `PDS.getBagPouch`). |
| **`items.remove`** (L47–64) | `permanent`, `blockInBattle`, `confirm` | `target`, `item`, `quantity` (`1..99`, int, def `1`) | Rejects if current qty `<= 0`; calls `pd:incrementBagItem(a.item.num, -math.min(current, a.quantity))`. | None. |
| **`items.setQuantity`** (L65–77) | `permanent`, `blockInBattle` | `target`, `item`, `quantity` (`0..99`, int, req) | Computes delta via local `setQuantity` (L14–27): calls `addBagItems` (from 0) or `incrementBagItem(item.num, delta)` (0 removes entry). | None. |
| **`items.givePack`** (L78–106) | `permanent`, `blockInBattle` | `target` | Ensures at least 99 each of `pokeball`, `greatball`, `ultraball`, `potion`, `superpotion`, `hyperpotion`, `fullrestore`, `revive`, `maxrepel`, and 10 `masterball` via `setQuantity(pd, item, math.max(targetQty, current))`. | None. |
| **`items.clearPouch`** (L107–123) | `permanent`, `blockInBattle`, `danger`, `confirm` | `target`, `pouch` (`pouches` `1..5`, req) | Sets `pd.bag[a.pouch] = {}`. | None. |

#### D. `Commands.Economy` (`0070.luau`, 6 commands)

| Command ID (Lines) | Persistence & Guards | Arguments & Constraints | Exact Game-State Mutations | Network / Client Side Effects |
|---|---|---|---|---|
| **`economy.setMoney`** (L24–34) | `permanent` | `target`, `amount` (`0..9999999`, int, req) | Clamps `0..MAX_MONEY`; calls `pd:addMoney(amount - pd.money)`. | `PDChanged` (`'money', pd.money` via `pd:addMoney`, `0061.luau:1528`). |
| **`economy.addMoney`** (L35–48) | `permanent` | `target`, `amount` (`-9999999..9999999`, int, req) | Sets `pd.money` to clamped `pd.money + a.amount` via `pd:addMoney(delta)`. | `PDChanged` (`'money', pd.money`). |
| **`economy.setBP`** (L49–59) | `permanent` | `target`, `amount` (`0..9999`, int, req) | Sets `pd.bp = clamp(amount, 0, MAX_BP)`. | `PDChanged` (`'bp', pd.bp` via `api.pdChanged`). |
| **`economy.awardBP`** (L60–72) | `permanent` | `target`, `amount` (`1..9999`, int, req) | Calls `pd:addBP(a.amount, true)` (caps at 9999). | `bpAwarded` (`amount, pd.bp` popup via `pd:addBP`, `0061.luau:1535`). |
| **`economy.setStampSpins`** (L73–84) | `permanent` | `target`, `amount` (`0..999`, int, req) | Sets `pd.stampSpins = a.amount`. | None (note: does not post `'uPBSpins'`). |
| **`economy.rewardAll`** (L85–119) | `permanent`, `confirm` | `money` (`0..9999999`, def `0`), `bp` (`0..9999`, def `0`), `item` (`item`, opt), `quantity` (`1..99`, def `1`), `message` (`string` `<=200`, opt) | Requires at least one of money/bp/item. Filters optional `message` via `api.filterBroadcast` (aborts if filter fails). Loops `api.getAllLoadedTargets()`: adds money, `addBP(bp, true)`, adds item (skipping players in battle/trade). | `PDChanged` (`money`), `bpAwarded`, and `SystemChat` (`'[Owner] ' .. msg`) per loaded player. **Note:** Because `rewardAll` has no `player`-typed param, `Registry:run`'s `saveNow` loop does NOT auto-save targets (message explicitly tells owner: `"Players must save to keep it."`). |

#### E. `Commands.Quests` (`0071.luau`, 7 commands)

| Command ID (Lines) | Persistence & Guards | Arguments & Constraints | Exact Game-State Mutations | Network / Client Side Effects |
|---|---|---|---|---|
| **`quests.complete`** (L25–39) | `permanent` | `target`, `event` (`event` from `_f.PlayerEventIndex`, req) | Rejects if already set; sets `pd.completedEvents[a.event] = true` (flag only; does NOT execute event callback or rewards). | `_f.Network:post('eventCompleted', target.player, a.event)`. |
| **`quests.reset`** (L40–61) | `permanent`, `confirm` | `target`, `event` (req) | Rejects if not set; sets `pd.completedEvents[a.event] = nil`. | If target is owner: returns `{sync = {resetEvents = {a.event}}}` (applied to client `_p.PlayerData.completedEvents` by `ClientUI:applySync`). Other players require save+rejoin. |
| **`quests.badge`** (L62–86) | `permanent` | `target`, `badge` (`1..8`, req), `remove` (bool, def `false`) | If `remove`: sets `pd.badges[a.badge] = nil` + `pd:updatePlayerListEntry()`. Else: calls `pd:winGymBadge(a.badge)` (sets badge, awards Roblox Gym badge via `BadgeService:AwardBadge`, updates playerlist). | On give: `UpdatePlayerlist` + `badgeObtained` (`0061.luau:1885-1886`). On remove: `UpdatePlayerlist` + `{sync = {removeBadges = {a.badge}}}` if target is owner. |
| **`quests.allBadges`** (L87–105) | `permanent`, `confirm` | `target` | Calls `pd:winGymBadge(i)` for every missing badge `i = 1..8`. | `UpdatePlayerlist` + `badgeObtained` per newly granted badge + Roblox `BadgeService:AwardBadge`. |
| **`quests.dexEntry`** (L106–130) | `permanent` | `target`, `species` (`pokemon`, req), `state` (`owned`/`seen`/`none`, def `owned`) | Calls `pd:onOwnPokemon(num)`, or `unownPokemon` + `onSeePokemon`, or `unownPokemon` + `unseePokemon`. | `UpdatePlayerlist` (and Dex completion Roblox badges on `owned`). |
| **`quests.completeDex`** (L131–155) | `permanent`, `confirm` | `target`, `state` (`owned`/`seen`, def `owned`) | Directly mutates `pd.pokedex` bits via `_f.BitBuffer.SetBit` for all numeric keys in `_f.Database.PokemonByNumber` (`num*2-1` seen, `num*2` owned); calls `pd:updatePlayerListEntry(true)`. | `UpdatePlayerlist` + awards Roblox Dex completion badges via `BadgeService:AwardBadge`. |
| **`quests.hoverboard`** (L156–179) | `permanent` | `target`, `board` (`hoverboards`, req) | Appends `a.board` to `pd.ownedHoverboards` (cap 31, matching 5-bit `serialize` count at `0061.luau:3860`), sets `pd.completedEvents.hasHoverboard = true`, sets `pd.currentHoverboard = a.board` if currently empty. | `_f.Network:post('eventCompleted', target.player, 'hasHoverboard')` if not already completed. |

#### F. `Commands.Player` (`0072.luau`, 7 commands)

| Command ID (Lines) | Persistence & Guards | Arguments & Constraints | Exact Game-State Mutations | Network / Client Side Effects |
|---|---|---|---|---|
| **`player.inspect`** (L20–32) | `readonly` | `target` (`requireData = false`) | Read-only: calls `api.Catalog:inspect(a.target.userId)`. | Returns `{data = {inspect = info}}` rendered in ClientUI Output panel. |
| **`player.save`** (L33–44) | `permanent` | `target` | Calls `api.saveTarget(ctx.owner, a.target)` -> for non-owner, executes `pd:saveGame(pd.lastSaveEtc)` (writes `PlayerDataV1` & `PCData` DataStores). | For owner: returns `{clientAction = {type = 'save'}}`. For non-owner without `lastSaveEtc`: posts `SystemChat` asking player to save. |
| **`player.teleportArea`** (L45–59) | `temporary`, `selfOnly`, `contexts={'adventure'}` | `chunk` (`chunk`, req) | Rejects if owner is in battle. No direct server mutation. | Returns `{clientAction = {type = 'teleportChunk', chunk = a.chunk}}` (client loads chunk via `DataManager:loadChunk` & `getUnstuck(true)`). |
| **`player.goTo`** (L60–82) | `temporary`, `contexts={'adventure'}` | `target` (`requireData = false`) | Rejects self or missing `HumanoidRootPart`. Computes `cf = tRoot.CFrame * CFrame.new(0, 0, 4)`. | If different chunk: `{clientAction = {type = 'teleportChunk', chunk = theirChunk, thenCFrame = cf}}`. Else: `{clientAction = {type = 'teleportCFrame', cframe = cf}}`. |
| **`player.bring`** (L83–104) | `temporary`, `confirm`, `contexts={'adventure'}` | `target` | Rejects self, target in battle, mismatched `currentChunk`, or missing roots. Sets `tRoot.CFrame = myRoot.CFrame * CFrame.new(0, 0, -4)` server-side. | Character CFrame replicates to target client. |
| **`player.walkSpeed`** (L105–116) | `temporary`, `selfOnly` | `multiplier` (`0.5..5`, number, def `2`) | None server-side. | Returns `{clientAction = {type = 'walkSpeed', multiplier = a.multiplier}}` -> `_p.RunningShoes:setSpeedMultiplier('OwnerAdmin', m)`. |
| **`player.kick`** (L117–136) | `temporary`, `danger`, `confirm` | `target` (`requireData = false`), `reason` (`string` `<=120`, def `'Removed by the game owner.'`) | Rejects self; filters `reason` via `api.filterBroadcast` (fallback default text); calls `a.target.player:Kick(reason)`. | Disconnects target player immediately. |

#### G. `Commands.World` (`0073.luau`, 5 commands)

| Command ID (Lines) | Persistence & Guards | Arguments & Constraints | Exact Game-State Mutations | Network / Client Side Effects |
|---|---|---|---|---|
| **`world.setTime`** (L15–32) | `temporary`, `contexts={'adventure'}` | `hour` (`0..23`, int, req), `minute` (`0..59`, int, def `0`) | Sets `_f.OwnerAdminTimeOverride = '%d:%02d:00'` (read by patched `Misc` loop, `0054.luau:437-439`) and `Lighting.TimeOfDay = t`. | `Lighting.TimeOfDay` replicates to all clients. |
| **`world.resumeTime`** (L33–46) | `temporary`, `contexts={'adventure'}` | *(none)* | Rejects if not frozen; sets `_f.OwnerAdminTimeOverride = nil`. | `Misc` day/night loop resumes real-time progression within 10s. |
| **`world.announce`** (L47–60) | `temporary` | `message` (`string` `1..200`, req) | Filters text via `api.filterBroadcast` (aborts if filter fails). | `_f.Network:postAll('SystemChat', '[Owner] ' .. filtered)`. |
| **`world.healAll`** (L61–78) | `permanent` | *(none)* | Loops `api.getAllLoadedTargets()`: calls `t.pd:heal()` on every player not currently in battle. | None (no `player` param -> not auto-saved by `saveNow`). |
| **`world.serverInfo`** (L79–98) | `readonly` | *(none)* | Read-only snapshot of `_f.Context`, player list with `@currentChunk`, server uptime (`os.time() - startedAt`), `Lighting.TimeOfDay` + frozen state. | Returned as output message string. |

#### H. `Commands.Extras` (`0074.luau`, 2 commands)

| Command ID (Lines) | Persistence & Guards | Arguments & Constraints | Exact Game-State Mutations | Network / Client Side Effects |
|---|---|---|---|---|
| **`extras.roPower`** (L18–39) | `temporary` *(note below)* | `target`, `power` (`roPowers` `1..7`, req), `level` (`0`/`1`/`2`, def `1`) | Calls `pd:ROPowers_setTimePurchasedAndLevelForPower(a.power, a.level > 0 and os.time() or 0, a.level)` and `pcall(function() pd:ROPowers_save() end)`. | **Nuance:** Although labeled `temporary`, `ROPowers_save()` writes to `DataStore('ROPowerBackups')` (`0039.luau:196-200`), so the 1-hour boost persists across rejoins within the hour. Does **not** fire `'rpActivate'` to client, so client Ro-Power HUD icon won't update until rejoin/status fetch. |
| **`extras.unlockFeatures`** (L40–61) | `permanent` | `target` | Sets `pd.completedEvents.RunningShoesGiven = true` and `pd.completedEvents.ReceivedRTD = true` (skipping already-completed ones; fails if both already done). | `_f.Network:post('eventCompleted', target.player, e)` for each unlocked event; if target is owner, also returns `{clientAction = {type = 'enableFeatures', events = done}}` to enable RunningShoes/RTD immediately without rejoin. |

---

### 1.4 Exact `OwnerAdmin_Backups` Diff Analysis (`VERIFIED`)

All 5 backup scripts in `ServerStorage.OwnerAdmin_Backups` were compared line-by-line and byte-for-byte against their live counterparts in `ServerScriptService` and `ServerStorage.Plugins`. **Total OwnerAdmin footprint on the base PBB codebase is only 3 minimal hooks across 3 files**, plus 2 unrelated Roblox API/UI modernizations discovered in the same diffs:

| Backup Script (Size) | Live Script (Size) | Line / Byte Delta | Exact Diff Summary |
|---|---|---:|---|
| **`0670.luau`** `PlayerDataService__ORIGINAL` (4,277L / 122,252B) | **`0061.luau`** `ServerModules.PlayerDataService` (4,281L / 122,482B) | **+4L / +230B** | **Patch 1 (Non-OwnerAdmin Roblox API fix, `0061.luau:1550-1553`, +3L / +128B):** In `PlayerData:ownsGamePass`, added `MarketplaceService:UserOwnsGamePassAsync(self.userId, passId)` check prior to legacy `PlayerOwnsAsset(self.player, passId)` fallback.<br>**Patch 2 (OwnerAdmin hook, `0061.luau:3721`, +1L / +102B):** Added `_f.PlayerEventIndex = indexToEvent -- [OwnerAdmin] read-only reference to the saved quest/event list` right after the 104-entry `indexToEvent` table. Byte math (`128 + 102 = 230B`) confirms zero other modifications. |
| **`0671.luau`** `PlayerDataService__ORIGINAL.GetShop` (260L / 8,052B) | **`0062.luau`** `PlayerDataService.GetShop` (260L / 8,052B) | **0L / 0B** | **Byte-for-byte identical.** Cloned automatically as a child of `PlayerDataService` when taking the backup. |
| **`0672.luau`** `Misc__ORIGINAL` (446L / 13,565B) | **`0054.luau`** `ServerModules.Misc` (451L / 13,759B) | **+5L / +194B** | **Single OwnerAdmin hook (`0054.luau:437-445`):** Inside the `if _f.Context == 'adventure'` Day/Night loop, wrapped real-time `os.time()*30` calculation with `local override = _f.OwnerAdminTimeOverride; if override then lighting.TimeOfDay = override else ... end` so `world.setTime` freezes the clock cleanly. |
| **`0673.luau`** `Menu_Options__ORIGINAL` (442L / 12,511B) | **`0636.luau`** `Plugins.Menu.Options` (494L / 14,433B) | **+52L / +1,922B** | **Change 1 (Non-OwnerAdmin UI fix, `0636.luau:204-205`, 0 net lines):** Updated backdrop `bg` from `UDim2.new(1.0, 0, 1.0, 36)` / `Y=-36` to `64` / `-64` for modern Roblox topbar inset.<br>**Change 2 (OwnerAdmin button, `0636.luau:337-361`, +25L):** Inside `options:open()`, calls `_p.Network:get('OwnerAdmin', 'hello')` in `fastSpawn`; if `isOwner == true`, creates golden button `'Owner Admin'` (`RGB(214,148,32)`) invoking `self:openOwnerAdmin()`.<br>**Change 3 (OwnerAdmin loader, `0636.luau:466-491`, +27L):** Adds `options:openOwnerAdmin()`, debounced with `self.ownerAdminBusy`, fetches `ClientUI` via `_p.Network:get('OwnerAdmin', 'getUI')` (fallback `PlayerGui:WaitForChild('OwnerAdminClient', 10)`), `require(module)(_p)`, calls `self:fastClose(false)`, and opens the UI restoring `WalkEnabled = true` on close if not in battle. |
| **`0674.luau`** `Menu_Options__ORIGINAL.WearableBag` (64L / 1,192B) | **`0637.luau`** `Plugins.Menu.Options.WearableBag` (64L / 1,192B) | **0L / 0B** | **Byte-for-byte identical.** Cloned automatically as a child of `Menu.Options` when taking the backup. |

---

## 2. `Workspace.AdminPanel` (17 Scripts: `0001.luau`–`0017.luau`)

### 2.1 Provenance & Architecture (`VERIFIED`)

Per `Workspace.READ ME VERY IMPORTANT  [DOCUMENTATION]` (`0018.luau:50-53`, dated `7/19/2020`, author `mrbobbilly`), `Workspace.AdminPanel` is a third-party German-authored Roblox Toolbox admin panel (evidenced by German identifiers `Vorlage`, `Ergebnis`, `Catagorie` in `0003.luau:9`, `0009.luau:4`, `0010.luau:18`) added to the leaked/open-sourced PBB place. Whether the root `Script` `Workspace.AdminPanel` has `Disabled = true` at runtime is `UNKNOWN` (non-script instance properties are not present in the `.luau` dump).

- **Root Server Script (`Workspace.AdminPanel`, `0001.luau`, 62L):**
  - Reads `script.Admins:GetChildren()` and inserts every child's `.Value` (expected `StringValue` usernames — exact values `UNKNOWN` from script dump alone) into global `_G.AdminList` (L5–13).
  - Sets globals `_G.KickPlayerTopic = "KickPlayer"` and `_G.ShutdownTopic = "Shutdown"` (L8–9).
  - Requires `script.AdminModule` (`0002.luau`) and `script.DatastoreModule` (`0003.luau`) (L15–16).
  - Creates 6 `RemoteEvent` instances at runtime inside `ReplicatedStorage` (L20–26).
  - Subscribes to `MessagingService` topics `"KickPlayer"` (L48–56, kicks matching player by username with `Data[3]` header + `Data[2]` reason) and `"Shutdown"` (L58–62, kicks every player in the server with `"Shutdown!\nReason: " .. Message.Data`).
  - On `Players.PlayerAdded` (L41–46):
    1. Calls `CreateGui(Player)` (L28–35): if `AdminModule.CheckAdmin(Player, _G.AdminList)` is true, clones `script.AdminPanel` (`ScreenGui`) into `Player.PlayerGui`.
    2. Calls `AdminModule.ServerbanPlayer(Player)` and `AdminModule.GamebanPlayer(Player)` (L43).
    3. **CRITICAL BUG (L44–45):** Connects `GetAsyncEvent.OnServerEvent` and `SetAsyncEvent.OnServerEvent` **inside** `PlayerAdded`!

- **`Workspace.AdminPanel.AdminModule` (`0002.luau`, 166L):**
  - Uses `DataStoreService:GetDataStore("BannedPlayers")` (key format: `tostring(UserId) .. "Banned"`, L8, L51, L108, L148) and an in-memory `ServerbannedPlayers` array (L2, L124).
  - Reads `script.Parent.Configuration.AdminsCanBanAdmins.Value` (`UNKNOWN` value in place tree, referenced at L5, L72, L96).
  - Exports 7 functions: `KickPlayer` (L17–42), `GamebanPlayer` (L44–66), `ServerbanPlayer` (L68–83), `CheckAdmin` (L85–92), `BanPlayer` (L94–128), `ShutdownEvent` (L130–142), `UnbanPlayer` (L144–163).

- **`Workspace.AdminPanel.DatastoreModule` (`0003.luau`, 70L):**
  - Arbitrary DataStore inspector & editor operating on **any** `DataStoreService:GetDataStore(Datastore)` and **any** `Key` (L11, L41).
  - `GetAsyncEvent(Player, DatasFrame, Key, Datastore)` (L7–36): checks `CheckAdmin`, reads `Datastore:GetAsync(Key)`, destroys child `Frame`s of client-passed `DatasFrame`, clones `DatasFrame.Parent.Vorlage` per key/value (or scalar) with an `IntValue` named `"Index"`, and mutates `DatasFrame.CanvasSize` server-side.
  - `SetAsyncEvent(Player, Dataframe, OldIndex, NewValue, Datastore, Key, CurrentEdit)` (L38–67): checks `CheckAdmin`, fetches existing value, attempts to branch on table vs scalar (broken at L47), updates `CurrentEdit.Text` server-side, and calls `Datastore:SetAsync(Key, ...)`.

### 2.2 Runtime RemoteEvents & GUI Screens (`VERIFIED`)

| Server Remote Created (`0001.luau:20-26`) | Server Handler | Client Script & Remote Name Fired | Client-Server Match? |
|---|---|---|---|
| `ReplicatedStorage.BanEvent` | `AdminModule.BanPlayer` (`0001.luau:37`) | `BanMenu.Ban.BanPlayer.FireEvent` (`0004.luau:11`) fires `ReplicatedStorage.BanPlayerEvent` | **NO — MISMATCH (errors on click)** |
| `ReplicatedStorage.UnbanEvent` | `AdminModule.UnbanPlayer` (`0001.luau:38`) | `UnbanMenu.Unban.Unban.LocalScript` (`0005.luau:7`) fires `ReplicatedStorage.UnBanPlayerEvent` | **NO — MISMATCH (errors on click)** |
| `ReplicatedStorage.KickEvent` | `AdminModule.KickPlayer` (`0001.luau:39`) | `KickMenu.Kick.KickPlayer.FireEvent` (`0007.luau:10`) fires `ReplicatedStorage.KickPlayerEvent` | **NO — MISMATCH (errors on click)** |
| `ReplicatedStorage.ShutdownEvent` | `AdminModule.ShutdownEvent` (`0001.luau:40`) | `ShutdownMenu.ShutdownServer.ShutdownServer.FireEvent` (`0008.luau:10`) fires `ReplicatedStorage.ShutdownEvent` | **YES** |
| `ReplicatedStorage.EditDatastoresEvents.GetAsyncEvent` | `DatastoreModule.GetAsyncEvent` (`0001.luau:44`) | `DatastoreMenu.Edit.EditDatastore.GetAsync` (`0014.luau:16`) fires `EditDatastoresEvents.GetAsyncEvent` | **YES (leaked N× per join)** |
| `ReplicatedStorage.EditDatastoresEvents.SetAsyncEvent` | `DatastoreModule.SetAsyncEvent` (`0001.luau:45`) | `DatastoreMenu.Change.ChangeDatastore.SetAsync` (`0011.luau:12`) & `DatastoreMenu.Trashcane` (`0015.luau:12`) fire `EditDatastoresEvents.SetAsyncEvent` | **YES (leaked N× per join)** |

**GUI Navigation & Helper LocalScripts (`VERIFIED`):**
- `BackButton` (`0006.luau`, 11L): hides any child `Frame` with a `BackButton` and restores `MainMenuFrame.Visible = true`.
- `OpenCategorie` (`0009.luau`, 13L): hides `MainMenuFrame` and shows `AdminPanel:FindFirstChild(OpenButton.Name)` for each `ImageLabel` category tile.
- `Switcher` (`0010.luau`, 24L): radio toggle (`"X"` vs `""`) writing `Switch.Ergebnis.Value` into `Switcher:FindFirstChildOfClass("ObjectValue").Value.Value` (controls `ServerbanValue` / `ServershutdownValue`).
- `DatastoreMenu.EditDatastore.BackToDatastoreInformation.BackScript` (`0012.luau`, 18L): toggles Datastore sub-frames and attempts `Button.Destroy()` (dot instead of colon — runtime error on L15).
- `DatastoreMenu.Adder` (`0013.luau`, 19L): binds `Datas.ChildAdded` so clicking a cloned `Vorlage` row opens `EditDatastore` and tracks it via an `ObjectValue` named `"CurrentEdit"`.
- `DatastoreMenu.Trashcane` (`0015.luau`, 15L): on clicking `Child.Delete`, sends `NewValue = "nil"` (literal string `"nil"`, not `nil`!) to `SetAsyncEvent`.
- `OpenAdminPanel.OpenAndCloseScript` (`0016.luau`, 33L): tweens `AdminPanel` in/out over `0.5s` and moves `AdminPanelGui.AdminPanelEffect` (likely a BlurEffect) into `Lighting` while open.
- `Disabler` (`0017.luau`, 11L): initializes UI visibility (`AdminPanel.Visible = false`, hides all child `Frame`s, sets `MainMenuFrame.Visible = true`).

### 2.3 Critical Security, Trust-Boundary & Defect Audit (`VERIFIED`)

1. **Server-Side Sender Permission Matrix (`VERIFIED`):**
   - **Every one of the 6 RemoteEvents DOES invoke `AdminModule.CheckAdmin(Player, _G.AdminList)` server-side** (`0002.luau:18, 95, 131, 145`; `0003.luau:8, 39`).
   - Unauthorized callers on `KickEvent` (`0002.luau:40`) and `ShutdownEvent` (`0002.luau:140`) are kicked with `"You don't have enough permissions to fire this remoteevent!"`. Unauthorized callers on `BanEvent`, `UnbanEvent`, `GetAsyncEvent`, and `SetAsyncEvent` are silently ignored (no kick, no logging).
2. **CRITICAL — Username-Based Auth + Replicated Admin List (`0001.luau:5-13`, `0002.luau:85-92`):**
   - `CheckAdmin` matches `Player.Name == Admin` (not `Player.UserId`). Changing a Roblox username breaks admin access; any account bearing a default/reclaimed username listed in `Workspace.AdminPanel.Admins` gains full DataStore R/W and global shutdown.
   - Because `AdminPanel` lives in `Workspace`, the `Admins` folder replicates to all clients, disclosing all admin usernames.
3. **CRITICAL — Arbitrary DataStore Editor + Guaranteed Table Corruption Bug (`0003.luau:38-67`):**
   - `DatastoreModule` has **zero allowlist** of DataStores or keys: any listed admin can read/overwrite `PlayerDataV1`, `PCData`, `Doc`, `Banned`, `EloRanks_*`, etc.
   - At `0003.luau:47`, `if type(Data) == table then` compares the string `"table"` against the Lua global `table` library (always `false`!). Consequently, **every `SetAsyncEvent` call falls into the `else` branch (L61–65) and overwrites the entire DataStore key with a single string `NewValue`**, permanently destroying structured table saves. Combined with `Trashcane` (`0015.luau:11`) sending `"nil"`, deleting an index overwrites the entire key with `"nil"`.
4. **HIGH — Server-Side `PlayerAdded` Connection Leak (`0001.luau:41-46`):**
   - `GetAsyncEvent.OnServerEvent` and `SetAsyncEvent.OnServerEvent` are connected on every player join and never disconnected. With $N$ cumulative joins in a server's lifetime, a single click executes `GetAsync`/`SetAsync` $N$ times simultaneously, exhausting DataStore quotas and multiplying UI clones.
5. **HIGH — Unvalidated Client `Instance` Passed to Server `:Destroy()` (`0003.luau:7-21`):**
   - `GetAsyncEvent` destroys every child `Frame` of the caller-supplied `DatasFrame` instance without verifying `DatasFrame:IsDescendantOf(Player.PlayerGui)`, and mutates `CurrentEdit.Text` on an unvalidated instance in `SetAsyncEvent` (`0003.luau:57, 62`).
6. **CRITICAL FUNCTIONAL DEFECTS (Ban/Kick Subsystem Non-Functional as Shipped):**
   - **Inverted join-ban gate (`0002.luau:44-66`):** `GamebanPlayer` wraps the `BannedPlayers` DataStore check in `if Adminmodule.CheckAdmin(Player, _G.AdminList) then`, so **banned non-admins are NEVER kicked on join** — only admins are checked!
   - **Broken `ServerbanPlayer` (`0001.luau:43`, `0002.luau:68-83`):** Called with 1 argument (`Player`) on join instead of `(Sender, Player)`, requires `Sender` to be admin, shadows `Player` in `for _, Player in pairs(ServerbannedPlayers)` (L78), compares `Player[1] == Player.Name` (always `false` on a table), and attempts `Player:Kick(...)` on a table.
   - **`BanPlayer` kicks the issuing admin (`0002.luau:118-120`):** `if PlayersService[PlayerName] then Adminmodule.KickPlayer(nil, Player.Name, Reason, true)` kicks `Player.Name` (the admin) instead of `PlayerName`, and throws a runtime error when `PlayerName` is offline (indexes `PlayersService[PlayerName]` instead of `:FindFirstChild`).
   - **Broken `AdminsCanBanAdmins` guard (`0002.luau:97`):** Passes string `PlayerName` to `CheckAdmin`, where `Player.Name` evaluates to `nil`, bypassing admin-vs-admin ban protection.
   - **Broken `UnbanPlayer` server-ban removal (`0002.luau:151-155`):** Compares table `ServerBannedPlayer == PlayerToUnban` string (always `false`), and logs `tostring(Player)` (the admin) on L158 instead of `PlayerToUnban`.
   - **Broken client remote names (`0004.luau:11`, `0005.luau:7`, `0007.luau:10`):** Client fires `BanPlayerEvent`, `UnBanPlayerEvent`, `KickPlayerEvent`, none of which exist (`BanEvent`, `UnbanEvent`, `KickEvent` were created instead).
   - **Unfiltered user text (`0001.luau:51-53, 60`, `0002.luau:134`):** Kick/ban/shutdown reasons are broadcast via `MessagingService` without `TextService` filtering.

---

## 3. `Workspace.HD Admin` (7 Scripts) + `HD Icon Remover`

### 3.1 Exact `Workspace.HD Admin.Settings` Configuration (`0021.luau`, 226L) (`VERIFIED`)

| Setting | Exact Configured Value | Lines | Security / Operational Notes |
|---|---|---:|---|
| **Rank 5 (`Owner`)** | Auto-assigned to place creator / group owner | L7, L23 | Automatically grants full HD Admin access to place owner (`Pengujian Beta` creator). |
| **Rank 4 (`HeadAdmin`)** | `{"FunTools", 0}` | L24 | **Legacy username `"FunTools"`** still has Rank 4 (global commands, rank/ban authority, ignores gear blacklist)! `0` is an inert placeholder. |
| **Rank 3 (`Admin`)** | `{"", 0}` | L25 | Empty placeholder. |
| **Rank 2 (`Mod`)** | `{"minecraf_d", 0}` | L26 | **Legacy username `"minecraf_d"`** still has Rank 2 (can run Rank 1–2 commands on any single player)! |
| **Rank 1 (`VIP`)** | `{"", 0}` (specific users) | L27 | Also granted via GamePass below. |
| **Rank 0 (`NonAdmin`)** | Default | L28 | Basic features only. |
| **Gamepasses** | `[11019625] = "VIP"` | L34–36 | **External/legacy GamePass ID `11019625`** grants Rank 1 (`VIP`) and `Cmdbar` access (`Cmdbar = 1`)! |
| **Assets** | `[0] = "VIP"` | L40–42 | Placeholder `0`. |
| **Groups** | `[0] = { [254] = "Admin"; [1] = "VIP"; }` | L46–51 | Placeholder group `0`. |
| **Friends / VipServerOwner / FreeAdmin** | All `"NonAdmin"` | L55–63 | No free/friend/VIP-server escalation. |
| **Banland (`Banned`)** | `{"powerstar10000", 0}` | L73 | Hardcoded legacy username ban (username-only, bypassable by rename). |
| **Command Syntax** | `Prefix = "!"`, `SplitKey = " "`, `BatchKey = ""`, `QualifierBatchKey = ","` | L83–86 | Uses `!` prefix (e.g., `!cmds`, `!fly`). |
| **Theme & ChatColors** | `Theme = "Blue"`, `ChatColors = { [5] = "Yellow" }` | L88, L131–133 | Owner chat is yellow; 9 `ThemeColors` (L106–116), 11 `Colors` (L118–130). |
| **Sounds & Radio** | `NoticeSoundId = 2865227271`, `ErrorSoundId = 2865228021`, `AlertSoundId = 3140355872`, `MusicList = {505757009}` | L89–97, L104 | Default HD Admin sounds + 1 radio audio ID (`505757009`). |
| **Misc Flags** | `WelcomeBadgeId = 0`, `CommandDebounce = true`, `SaveRank = true`, `LoopCommands = 3` | L99–103 | `SaveRank = true` persists in-server rank changes; `;permRank` persists to DataStore. |
| **UI Visibility** | `Cmdbar = 1`, `Cmdbar2 = 3`, `ViewBanland = 3`, `OnlyShowUsableCommands = false`, `RankRequiredToViewPage` all `0`, `RankRequiredToViewRank` all `0`, `RankRequiredToViewRankType.SpecificUsers = 5` (others `0`), `RankRequiredToViewIcon = 0` | L135–161 | `SpecificUsers` hidden from ranks `< 5`, but `RankRequiredToViewIcon = 0` would show icon to everyone unless suppressed by `HD Icon Remover`. |
| **Notices** | `WelcomeRankNotice = true`, `WelcomeDonorNotice = true`, `WarnIncorrectPrefix = true`, `DisableAllNotices = false` | L163–166 | Displays rank/donor banners on join. |
| **Numeric Limits** | `ScaleLimit = 4`, `IgnoreScaleLimit = 3`; `CommandLimits` (`fly`, `fly2`, `noclip`, `noclip2`, `speed`, `jumpPower`): `Limit = 10000`, `IgnoreLimit = 3` | L168–195 | High limit (`10000`) on movement commands for ranks `< 3`. |
| **Blacklists** | `VIPServerCommandBlacklist = {"permRank", "permBan", "globalAnnouncement"}`; `GearBlacklist = {67798397}`, `IgnoreGearBlacklist = 4` | L197–199 | Standard HD Admin defaults. |
| **DataStore Versions** | `PlayerDataStoreVersion = "V1.0"`, `SystemDataStoreVersion = "V1.0"` | L201–202 | Separate DataStore namespace managed by MainModule `3239236979`. |
| **Custom Rank Overrides** | `CoreNotices = {}`, `SetCommandRankByName = {}`, `SetCommandRankByTag = {}` | L204–217 | All empty (commented examples only). |

### 3.2 Loader & External Supply-Chain Dependency (`0022.luau`, 14L) (`VERIFIED`)

`Workspace.HD Admin.Settings.Loader` (`0022.luau:11-14`):
```lua
local loaderFolder = script.Parent.Parent
local mainModule = require(3239236979)
mainModule:Initialize(loaderFolder)
loaderFolder:Destroy()
```
- **Supply-Chain Risk:** Loads live remote Roblox asset **`3239236979`** (`HD Admin MainModule` by HD Admin / ForeverHD) at server startup and passes `Workspace["HD Admin"]` before destroying the loader folder. While `3239236979` is the official public HD Admin loader ID, remote numeric `require()` executes third-party code outside static audit visibility with full server privileges (DataStore access, player moderation, arbitrary command execution, and HD Admin's own Donor monetization prompts).
- **Note on `0018.luau:55-58`:** `mrbobbilly`'s README mentions an unidentified "fake admin gamepass pop up" virus in the place; static analysis of D6 scripts did **not** find any hidden `PromptGamePassPurchase` backdoor inside `Workspace.HD Admin` or `Workspace.AdminPanel` (`NOT FOUND` in D6 scripts — HD Admin's standard Donor/VIP prompts live inside external asset `3239236979`, and other partitions D1–D5 were not exhaustively audited for toolbox viruses).

### 3.3 Custom Features Boilerplate & Inert Scripts (`0020`, `0023`–`0026`) (`VERIFIED`)

- `Workspace.HD Admin.About` (`0020.luau`, 7L): Pure block comment referencing DevForum post `216819`.
- `Workspace.HD Admin.CustomFeatures.Server.Modules.Commands` (`0023.luau`, 72L): Two unmodified empty command template stubs (`Name = ""`, empty `Function`/`UnFunction`). Zero custom server commands.
- `Workspace.HD Admin.CustomFeatures.Client.Modules.ClientCommands` (`0024.luau`, 42L): Two unmodified empty stubs (`commandName1`, `commandName2`). Zero custom client commands.
- `Workspace.HD Admin.CustomFeatures.Client.SharedModules.Events` (`0025.luau`, 31L): Two unmodified duplicate empty stubs (`["EventName"]`). Zero custom events.
- `Workspace.HD Admin.ThumbnailCamera.LocalScript` (`0026.luau`, 12L): Entire body (L3–12) commented out (`--[[ ... --]]`) — inert model thumbnail camera script.

### 3.4 `HD Icon Remover` (`0714.luau`, 3L) (`VERIFIED`)

`StarterPlayer.StarterPlayerScripts.HD Icon Remover` (`0714.luau:1-3`):
```lua
local hdMain = require(game:GetService("ReplicatedStorage"):WaitForChild("HDAdminSetup")):GetMain()
local hd = hdMain:GetModule("API")
hd:SetTopbarEnabled(false)
```
- Hides the HD Admin topbar button for all clients via HD Admin's client API (`SetTopbarEnabled(false)`).
- **Security Note:** This is purely cosmetic. It does **not** disable HD Admin chat commands (`!cmds`, `!fly`, etc.), the `Cmdbar` (`F2`), or rank grants (`FunTools`, `minecraf_d`, GamePass `11019625`). Also, if `HD Admin` is ever removed/disabled, `WaitForChild("HDAdminSetup")` yields infinitely on every client (emitting Roblox's infinite yield warning).

---

## 4. Anti-Exploit, Telemetry & Server Utilities

### 4.1 `Snitchbot` (`ServerScriptService.ServerModules.Snitchbot`, `0057.luau`, 36L) (`VERIFIED` / `PARTIALLY VERIFIED`)

- **Registration:** Auto-installed by `SDriver` (`0085.luau:110-114`) as `_f.Snitchbot` (`VERIFIED`).
- **Hardcoded Discord Webhook (`0057.luau:2`):**
  - `local channelURL = 'https://discordapp.com/api/webhooks/746045672968552560/<REDACTED>'` (`VERIFIED`, token redacted).
- **Behavior (`0057.luau:6-34`):**
  - `bot:post(content)` (L15–26): Unprotected `HttpService:PostAsync(channelURL, JSONEncode({content = content, username = 'snitchbot', avatar_url = 'http://i.imgur.com/vI902Qp.jpg'}))`.
  - `bot:snitch(player, action)` (L29–34): Picks one of 6 meme templates (`genericMessages`, L6–13, e.g., `'ayy lmao, {p} {a}'`, `'I really need a taco...\noh, also, {p} {a}'`), substitutes `{p}` = `player.Name` and `{a}` = `action or 'did something'`, appends `'\n(UserId ' .. player.UserId .. ')'`, and calls `self:post(...)`.
- **Operational & Security Issues (`VERIFIED`):**
  1. **Exposed live/legacy webhook secret** hardcoded in script source.
  2. **Legacy blocked endpoint & missing `pcall`:** Uses `discordapp.com` (Discord blocks direct Roblox User-Agent requests with HTTP 403) and does **not** wrap `PostAsync` in `pcall`, so any caller not wrapping `snitch()` will throw an unhandled HTTP error.
  3. **Call-Site Audit (`PARTIALLY VERIFIED`):** Checked all core `ServerModules` (`SDriver`, `Network`, `Misc`, `DataPersistence`, `PlayerDataService`, `TradeManager`, `PCService`, `PlayerEvents`, `MiningService`, `ServerPokemon`, `Notification`, `Marketplace`, `Elo`, `Context`). **Zero active callers** were found in those modules; `MiningService` (`0058.luau:39-41`) contains only `-- todo: snitch` when exceeding `MAX_MINES_PER_SESSION = 17`. (Other partitions D2–D5 were not exhaustively grepped.)
  4. **Related Second Webhook (`VERIFIED`):** `ServerScriptService.ServerModules.Network` (`0052.luau:126-138`) defines `network:postToDiscord(username, message)` pointing to a **second** hardcoded legacy Discord webhook: `'https://discordapp.com/api/webhooks/253213381601918976/<REDACTED>'` (called from `PCService` `0055.luau:308` on PC close errors and `ServerPokemon` `0060.luau:1472` on `ot == 0` deserialization anomalies).

### 4.2 Badge Scripts (`0087.luau`, `0088.luau`) (`VERIFIED`)

1. **`ServerScriptService.JoinBadgeScript` (`0087.luau`, 7L):**
   - `badgeID = 2124451506` (L1).
   - Connects `game.Players.PlayerAdded` -> `wait(1)` -> `BadgeService:AwardBadge(player.userId, 2124451506)` (L3–7).
   - **Defects:** No `pcall` around `AwardBadge` (network/badge-ownership failure throws unhandled error), no `UserHasBadgeAsync` pre-check, uses deprecated `.userId` and `:connect`, and `badgeID = 2124451506` is a legacy external place's badge ID (Roblox only allows awarding badges belonging to the current Universe/Experience, so this will fail in `Pengujian Beta` unless migrated).

2. **`ServerScriptService.MetOwnerBadgeScript` (`0088.luau`, 13L):**
   - `badgeID = 2124452790` (L1).
   - `creatorUserId = 22875524` (L3) — **hardcoded legacy UserId** (`22875524`), which does **NOT** match `OwnerAdmin.Config`'s owner UserId (`542926867`)!
   - On `PlayerAdded(plr)` (L5–11): only if `plr.UserId == 22875524`, iterates `game.Players:GetPlayers()` and calls `BadgeService:AwardBadge(p.userId, 2124452790)` for everyone currently in the server.
   - **Defects:** (a) **One-way join bug:** if user `22875524` is already in the server and another player joins afterward, the newcomer does NOT receive the badge (only checks `plr.UserId == creatorUserId`, never checks if `creatorUserId` is already present); (b) stale `creatorUserId` (`22875524` vs `542926867`); (c) no `pcall`; (d) legacy place badge ID `2124452790`; (e) deprecated `.userId` / `:connect`.

### 4.3 `ShutdownWarning` (`0089.luau`, 42L) & Client Counterpart (`0693.luau`, 34L) (`VERIFIED`)

- **Server (`ServerScriptService.ShutdownWarning`, `0089.luau`, author comment `-- coolzak35 --`):**
  - **Asset-Name Polling Trick (L3–16):** Uses `modelid = 2882066126` (a Roblox catalog/model asset owned by the legacy dev). On startup, captures `modeloriginal = MarketplaceService:GetProductInfo(2882066126).Name` (L5). Then runs an infinite `while true do wait() ... end` loop (~30 Hz!) calling `MarketplaceService:GetProductInfo(2882066126).Name` on every frame (L9–11) with **no `pcall` and no sleep interval**!
  - Whenever the asset's Name on the Roblox website changes (`modeloriginal ~= newmodel`, checked redundantly twice at L12–13 without re-fetching, making the `else` branch at L35–38 dead code), it treats `newmodel` as the shutdown `reason`, fires `ReplicatedStorage.Remote:FindFirstChild("ShuttingDownEvent"):FireClient(v, reason)` to all players (L18–22), waits `timeleft = 200` seconds (L14, L24), kicks all players with `"Game is being updated..."` (L28–32), and destroys itself (L34).
  - **Runtime Status:** Prompt notes this script is disabled in Studio (`PARTIALLY VERIFIED` — `Disabled` property is not serialized in the `.luau` text dump, so its disabled state is inferred from prompt context / required for server survival, since enabling it would immediately exhaust Roblox's `MarketplaceService` HTTP rate limits via tight `wait()` polling and crash!).
  - **Honeypot Conflict (`VERIFIED`):** `ServerModules.Network` (`0052.luau:45-58`) hooks EVERY `RemoteEvent` in `ReplicatedStorage.Remote` except `GetWorldTime` and `Launch` to `generateReport(player, 'fired old event ...')`. If `ShuttingDownEvent` exists under `ReplicatedStorage.Remote`, any client firing it triggers an anti-exploit report in `DataStore('Doc')/'Reports'`.
- **Client (`StarterGui.ScreenGui.Frame.Work`, `0693.luau`, 34L, cross-referenced):**
  - Listens on `ReplicatedStorage.Remote:FindFirstChild("ShuttingDownEvent").OnClientEvent(reason)` (L1–3), creates a client-side `NumberValue` `ReplicatedStorage.TimeLeftForShut = 200` (L5–9), displays `script.Parent` (`Frame`), sets `Reason.Text = reason` (L17), and counts down `t3.Text` from `200` to `0` at 1-second intervals (L21–33).

---

## 5. Security & Trust Boundary Synthesis

### 5.1 Unified Comparison of All Privileged / Admin Surfaces (`VERIFIED`)

This place has **nine distinct privileged/moderation identity checks** spread across incompatible systems, with **no unified source of truth**:

| # | System / Function | Location | Identity / Auth Mechanism | Hardcoded Principals | Scope of Power | Server-Side Enforced? |
|---|---|---|---|---|---|---|
| 1 | **`OwnerAdmin`** | `ServerModules.OwnerAdmin.*` (`0066`–`0082`) | `Player.UserId` allowlist (`id >= 1`) over `_f.Network` session key | `542926867` (`Owner`) | Full Pokémon/Move/Item/Economy/Quest/Badge/Dex/Hoverboard/RoPower/Time/Kick/Save/Teleport control | **YES (strict)** |
| 2 | **`Workspace.AdminPanel`** | `Workspace.AdminPanel` (`0001`–`0017`) | `Player.Name` match against `_G.AdminList` (replicated `Workspace` folder) | `UNKNOWN` (in `script.Admins` children) | Arbitrary DataStore R/W (`GetAsync`/`SetAsync`), cross-server Shutdown/Kick/Ban (`MessagingService` + `BannedPlayers` DS) | **YES on remotes, but fatally flawed** (username auth, bugs) |
| 3 | **`Workspace.HD Admin`** | `Workspace.HD Admin.*` (`0020`–`0026`) | External `require(3239236979)` + `Settings` ranks & GamePass | Place Owner (5), `"FunTools"` (4), `"minecraf_d"` (2), GamePass `11019625` (1), Banned `"powerstar10000"` | Full HD Admin command suite (server/char manipulation, permBan/permRank, movement/scale/gear) | **External module (`3239236979`)** |
| 4 | **`SDriver` `/skip` chat cmd** | `ServerScriptService.SDriver` (`0085.luau:154-192`) | `player.UserId == game.CreatorId or RunService:IsStudio()` | Place Creator (or anyone in Studio) | Completes 4 intro events, overwrites party slot 1 w/ Mudkip Lv.6, grants 10 Master Balls + Bronze Brick + 5 Poké Balls, sets `trainerName = 'AurS'` | **YES** |
| 5 | **`Notification` Global Ban/Shutdown** | `ServerModules.Notification` (`0037.luau:17-85, 150-161`) | DataStore `Banned`/`List` + `DataShard('Notification')`/`Inbox` (`OnUpdate`) | External DataStore writers | Global Ban/Unban kick loop + scheduled server Shutdown across contexts/versions | **Server-side DS polling** |
| 6 | **`PlayerEvents.GiveAurSArceus`** | `ServerModules.PlayerEvents` (`0056.luau:261-274`) via `PDS.completeEvent` (`0061.luau:28, 637-657`) | **NONE!!** Directly callable by ANY client via `PDS.completeEvent('GiveAurSArceus')` | **EVERY PLAYER** | Grants Lv.100 6x31 IV Arceus with **`cheatSpeed = 999`** (explicitly bypasses `ServerPokemon:isIllegal()` at `0060.luau:122`!) | **NO AUTH CHECK (CRITICAL!)** |
| 7 | **`PlayerData:pdc`** | `ServerModules.PlayerDataService` (`0061.luau:114, 2334-2338`) | Hardcoded legacy PBB UserIds (`1084073`, `1123551`) | `1084073` (tbradm), `1123551` (lando64000) | Debug print of daycare slots to server output | **YES** |
| 8 | **`ServerPokemon` Illegal Whitelist** | `ServerModules.ServerPokemon` (`0060.luau:22-48, 385-388`) | Hardcoded 23 legacy UserIds (`547358241` coolzak35, `1084073` tbradm, etc.) | 23 legacy PBB/reupload staff (**excludes** current owner `542926867`) | Exempts accounts from `hasIllegalPokemon` flag & `_f.DocIllegal` logging | **YES** |
| 9 | **`MetOwnerBadgeScript` & Staff Icons** | `MetOwnerBadgeScript` (`0088.luau:3`); `PlayerData:getPlayerListInfo` (`0061.luau:1596-1633`) | Hardcoded UserId `22875524` (badge); 29 hardcoded UserIds (playerlist icons) | `22875524` + 29 legacy staff/YouTubers | Awards badge `2124452790`; assigns special playerlist badge decals | **YES** |

### 5.2 Prioritized Critical Security Findings & Defensive Remediations (`VERIFIED`)

| Severity | Finding | Evidence | Defensive Remediation |
|---|---|---|---|
| **CRITICAL** | **Unauthenticated Cheat-Pokémon Event (`GiveAurSArceus`)** — Any connected player can invoke `PDS.completeEvent('GiveAurSArceus')` to receive a Lv.100 6×31 IV Arceus with `cheatSpeed = 999` (bypasses `isIllegal()` check). (Also note `GiveAurSArceus` is not in `indexToEvent`, so it doesn't even persist a completed bit across rejoins, allowing repeatable invocation per session!) | `0056.luau:261-274`, `0061.luau:28, 637-657`, `0060.luau:122` | Remove `GiveAurSArceus` from `PlayerEvents`, or mark it `manual = true` / gate strictly on `OwnerAdmin.Permissions:isOwner(PlayerData.player)`. |
| **CRITICAL** | **Legacy `Workspace.AdminPanel` Arbitrary DataStore Corruption, Username Auth, Replicated Admin List, & `PlayerAdded` Leak** — Username-based auth exposed in `Workspace`; `type(Data) == table` bug destroys any DataStore table edited through it; `GetAsyncEvent`/`SetAsyncEvent` re-bind on every player join; unvalidated `DatasFrame` server-side `Destroy()`. | `0001.luau:5-13, 41-46`, `0002.luau:44-128`, `0003.luau:7-67` | **Delete `Workspace.AdminPanel` completely.** `OwnerAdmin` supersedes it safely; if ban/shutdown commands are needed, add them as validated `OwnerAdmin` commands using `UserId` keys and `TextService` filtering. |
| **HIGH** | **Unpruned `Workspace.HD Admin` Legacy Staff, VIP Pass & External `require(3239236979)`** — Hardcoded external usernames `"FunTools"` (HeadAdmin Rank 4) and `"minecraf_d"` (Mod Rank 2), GamePass `11019625` granting VIP + `Cmdbar`, and live-updating external `require(3239236979)` running with full server privileges. | `0021.luau:24, 26, 35, 73, 135`, `0022.luau:12-13`, `0714.luau:1-3` | **Remove `Workspace.HD Admin` and `HD Icon Remover`** (since `OwnerAdmin` is the intended owner suite), OR at minimum clear `Ranks`/`Banned`/`Gamepasses`, vendor & pin the module locally instead of numeric `require()`, and raise `Cmdbar` rank. |
| **HIGH** | **Hardcoded Discord Webhook Credentials (2 Endpoints)** — Two legacy Discord webhook URLs with tokens are committed in plaintext in `Snitchbot` (`746045672968552560/<REDACTED>`) and `Network:postToDiscord` (`253213381601918976/<REDACTED>`). | `0057.luau:2`, `0052.luau:130` | Rotate/revoke both Discord webhooks immediately, remove hardcoded URLs from Luau source, and disable or proxy telemetry behind authenticated server-side secrets (e.g., Roblox `HttpService:GetSecret` / Open Cloud) with `pcall` guards. |
| **HIGH** | **Unthrottled Client-Callable `Network` `Report` & `Doc` DataStore Writes** — `network:bindEvent('Report', ...)` (`0052.luau:122-124`) and `network:bindEvent('Doc', ...)` (`0054.luau:389-405`) allow any authenticated client to trigger `DataStore('Doc'):UpdateAsync(...)` with no rate limiting or payload size cap, enabling DataStore budget exhaustion / report-log flooding. | `0052.luau:24-43, 122-124`, `0054.luau:389-405` | Rate-limit client-triggered `Report`/`Doc` events per player and bound payload length; remove obsolete `'wish'`/`4` handlers if unused. |
| **MEDIUM** | **Conflicting Ban & Shutdown Implementations** — Three separate ban stores (`BannedPlayers` DS in `AdminPanel`, `Banned`/`List` DS in `Notification`, HD Admin `Banland` DS) and four shutdown mechanisms (`AdminPanel` `MessagingService`, `Notification` `DataShard`, `ShutdownWarning` `GetProductInfo` polling, HD Admin) do not synchronize with one another. | `0001.luau:48-62`, `0002.luau:8`, `0021.luau:73, 202`, `0037.luau:34-85`, `0089.luau:3-34` | Consolidate bans onto Roblox's native `Players:BanAsync` / `UnbanAsync` API and remove `ShutdownWarning` (plus its client `0693.luau`) and `AdminPanel`. |
| **MEDIUM** | **Authorization Drift Across Owner Systems** — `OwnerAdmin` authorizes `542926867` (no `CreatorId` fallback), `SDriver /skip` authorizes `game.CreatorId` or `IsStudio()`, `MetOwnerBadgeScript` checks `22875524`, `PlayerData:pdc` checks `1084073`/`1123551`, and `ServerPokemon` illegal-mon `whitelist` omits `542926867`. | `0075.luau:14-16`, `0076.luau:12-18`, `0085.luau:157`, `0088.luau:3`, `0060.luau:22-48`, `0061.luau:2335` | Centralize owner/admin checks in `OwnerAdmin.Permissions`, add `542926867` to `ServerPokemon`'s whitelist (or remove legacy IDs), update `MetOwnerBadgeScript` to check `OwnerAdmin.Config.OWNER_USER_IDS` on both owner join and newcomer join, and replace legacy badge IDs `2124451506`/`2124452790`. |
| **LOW** | **Minor `OwnerAdmin` Polish Issues** — (1) `pokemon.give` calls `pd:newPokemon(data)` before validating `api.setAbilitySlot(p, a.ability)` (`0067.luau:105-107`), potentially triggering `hasIllegalPokemon`/`DocIllegal` before rejecting invalid ability slots; (2) `extras.roPower` calls `ROPowers_save()` despite `persistence='temporary'` and omits `'rpActivate'` client HUD notification (`0074.luau:23, 31-32`); (3) `economy.setStampSpins` omits `'uPBSpins'` client sync (`0070.luau:81`). | `0067.luau:105-107`, `0074.luau:23, 31-32`, `0070.luau:81` | Validate ability slot against `species` data before `pd:newPokemon` (or destroy/defer illegal check); post `'rpActivate'` in `extras.roPower` and `'uPBSpins'` in `economy.setStampSpins`. |

---

## 6. Per-Script Summary Table (All 50 Assigned D6 Scripts + Cross-Reference `0714`) (`VERIFIED`)

| # | File | Full Path | Lines | Subsystem | Role / Summary & Key Findings |
|---:|---|---|---:|---|---|
| 1 | `0001.luau` | `Workspace.AdminPanel` | 62 | AdminPanel | Root server script; reads `script.Admins` into `_G.AdminList`, creates 6 RemoteEvents (`BanEvent`, `UnbanEvent`, `KickEvent`, `ShutdownEvent`, `EditDatastoresEvents.{Get,Set}AsyncEvent`), subscribes to `MessagingService` topics `KickPlayer`/`Shutdown`, clones GUI to admins. **Critical leak:** binds `GetAsyncEvent`/`SetAsyncEvent` inside `PlayerAdded` (L44–45). |
| 2 | `0002.luau` | `Workspace.AdminPanel.AdminModule` | 166 | AdminPanel | Server ban/kick/shutdown module using `BannedPlayers` DataStore & `ServerbannedPlayers` array. Checks `CheckAdmin` (username match) on all remotes, but has inverted `GamebanPlayer` check (only checks admins!), kicks issuing admin in `BanPlayer` (L119), broken `ServerbanPlayer` variable shadowing (L78–80), broken `AdminsCanBanAdmins` check (L97), broken server-unban comparison (L152). |
| 3 | `0003.luau` | `Workspace.AdminPanel.DatastoreModule` | 70 | AdminPanel | Server arbitrary DataStore R/W editor (`GetAsyncEvent`, `SetAsyncEvent`). Checks `CheckAdmin`, but allows editing ANY DataStore/key, destroys `Frame` children of unvalidated client `DatasFrame` (L17–21), and has `type(Data) == table` bug (L47) that overwrites entire table keys with strings. |
| 4 | `0004.luau` | `Workspace.AdminPanel...BanMenu.Ban.BanPlayer.FireEvent` | 12 | AdminPanel | Client button script firing `ReplicatedStorage.BanPlayerEvent` (L11) — **mismatched** with server's `BanEvent` (errors on click). |
| 5 | `0005.luau` | `Workspace.AdminPanel...UnbanMenu.Unban.Unban.LocalScript` | 8 | AdminPanel | Client button script firing `ReplicatedStorage.UnBanPlayerEvent` (L7) — **mismatched** with server's `UnbanEvent` (errors on click). |
| 6 | `0006.luau` | `Workspace.AdminPanel...AdminPanel.BackButton` | 11 | AdminPanel | Client nav script wiring every sub-frame's `BackButton` to return to `MainMenuFrame`. |
| 7 | `0007.luau` | `Workspace.AdminPanel...KickMenu.Kick.KickPlayer.FireEvent` | 11 | AdminPanel | Client button script firing `ReplicatedStorage.KickPlayerEvent` (L10) — **mismatched** with server's `KickEvent` (errors on click). |
| 8 | `0008.luau` | `Workspace.AdminPanel...ShutdownMenu.ShutdownServer.ShutdownServer.FireEvent` | 11 | AdminPanel | Client button script firing `ReplicatedStorage.ShutdownEvent(Reason.Text, ServershutdownValue.Value)` (L10) — matches server remote name. |
| 9 | `0009.luau` | `Workspace.AdminPanel...AdminPanel.OpenCategorie` | 13 | AdminPanel | Client menu router opening the frame named after each `MainMenuFrame` category button. |
| 10 | `0010.luau` | `Workspace.AdminPanel...AdminPanel.Switcher` | 24 | AdminPanel | Client radio toggle (`"X"`/`""`) copying `Switch.Ergebnis.Value` into `Switcher`'s `ObjectValue.Value.Value`. |
| 11 | `0011.luau` | `Workspace.AdminPanel...DatastoreMenu.Change.ChangeDatastore.SetAsync` | 17 | AdminPanel | Client button firing `EditDatastoresEvents.SetAsyncEvent` with `DatasFrame`, `Index`, `NewValue.Text`, `Datastore.Text`, `Key.Text`, `CurrentEdit`. |
| 12 | `0012.luau` | `Workspace.AdminPanel...DatastoreMenu.EditDatastore.BackToDatastoreInformation.BackScript` | 18 | AdminPanel | Client nav reset for `DatastoreMenu`; **bug at L15:** `Button.Destroy()` (missing colon syntax -> runtime error). |
| 13 | `0013.luau` | `Workspace.AdminPanel...DatastoreMenu.Adder` | 19 | AdminPanel | Client `Datas.ChildAdded` listener creating `CurrentEdit` `ObjectValue` when clicking a DataStore entry row. |
| 14 | `0014.luau` | `Workspace.AdminPanel...DatastoreMenu.Edit.EditDatastore.GetAsync` | 17 | AdminPanel | Client button switching `DatastoreMenu` to edit view and firing `EditDatastoresEvents.GetAsyncEvent(DatasFrame, Key.Text, Datastore.Text)`. |
| 15 | `0015.luau` | `Workspace.AdminPanel...DatastoreMenu.Trashcane` | 15 | AdminPanel | Client delete handler on `Datas.ChildAdded`; **bug at L11:** sets `NewValue = "nil"` (string) instead of `nil` and fires `SetAsyncEvent`. |
| 16 | `0016.luau` | `Workspace.AdminPanel.AdminPanel.OpenAdminPanel.OpenAndCloseScript` | 33 | AdminPanel | Client Open/Close toggle button tweening `AdminPanel` over `0.5s` and toggling `AdminPanelEffect` in `Lighting`. |
| 17 | `0017.luau` | `Workspace.AdminPanel.AdminPanel.Disabler` | 11 | AdminPanel | Client init script hiding `AdminPanel` and sub-frames while leaving `MainMenuFrame.Visible = true`. |
| 18 | `0020.luau` | `Workspace.HD Admin.About` | 7 | HD Admin | Comment-only readme pointing to DevForum topic `216819`. |
| 19 | `0021.luau` | `Workspace.HD Admin.Settings` | 226 | HD Admin | HD Admin config table: Owner (auto), HeadAdmin `"FunTools"`, Mod `"minecraf_d"`, VIP GamePass `11019625`, Banned `"powerstar10000"`, prefix `"!"`, theme `"Blue"`, `Cmdbar = 1`, `MusicList = {505757009}`, DataStore `V1.0`. |
| 20 | `0022.luau` | `Workspace.HD Admin.Settings.Loader` | 14 | HD Admin | Executes external `require(3239236979):Initialize(loaderFolder)` and destroys `Workspace["HD Admin"]`. Supply-chain risk. |
| 21 | `0023.luau` | `Workspace.HD Admin.CustomFeatures.Server.Modules.Commands` | 72 | HD Admin | Unmodified default boilerplate template (2 empty command stubs, 0 custom commands). |
| 22 | `0024.luau` | `Workspace.HD Admin.CustomFeatures.Client.Modules.ClientCommands` | 42 | HD Admin | Unmodified default boilerplate template (`commandName1`/`commandName2`, 0 custom client commands). |
| 23 | `0025.luau` | `Workspace.HD Admin.CustomFeatures.Client.SharedModules.Events` | 31 | HD Admin | Unmodified default boilerplate template (2 empty `EventName` stubs, 0 custom events). |
| 24 | `0026.luau` | `Workspace.HD Admin.ThumbnailCamera.LocalScript` | 12 | HD Admin | Completely commented-out (`--[[ ... --]]`) inert model thumbnail camera script. |
| 25 | `0057.luau` | `ServerScriptService.ServerModules.Snitchbot` | 36 | Telemetry | Discord webhook poster (`.../746045672968552560/<REDACTED>`) with 6 meme templates (`bot:snitch`, `bot:post`). Legacy `discordapp.com` domain, no `pcall`, no active callers found in core `ServerModules` (`MiningService` L41 has `-- todo: snitch`). |
| 26 | `0066.luau` | `ServerScriptService.ServerModules.OwnerAdmin` | 148 | OwnerAdmin | Server entry point auto-loaded by `SDriver`. Binds `_f.Network:bindFunction('OwnerAdmin', ...)`, enforces `Permissions:isOwner` + `40/10s` rate limit, serves 8 actions (`hello`, `getUI`, `bootstrap`, `players`, `catalog`, `inspect`, `run`, `history`), creates Studio-only `ServerStorage.OwnerAdminStudioTest` hook. |
| 27 | `0067.luau` | `ServerScriptService.ServerModules.OwnerAdmin.Commands.Pokemon` | 262 | OwnerAdmin | 6 commands: `pokemon.give`, `pokemon.edit`, `pokemon.remove`, `pokemon.heal`, `pokemon.maxParty`, `pokemon.hatchEggs`. |
| 28 | `0068.luau` | `ServerScriptService.ServerModules.OwnerAdmin.Commands.Moves` | 147 | OwnerAdmin | 5 commands: `moves.setMoveset`, `moves.teach`, `moves.forget`, `moves.giveTM`, `moves.giveAllTMs`. |
| 29 | `0069.luau` | `ServerScriptService.ServerModules.OwnerAdmin.Commands.Items` | 126 | OwnerAdmin | 5 commands: `items.give`, `items.remove`, `items.setQuantity`, `items.givePack`, `items.clearPouch`. |
| 30 | `0070.luau` | `ServerScriptService.ServerModules.OwnerAdmin.Commands.Economy` | 122 | OwnerAdmin | 6 commands: `economy.setMoney`, `economy.addMoney`, `economy.setBP`, `economy.awardBP`, `economy.setStampSpins`, `economy.rewardAll`. |
| 31 | `0071.luau` | `ServerScriptService.ServerModules.OwnerAdmin.Commands.Quests` | 182 | OwnerAdmin | 7 commands: `quests.complete`, `quests.reset`, `quests.badge`, `quests.allBadges`, `quests.dexEntry`, `quests.completeDex`, `quests.hoverboard`. |
| 32 | `0072.luau` | `ServerScriptService.ServerModules.OwnerAdmin.Commands.Player` | 139 | OwnerAdmin | 7 commands: `player.inspect`, `player.save`, `player.teleportArea`, `player.goTo`, `player.bring`, `player.walkSpeed`, `player.kick`. |
| 33 | `0073.luau` | `ServerScriptService.ServerModules.OwnerAdmin.Commands.World` | 101 | OwnerAdmin | 5 commands: `world.setTime`, `world.resumeTime`, `world.announce`, `world.healAll`, `world.serverInfo`. |
| 34 | `0074.luau` | `ServerScriptService.ServerModules.OwnerAdmin.Commands.Extras` | 64 | OwnerAdmin | 2 commands: `extras.roPower`, `extras.unlockFeatures`. |
| 35 | `0075.luau` | `ServerScriptService.ServerModules.OwnerAdmin.Config` | 68 | OwnerAdmin | Central settings: `VERSION='1.0.0'`, `OWNER_USER_IDS={[542926867]='Owner'}`, `RATE_LIMIT={40,10}`, `REPORT_COOLDOWN=60`, `AUDIT_LOG_SIZE=300`, `MAX_SEARCH_RESULTS=80`, `LIMITS`, `CATEGORIES`, `POUCHES`, `TYPES`, `RO_POWERS`. |
| 36 | `0076.luau` | `ServerScriptService.ServerModules.OwnerAdmin.Permissions` | 35 | OwnerAdmin | Server-side `isOwner(player)` (`UserId >= 1` in `OWNER_USER_IDS`, no `CreatorId`/Studio bypass) and 60s-throttled `reportUnauthorized` -> `_f.Network.GenerateReport`. |
| 37 | `0077.luau` | `ServerScriptService.ServerModules.OwnerAdmin.AuditLog` | 64 | OwnerAdmin | In-memory 300-entry ring buffer (`add`, `list`, `summarize`) logging every OwnerAdmin command to RAM + Output. |
| 38 | `0078.luau` | `ServerScriptService.ServerModules.OwnerAdmin.Validator` | 309 | OwnerAdmin | Strict 13-type argument validator (`number`, `string`, `boolean`, `choice`, `player`, `pokemon`, `move`, `item`, `event`, `chunk`, `stats`, `moves`, `partySlot`) + 7 cached dynamic choice lists. |
| 39 | `0079.luau` | `ServerScriptService.ServerModules.OwnerAdmin.Helpers` | 162 | OwnerAdmin | Shared `api` wrappers (`filterBroadcast`, `pdChanged`, `syncLead`, `systemChat`, `applyNickname`, `setAbilitySlot`, `setLevel`, `saveTarget`, `getAllLoadedTargets`, etc.). |
| 40 | `0080.luau` | `ServerScriptService.ServerModules.OwnerAdmin.Registry` | 202 | OwnerAdmin | Command registration (`loadFolder`, `register`, `describe`) and execution pipeline (`run`: context check -> validation -> battle/trade lock -> `pcall` -> optional `saveNow` -> `AuditLog`). |
| 41 | `0081.luau` | `ServerScriptService.ServerModules.OwnerAdmin.Catalog` | 269 | OwnerAdmin | Read-only cached search (`pokemon`, `move`, `item`, `event`, `chunk`), `learnsetFor`, `listPlayers`, and full `inspect(targetUserId)` snapshot. |
| 42 | `0082.luau` | `ServerScriptService.ServerModules.OwnerAdmin.ClientUI` | 1,021 | OwnerAdmin | Owner-only schema-driven `ScreenGui` (`OwnerAdminGui`), dynamic 13-type form widgets, filter-chip picker modals, inspector/history views, confirmation dialogs, `applySync`, and 5 `clientActions` (`save`, `walkSpeed`, `teleportCFrame`, `teleportChunk`, `enableFeatures`). |
| 43 | `0087.luau` | `ServerScriptService.JoinBadgeScript` | 7 | Badges | Awards legacy badge `2124451506` 1s after `PlayerAdded`; no `pcall`, deprecated `userId`/`:connect`. |
| 44 | `0088.luau` | `ServerScriptService.MetOwnerBadgeScript` | 13 | Badges | Awards legacy badge `2124452790` to current server when legacy UserId `22875524` joins; fails to award players who join after the owner, stale UserId, no `pcall`. |
| 45 | `0089.luau` | `ServerScriptService.ShutdownWarning` | 42 | Server Utility | Polls `MarketplaceService:GetProductInfo(2882066126).Name` in a tight `wait()` loop; on name change fires `ReplicatedStorage.Remote.ShuttingDownEvent` (conflicts with `Network` honeypot), waits 200s, kicks all players, destroys self. (Reportedly disabled.) |
| 46 | `0670.luau` | `ServerStorage.OwnerAdmin_Backups.PlayerDataService__ORIGINAL` | 4,277 | Backups | Pre-OwnerAdmin backup of `PlayerDataService`. Diff vs `0061.luau`: +4L/+230B (`+3L` `UserOwnsGamePassAsync` modernization at L1550–1553; `+1L` `_f.PlayerEventIndex = indexToEvent` OwnerAdmin hook at L3721). |
| 47 | `0671.luau` | `ServerStorage.OwnerAdmin_Backups.PlayerDataService__ORIGINAL.GetShop` | 260 | Backups | Byte-for-byte identical (0L/0B diff) to live `0062.luau` (`PlayerDataService.GetShop`). |
| 48 | `0672.luau` | `ServerStorage.OwnerAdmin_Backups.Misc__ORIGINAL` | 446 | Backups | Pre-OwnerAdmin backup of `Misc`. Diff vs `0054.luau`: +5L/+194B (`_f.OwnerAdminTimeOverride` branch in adventure Day/Night loop at L437–445). |
| 49 | `0673.luau` | `ServerStorage.OwnerAdmin_Backups.Menu_Options__ORIGINAL` | 442 | Backups | Pre-OwnerAdmin backup of `Plugins.Menu.Options`. Diff vs `0636.luau`: +52L/+1,922B (`64px` topbar inset fix L204–205; `hello`-gated `'Owner Admin'` button L337–361; `options:openOwnerAdmin()` loader L466–491). |
| 50 | `0674.luau` | `ServerStorage.OwnerAdmin_Backups.Menu_Options__ORIGINAL.WearableBag` | 64 | Backups | Byte-for-byte identical (0L/0B diff) to live `0637.luau` (`Plugins.Menu.Options.WearableBag`). |
| *xref* | `0714.luau` | `StarterPlayer.StarterPlayerScripts.HD Icon Remover` | 3 | HD Admin (D3) | Cross-referenced per brief: calls `HDAdminSetup:GetMain():GetModule("API"):SetTopbarEnabled(false)` to hide HD Admin's topbar icon (cosmetic only; does not disable commands/Cmdbar). |
