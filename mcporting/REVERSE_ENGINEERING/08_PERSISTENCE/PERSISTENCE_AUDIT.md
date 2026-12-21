# PERSISTENCE & DATA INTEGRITY AUDIT (PHASE 7)

> **Verification Status:** `VERIFIED` (Code paths) / `RESTRICTED` (Live Cloud DataStore contents — Open Cloud `GET /cloud/v2/universes/10781386555/data-stores` returned `403 Forbidden`).

---

## 1. Saved vs. Unsaved State Matrix

| Category | Persisted? | Storage Target | Save Trigger(s) |
|---|---|---|---|
| Trainer Name, Money, BP, Badges, Pokédex, Trainers, TMs/HMs, 104 Events | **YES** | `PlayerDataV1` | Manual Save, 120s Client Autosave, Post-Spin/Dive/Hoverboard/Trade |
| Party Pokémon (1–6), Bag Items (5 pouches), Obtainable Items (#1–51), Day Care, Honey Tree, PB Stamps, Hoverboards, Location/Room Stack, Options, Repel | **YES** | `PlayerDataV1` | Same as above |
| PC Storage Boxes (up to 63 boxes × 30 slots), Box Names, Wallpapers | **YES** | `PCData` (CoW sharded) | Same as above |
| Active Ro-Power Timers (7 groups) | **YES** | `ROPowerBackups` | On purchase & on `Players.ChildRemoved` |
| PvP ELO Rating, Rank, Win Streak, 1h Pairwise Cooldown | **YES** | `EloMeta_*`, `EloRanks_*`, `PVPWinStreak`, `PVPHourBattleHistoryV3` | Immediately after ranked 1v1 PvP match |
| Completed Trade Audit Trail | **YES** | `TradeHistory` | Immediately upon trade completion |
| Fishing Streak (`fishingStreak`) | **NO** | RAM only | Reset on leave / missed bite |
| 12 Unserialized `PlayerEvents` (e.g., `GiveAurSArceus`, `TessAfterGym`) | **NO** | RAM only (`completedEvents` bit missing in `indexToEvent`) | Re-triggerable every session! |
| Transient Authorization Flags (`gotAbsol`, `landorusEnabled`, `hasjkey`, `DinWM`, `TinD`) | **NO** | RAM only | Re-evaluated per session |
| Marketplace `purchaseHistory` receipt deduplication (`Marketplace:L6`) | **NO** | RAM only | Lost on server restart! |
| Guest Players (`userId < 1`) | **BLOCKED** | N/A | Explicitly blocked in `DataPersistence` & `PlayerDataService` |

---

## 2. Critical Persistence Vulnerabilities, Bugs & Risks (`VERIFIED`)

| Severity | Finding | Exact Evidence | Technical Impact |
|---|---|---|---|
| **CRITICAL** | **Zero Session Locking** | `DataPersistence` (`0039.luau:120-168`) | Uses raw `GetAsync`/`SetAsync` with no lock key, no `UpdateAsync` version guard, and no `MemoryStoreService`. Rapid server hops (`RTD` between Main/Colosseum/Resort) or dual-session crashes cause last-write-wins rollback/item duplication. |
| **CRITICAL** | **No Save-on-Leave & No `BindToClose`** | `PlayerDataService` (`0061.luau:4270-4278`) | `Players.ChildRemoved` ONLY saves `ROPowerBackups`. Neither `PlayerRemoving` nor `game:BindToClose` flushes `mainData`/`pcData`. Unsaved progress between 120s autosaves is permanently lost on crash/disconnect. |
| **CRITICAL** | **Non-Atomic Dual-Player Trade Persistence** | `TradeManager` (`0049.luau:280-310`) | Saves Player 1 first, then Player 2. If P1 succeeds and P2 fails, `cancelTrade()` rolls back P1 in RAM only — P1's DataStore already contains the post-trade state, creating a Pokémon duplication/loss window! |
| **CRITICAL** | **`AdminPanel.DatastoreModule` Table Corruption & Connection Leak** | `AdminPanel` (`0001:L44-45`), `DatastoreModule` (`0003:L47`) | `if type(Data) == table` compares a string (`"table"`) against the global `table` library (always `false`), causing edits to overwrite structured DataStore tables with raw strings (`"nil"` on delete); remotes connected inside `PlayerAdded` cause $N\times$ duplicate writes. |
| **HIGH** | **Repel Steps Quartered on Every Save** | `Plugins.PlayerData:L138` + `PlayerDataService:L3805,3999` | Client divides `repel.steps` by 2 in `getEtc()`, server divides by 2 *again* during serialization, and load only multiplies by 2. Also `etc.repel.more` is checked at `L4001` before bag deserialization (`L4103`), so it is always `nil`. |
| **HIGH** | **6-Bit Move PP Overflow** | `ServerPokemon:serialize` (`0060:L1344`) | Serializes PP in 6 unsigned bits (`0..63`); moves with 64 max PP (40 base + 3 PP Ups) overflow to `0`! |
| **HIGH** | **`PlayerData:destroy()` Typo Leaks Sessions** | `PlayerDataService:L4255` | References `self.hony.foe` instead of `self.honey.foe`, crashing inside `pcall` on player leave and skipping cleanup of `pcSession` and `mineSession`. |
| **MEDIUM** | **Orphaned PC DataStore Shards** | `DataPersistence:L120-144` | Copy-on-write offset advances permanently without removing old `userId_i` shard keys. |
| **MEDIUM** | **In-Memory Only Receipt Deduplication** | `ServerModules.Marketplace:L6-22` | `purchaseHistory` table is not stored in DataStore; duplicate Roblox `ProcessReceipt` retries across server restarts could re-grant DevProducts. |
| **MEDIUM** | **`Autosave:queueSave()` No-Op Stub** | `Plugins.Autosave:L57-69` | Waits for `canSave()`, then clears thread without calling `attemptSave()`. |
| **MEDIUM** | **Deprecated DataStore v1 `OnUpdate`** | `Notification` (`0037.luau:97,104`) | Relies on legacy `OnUpdate` polling across 14 `Notification_shard*` stores instead of `MessagingService`. |
| **LOW** | **Infinite Retry Loop on `getSaveData`** | `PlayerDataService:L4168-4184` | Retries `LoadData` forever every `1.5s` without backoff or user timeout UI. |

---

## 3. Verification Boundaries (What Could NOT Be Verified Statically)
- **Live Cloud DataStore Contents (`RESTRICTED` / `UNKNOWN`):** Open Cloud API `GET /cloud/v2/universes/10781386555/data-stores` returned `403 Forbidden` due to missing MCP scope. Existing player records, `Banned.List` contents, `Doc.Reports` backlog, and live `EloRanks_StandardPVPd` entries cannot be inspected statically.
- **Historical Save Version Distribution (`UNKNOWN`):** Serialization code supports reading legacy `mainData` v0–v14 and `pcData` v0–v6 (including egg-icon `1000 -> 1450` migration for v<5), but whether live players on `Pengujian Beta` hold pre-v14 saves cannot be checked without cloud DataStore read access.
