# SYSTEM DEEP ANALYSIS 04: ECONOMY, INVENTORY, PC, TRADE & PVP MULTIPLAYER

## A. Purpose
Manage player inventory (668 items + 118 TMs/HMs), dual currencies (Pokédollars & BP), 5 shop systems, Robux monetization, Ro-Powers, 50-box PC storage, multiplayer trading, competitive 1v1/2v2 PvP, ELO leaderboards, spectating, and RTD cross-place travel.

## B. Entry Point
- **Menus:** `Plugins.Menu` (`SCR_0633`) -> `Bag`, `Shop`, `BPShop`, `PC`, `RoPowers`, `RTD`, `TrainerCard`, `Pokedex`, `Map`, `Options`.
- **Multiplayer Hubs:** `ServerModules.Context` activates `Colosseum` (`2v2Board`, `SpectateBoard`, `Plugins.PVP`) on `5471671498` and `Resort` (`TradeManager`, `Plugins.Trade*`) on `5471699911`.

## C. Dependencies
`PlayerDataService`, `GetShop`, `PCService`, `Marketplace`, `TradeManager`, `Elo`, `BattleEloManager`, `2v2Board`, `SpectateBoard`, `DataPersistence`, `ItemMeta`, `BattleData.Items`, `TMs`, `Assets`, `Plugins.{Menu*,Trade*,PVP,MarketClient,PlayerList}`.

## D. Data Flow
- **Shops:** Client calls `PDS:getShop(shopId)` -> server caches `self.currentShop` -> client queries `maxBuy`/`bMaxBuy` -> `buyItem`/`buyWithBP`/`sellItem` -> `PDChanged`.
- **PC:** `openPC` returns serialized snapshot of party + boxes -> client stages moves/heals locally -> `closePC(id, changes)` commits batch diff atomically on server.
- **Trade:** `TradeRequest` relay -> `TradeFunction`/`TradeEvent` sync 4-slot offers -> `TradeManager` invokes `performTrade` on both `PlayerData`s -> saves both DataStores + `TradeHistory`.
- **PvP/ELO:** `BattleRequest` / `2v2Board` -> `BattleEngine` -> `BattleEloManager` -> `Elo:adjustRanks` + `PVPHourBattleHistoryV3` + `PVPWinStreak` -> `UpdatePlayerlist` & `bpAwarded`.

## E. Logic Flow
- **Bag & Economy:** 5 pouches capped at 99; TMs/HMs stored as bitfields (infinite use); `MAX_MONEY = 9,999,999`, `MAX_BP = 9,999`; `>=10` Poké Balls grants 1 Premier Ball; `bpstore` allows buying BP items with Pokédollars; Foxy's Lucky Lotto (`buyTicket` `$3,000` -> `giveTicketItems(1..5)`).
- **Ro-Powers:** 7 groups (Lv 1–2, 3600s personal timer; Group 6 retired; `-20s` soft-reset deduction).
- **Trading:** Strips nicknames & returns sender's PB Stamps, allows PC overflow up to Box 63, triggers `generateEvolutionDecision(2)` trade evolutions.
- **PvP & ELO:** 1v1 ranked updates `StandardPVPd` (`R0=800`, floor `100`, `K=32/24/16`, `display=(R-800)*4`) & awards `clamp(streak,1,5)` BP subject to 1-hour pairwise cooldown (`PVPHourBattleHistoryV3`); 2v2 awards no ELO/BP.

## F. State Management
Server holds `currentShop`, `pcSession`, `TradeManager` active trades, `2v2Board` queue tables, `SpectateBoard` battle list, and `ownedGamePassCache`.

## G. Event Flow
`PDS:*`, `TradeRequest/Function/Event`, `BattleRequest`, `2v2e/f/TPUS`, `SpecE/F`, `GetPlayerPlaceInstanceAsync`, `PDChanged`, `PCPassPurchased`, `ItemProductPurchased`, `rpActivate`, `bpAwarded`, `UpdatePlayerlist`, `UpdateTitle`.

## H. Validation & Critical Flaws (`VERIFIED`)
1. `PDS:giveTicketItems(1..5)` — zero check of `buyTicket` payment (free Mega Stones / Master Balls).
2. `Assets.productId.RoPowers` all `1057673873` + inner-loop `break` -> buying 1 Ro-Power activates ALL 7 groups!
3. `Trade` `untradable` check & 5s anti-scam timer are **client-only**; P1/P2 dual DataStore save is non-atomic (duplication/loss hazard); `self.p2tarde` typo; PC-overflow branch forgets `pokemon.stamps = nil`.
4. `PC_HasSpace()` loops `1..50` (always true); `PCService:close` lacks server healthy/non-egg party validation.
5. `NaN` bypass on `buyItem`/`sellItem`/`tossItem`/`buyWithBP`; `addMoney` full-wallet check dead.
6. `RTD` hardcodes legacy place IDs (`5359699923/5471671498/5471699911`) that do not match `Pengujian Beta` (`96084932696793`).

## I. Failure Handling
- `PCService:close` catches errors and posts crash trace to legacy Discord webhook (`0055:L308`).
- `TradeManager` rolls back RAM via `cancelTrade()` on save error (but cannot roll back already-written P1 DataStore!).
- `PVPHourBattleHistoryV3` fails open (`true`) on DataStore error.

## J. Persistence
`PlayerDataV1`, `PCData`, `ROPowerBackups`, `TradeHistory`, `EloRanks_StandardPVPd`, `EloMeta_StandardPVPd`, `PVPHourBattleHistoryV3`, `PVPWinStreak`.

## K. Output
Updated inventories, currencies, PC boxes, traded Pokémon, ELO rankings, and RTD teleports.

## L. Related Systems
`BattleEngine`, `ServerPokemon`, `DataPersistence`, `Plugins.Menu`, `OwnerAdmin` (Economy/Items/Pokemon commands).
