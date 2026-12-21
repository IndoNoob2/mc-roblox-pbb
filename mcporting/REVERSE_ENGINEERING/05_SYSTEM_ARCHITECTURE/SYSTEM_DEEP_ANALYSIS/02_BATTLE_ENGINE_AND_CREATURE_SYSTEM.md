# SYSTEM DEEP ANALYSIS 02: BATTLE ENGINE & CREATURE SYSTEM

## A. Purpose
Execute complete Gen 1–7 turn-based Pokémon battles (Wild, Trainer, Gym, 1v1 PvP, Doubles, 2v2 Multi, Spectated) and manage creature creation, stat computation, capture, EXP/EV progression, evolution, breeding, and usable items.

## B. Entry Point
- **Battle Start:** Client calls `BattleFunction('new', params)` (wild/trainer) or `BattleRequest` / `2v2Board` -> `ServerModules.BattleEngine:new(...)` (`SCR_0041`).
- **Creature Creation:** `ServerModules.ServerPokemon:new(data, playerData)` (`SCR_0060`).
- **Items:** `PDS:useItem(itemId, slot)` -> `ServerStorage.src.UsableItemsServer` (`SCR_0472`).

## C. Dependencies
`BattleEngine` (+ `Extension`, `Data`, `BattlePokemon`, `BattleSide`, `TwoPlayerSide`, `BattleEloManager`), `ServerPokemon`, `BattleUtilities`, `BattleData.{Pokedex,Movedex,Abilities,Items,Statuses,TypeChart}`, `Data.{PokedexMisc,Experience,Evolution,LearnedMovesLiteral,Trainers,Cries,GifData,IllegalPokemon}`, `PlayerDataService`, `Elo`, `Plugins.Battle*`, `BattleGui`, `MoveAnimations`.

## D. Data Flow
1. Server instantiates `Battle`, 2 `BattleSide`s (or `TwoPlayerSide`s for 2v2), and `BattlePokemon` wrappers around `ServerPokemon` instances.
2. Battle emits pipe-delimited Showdown protocol lines (`|switch|`, `|move|`, `|-damage|`, `|capture|`, `|exp|`, `|win|`) + side request JSON over `BattleEvent`.
3. Client `Plugins.Battle.Actions` (`SCR_0662`) parses each log line sequentially, triggering 2D `AnimatedSprite` animations, `MoveAnimations` (`80` custom handlers), cries, HP bar tweens, and `BattleGui` menus.
4. Client posts chosen decisions (`move N [mega]`, `switch N`, `ball <id>`, `run`) back via `BattleEvent('choose')`.

## E. Logic Flow
- **Event Hook Runtime (`BattleEngine:L531-534`):** Calls hooks on `Abilities` (196), `Movedex` (717), `Items` (346), and `Statuses` (27) by mutating `getfenv(fn)['self'] = battle` before invocation and restoring afterward.
- **Turn Order:** Switches -> Mega Evolution (49 palettes) -> Moves sorted by priority, speed (inverted in Trick Room), and random tiebreak -> Residual end-of-turn hooks.
- **Exact Formulas:** Verified in [FORMULA_REFERENCE.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/06_DATABASE/FORMULA_REFERENCE.md) (Stats, Gen 5/6 4096 half-down Damage, Gen 6 `1.5×` Crit, `math.random(99) >= acc`, Capture + Critical Capture, 31 Poké Balls incl. 18 custom `3.5×` Type Balls, Gen 6 non-split EXP capped at Lv.80, EV yield, Shiny odds + Chain Fishing, Breeding/Egg cycles).

## F. State Management
- Active battles indexed in `BattleEngine` by unique `battleId`; each `PlayerData` tracks `isInBattle()`.
- `BattlePokemon` holds volatile states, boosts (`-6..+6`), Mega/Forme overrides, and copies back HP, status, PP, EXP, EVs, happiness, and Sketch moves to `ServerPokemon` on battle end.

## G. Event Flow
- `BattleFunction` (`11` whitelisted C→S RPCs), `BattleEvent` (`7` C→S verbs + S→C stream), `PDS:makeDecision` (evolution confirmation & 4-move replacement), `PDChanged`, `AwardBP`/`bpAwarded`.

## H. Validation
- Server validates move legality, PP, trapping, disabled moves, bag item ownership, and target indices.
- **Confirmed Gaps/Bugs:** 90s PvP timer is client-enforced only; `tryRun` unconditionally returns `true`; `BattleSide:AIChooseMove` has 3 bugs causing random fallback; `Statuses.choicelock` (`L282`) inverted; `BattlePokemon` Hidden Power (`L209-213`) uses wrong IV order & 0-based Lua index; `awardQueuedExp` (`L3987`) skips level-up moves; `tryCapture` (`L4370-4383`) iterates strings instead of `moveset` and drops sleep turns; `ServerPokemon:serialize` (`L1344`) 6-bit PP overflows 64 PP; `UsableItemsServer` EV resets omit `calculateStats()`.

## I. Failure Handling
- AI decisions wrapped in `pcall` (silently falling back to random moves on error).
- Disconnect/forfeit triggers automatic loss resolution and side cleanup; ELO/BP updates wrapped in `pcall`.

## J. Persistence
HP, status, PP, EXP, EVs, caught Pokémon, hatched eggs, evolutions, happiness, money, and items mutate `PlayerData` in RAM (saved on next `saveGame` / 120s Autosave). PvP ELO/streaks persist immediately to `EloRanks_*`, `EloMeta_*`, `PVPHourBattleHistoryV3`, and `PVPWinStreak`.

## K. Output
Updated party/PC Pokémon, Pokédex seen/owned bits, money/BP/ELO, defeated trainer bits, and story `WinEvent` triggers.

## L. Related Systems
`PlayerDataService`, `DataService`, `Elo`, `Plugins.WalkEvents`, `Plugins.Fishing`, `Plugins.Events`, `Plugins.Menu` (Bag/Party/Summary).
