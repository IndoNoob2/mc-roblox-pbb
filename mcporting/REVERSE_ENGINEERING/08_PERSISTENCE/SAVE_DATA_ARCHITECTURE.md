# SAVE DATA ARCHITECTURE (PHASE 7)

> **Verification Status:** `VERIFIED` — Reconstructed directly from `ServerModules.DataPersistence` (`SCR_0039`), `PlayerDataService` (`SCR_0061`), `ServerPokemon` (`SCR_0060`), `PCService` (`SCR_0055`), `Plugins.PlayerData` (`SCR_0612`), `Plugins.BitBuffer` (`SCR_0614`), `Plugins.Autosave` (`SCR_0653`), `TradeManager` (`SCR_0049`), `Elo` (`SCR_0053`), `Notification` (`SCR_0037`/`0038`), `Misc` (`SCR_0054`), `Network` (`SCR_0052`), and `Workspace.AdminPanel` (`SCR_0001`–`0003`).

---

## 1. Complete DataStore Topology (All 15 Referenced DataStores)

| # | DataStore Name | Type / Scope | Key Pattern | Read/Write Ops | Owner Script | Status |
|---:|---|---|---|---|---|---|
| 1 | `PlayerDataV1` | Standard / default | `tostring(userId)` | `GetAsync`, `SetAsync` | `DataPersistence` (`0039:L97`) | **ACTIVE** (Main save + PC shard header) |
| 2 | `PCData` | Standard / default | `userId..'_'..(i+offset)` | `GetAsync`, `SetAsync` | `DataPersistence` (`0039:L98`) | **ACTIVE** (CoW sharded at 259,900 chars/key) |
| 3 | `ROPowerBackups` | Standard / default | `tostring(userId)` | `GetAsync`, `SetAsync` | `DataPersistence` (`0039:L196`) | **ACTIVE** (97-bit Base64 timers) |
| 4 | `PVPHourBattleHistoryV3` | Standard / default | `versusId` (sorted pair) | `GetAsync`, `SetAsync` | `DataPersistence` (`0039:L213`) | **ACTIVE** (3600s pairwise BP/ELO cooldown) |
| 5 | `PVPWinStreak` | Standard / default | `tostring(userId)` | `GetAsync`, `SetAsync`, `IncrementAsync` | `DataPersistence` (`0039:L214`) | **ACTIVE** (1–5 BP streak bonus) |
| 6 | `EloRanks_StandardPVPd` | **OrderedDataStore** | `tostring(userId)` | `GetSortedAsync`, `SetAsync` | `Elo` (`0053:L48`) | **ACTIVE** (Ranked leaderboard) |
| 7 | `EloMeta_StandardPVPd` | Standard / default | `tostring(userId)` | `GetAsync`, `UpdateAsync` | `Elo` (`0053:L47`) | **ACTIVE** (Exact float ELO & match history) |
| 8 | `TradeHistory` | Standard / default | `tostring(userId)` | `UpdateAsync` | `TradeManager` (`0049:L5,35`) | **ACTIVE** (Audit trail of completed trades) |
| 9 | `Doc` | Standard / default | `'Reports'`, `'4'`, `'wish3'`, `'1113941'` | `UpdateAsync` | `Network` (`0052:L5`), `Misc` (`0054:L391,398,418`) | **ACTIVE** (Anti-exploit reports, illegal mon logs, misc client logs) |
| 10 | `Banned` | Standard / default | `'List'` | `GetAsync` | `Notification` (`0037:L38`) | **ACTIVE** (Non-Studio server ban dictionary) |
| 11 | `Notification_shard1..14` | Standard / default | `'Inbox'` | `OnUpdate`, `UpdateAsync` | `Notification.DataShard` (`0038:L17`) | **ACTIVE (listener only)** — deprecated `OnUpdate` |
| 12 | `BannedPlayers` | Standard / default | `userId.."Banned"` | `GetAsync`, `SetAsync`, `RemoveAsync` | `Workspace.AdminPanel.AdminModule` (`0002:L8`) | **ACTIVE (BROKEN)** — AdminPanel ban store |
| 13 | *(Dynamic arbitrary)* | Standard / default | Arbitrary client string | `GetAsync`, `SetAsync` | `Workspace.AdminPanel.DatastoreModule` (`0003:L11,41`) | **ACTIVE (DANGEROUS/BROKEN)** — arbitrary DS editor |
| 14 | `Notification` | Per-player `tostring(userId)` | `'Inbox'` | `OnUpdate`, `UpdateAsync` | `Notification` (`0037:L121`) | **DISABLED** (`subscribePlayerNotifications = false`) |
| 15 | `PermanentPlayerData` & `StarterStats` | Standard / default | `tostring(userId)` / `'Original'`, `'Additional'` | `GetAsync`, `UpdateAsync` | `DataPersistence` (`0039:L99,261`) | **DEPRECATED / COMMENTED OUT** |

---

## 2. Binary & String Save Wire Formats (`VERIFIED`)

### 2.1 `PlayerDataV1` Envelope + `mainData` (Version `14`)
```text
<pcOffset>[<nPCKeys>]<SEC1_BASIC>-<SEC1_POKEDEX>-<SEC1_TRAINERS>-<SEC1_TMS>-<SEC1_HMS>;<SEC2_PARTY>;<SEC3_OBTAINED>-<SEC3_BAG>;<SEC4_LOCATION>
```
- **BitBuffer Codec (`Plugins.BitBuffer`, `SCR_0614`):** LSB-first bitstream encoded as custom 6-bit Base64 (`A-Za-z0-9+/`); signed ints use **sign-magnitude** (not two's complement); strings use 1-bit 7b/8b mode with `0x10` escape/terminator; CFrames use `3×Float32` + 64-bit `(22s azimuth, 21s roll, 21s elevation) = 160 bits`.
- **Section 1 (`basic` BitBuffer v14):** `u6 version(14)`, `String trainerName`, `8×Bool badges`, `u24 money`, `u14 bp`, `u10 eventCount + N×Bool completedEvents`, `Bool expShareOn`, `String starterType`, `Bool hasRepel (+ u2 kind, u8 ceil(steps/2))`, `u12 drifloonWeek`, `u15 honeyDay`, `Bool hasHoney (+ Float64 slatheredAt, String foe)`, `Bool manHasEgg + 0..2×(String poke, u7 depLvl)`, `Bool autosave`, `Bool reduceGraphics`, `Float64 lastUnstuckTick`, `Float64 lcht`, `u12 trubbishWeek`, `u10 stampSpins`, `u10 #pbStamps + loop(u4,u5,u5,u3,u7)`, `String currentHoverboard`, `u5 #ownedHoverboards + loop(String)`.
- **Section 1 Bitfields:** `pokedex` (2 bits/dex#: seen, owned), `defeatedTrainers` (1 bit/battle#), `tms` (1 bit/TM#), `hms` (1 bit/HM#).
- **Section 2 (`party`):** Comma-separated `ServerPokemon:serialize()` strings (1..6).
- **Section 3 (`bag`):** `<obtainedItemsBase64>-<bagBitBuffer>` (`u10 count + loop(u10 itemNum, u7 qty)`).
- **Section 4 (`location`):** Client-encoded `BitBuffer` containing player CFrame (room-relative if indoors), `chunk.id`, and stacked interior `room.id` + exit CFrames. Preserved verbatim as `self.adventureLocationData` when saving from `battle`/`trade` contexts.

### 2.2 `PCData` (Version `6`) — Copy-on-Write Sharded Storage
- Format: `<metaBase64>;<commaSeparatedSerializedPokemon>`
- `metaBase64`: `u6 version(6)`, `Bool maxBoxes>=50`, `u6 currentBox`, `Bool hasBoxNames + names`, `Bool hasBoxWallpapers + u5 wallpapers`, `u11 nStoredPokemon`, loop `{u11 icon (egg threshold >=1450; v<5 adds +450 to >1000), Bool shiny, u6 boxNum, u5 slot(1..30)}`.
- **CoW Sharding (`DataPersistence:L120-144`):** Splits `pcData` into chunks of `259,900` characters (`PCData[userId..'_'..(i+offset)]`). If `nReqKeys > oldOffset`, writes to a fresh non-overlapping offset `oldOffset + oldKeys + 1` **before** updating the master pointer in `PlayerDataV1`, preventing partial-write corruption of the prior PC snapshot (note: stale old shard keys are never deleted).

### 2.3 `ROPowerBackups` (Version `0`)
- 97-bit Base64 (`<=20` chars): `u6 version(0)` + 7× (`u13(0)` if inactive else `Bool(lvl==2) + u12 secsRemaining`). On load, **subtracts 20 seconds** (`ReadUnsigned(12) - 20`) to penalize shiny soft-resetting.

---

## 3. Save & Load Lifecycle Sequences

```mermaid
sequenceDiagram
    participant C as Client (Driver/PlayerData/Autosave)
    participant S as Server (PlayerDataService)
    participant DP as DataPersistence
    participant DS as Roblox DataStores

    Note over C,DS: PLAYER JOIN / LOAD SEQUENCE
    S->>DP: LoadData(player) [infinite retry every 1.5s]
    DP->>DS: PlayerDataV1:GetAsync(userId)
    DP->>DS: PCData:GetAsync(userId_i+offset) [1..nReqKeys]
    DP-->>S: (mainData, pcData) cached in self.loadedData
    S->>DS: ROPowerBackups:GetAsync(userId) [-20s penalty]
    C->>S: PDS:getContinueScreenInfo()
    S-->>C: (hasSave, filteredName, badges, ownedDex)
    C->>S: PDS:continueGame()
    S->>S: deserialize(mainData) + PC_deserialize(pcData) + onGameBegin()
    S-->>C: (true, etc)

    Note over C,DS: MANUAL / AUTOSAVE (120s) / POST-ACTION SAVE
    C->>S: PDS:saveGame(etc)
    S->>S: serialize(etc) + PC_serialize()
    S->>DP: SaveData(player, mainData, pcData) [3 retries, 0.1s]
    DP->>DP: safetyCheck (3 ';', 4 '-', no ',,', PC count match)
    DP->>DS: PCData:SetAsync(shards at CoW offset)
    DP->>DS: PlayerDataV1:SetAsync(offset[n]mainData)
    DP-->>S: success bool
    S-->>C: success bool

    Note over C,DS: PLAYER LEAVING (ChildRemoved)
    S->>DS: ROPowerBackups:SetAsync(userId) ONLY (NO mainData save!)
```

### Studio Mode Override (`DataPersistence:L42-91`) [`VERIFIED`]
When `RunService:IsStudio()` is true, `DataPersistence` completely bypasses Roblox cloud DataStores and stores `mainData` / `pcData` in `Lighting.TestData` and `Lighting.TestPC` (`StringValue`s), refusing overwrites if `PlaySolo` mode is flagged.
