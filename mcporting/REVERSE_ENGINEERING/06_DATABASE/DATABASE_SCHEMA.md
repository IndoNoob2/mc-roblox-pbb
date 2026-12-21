# DATABASE SCHEMA RECONSTRUCTION (PHASE 5)

> **Verification Status:** `VERIFIED` — Reconstructed directly from `ServerScriptService.ServerModules.PlayerDataService` (`SCR_0061`), `ServerPokemon` (`SCR_0060`), `BattleEngine.BattlePokemon` (`SCR_0044`), `DataService` (`SCR_0050`), `MiningService` (`SCR_0058`/`0059`), `PBStamps` (`SCR_0449`/`0450`), `OwnerAdmin` (`SCR_0066`–`0082`), and all 21 modules in `ServerStorage.BattleData` & `ServerStorage.Data`.

---

## 1. Entity-Relationship Overview

```mermaid
erDiagram
    PLAYER_DATA ||--|{ SERVER_POKEMON : "party (1..6)"
    PLAYER_DATA ||--o{ PC_BOX : "pc.boxes (8..50, overflow 63)"
    PC_BOX ||--o{ PC_SLOT : "1..30 slots"
    PC_SLOT ||--|| SERVER_POKEMON : "serialized string"
    PLAYER_DATA ||--o{ BAG_ENTRY : "bag[1..5] (max qty 99)"
    PLAYER_DATA ||--o{ DAYCARE_SLOT : "daycare.depositedPokemon (0..2)"
    PLAYER_DATA ||--o{ PB_STAMP_INV : "pbStamps"
    PLAYER_DATA ||--|| ROPOWER_STATE : "roPowers (groups 1..7)"
    SERVER_POKEMON }o--|| POKEDEX_ENTRY : "num + forme"
    SERVER_POKEMON }o--|{ MOVEDEX_ENTRY : "moves (1..4)"
    SERVER_POKEMON }o--o| ITEM_META : "held item (item num)"
    SERVER_POKEMON }o--o| ABILITY_ENTRY : "ability / hiddenAbility"
    POKEDEX_ENTRY ||--o{ EVOLUTION_RULE : "evolved_species_id"
    POKEDEX_ENTRY ||--|| POKEDEX_MISC : "id"
    POKEDEX_ENTRY ||--|| EXPERIENCE_EV : "identifier"
    POKEDEX_ENTRY ||--|| LEARNED_MOVES : "dex num"
    POKEDEX_ENTRY ||--|{ CRY_ENTRY : "num / altForme"
    POKEDEX_ENTRY ||--|{ GIF_SPRITE : "_FRONT/_BACK/_SHINY"
    CHUNK_DEF ||--o{ ENCOUNTER_LIST : "regions.Grass/OldRod/..."
    CHUNK_DEF ||--o{ TRAINER_BATTLE : "NPC BattleId"
    TRAINER_BATTLE }o--|| TRAINER_CLASS : "TrainerClass"
    TRAINER_BATTLE ||--|{ POKEDEX_ENTRY : "Party[]"
```

---

## 2. Dynamic Runtime Player & Creature Schemas

### 2.1 `PlayerData` (`ServerScriptService.ServerModules.PlayerDataService`, `SCR_0061:L154-225`) [`VERIFIED`]
| Field | Type | Default | Mutable | Persisted | Storage Location |
|---|---|---|---|---|---|
| `userId` | `number` | `player.UserId` | No | Key | `PlayerDataV1[tostring(userId)]` |
| `trainerName` | `string` | `player.Name` | Yes (`chooseName`) | Yes | `mainData` Sec 1 (`basic` BitBuffer) |
| `money` | `number` (`0..9,999,999`) | `0` | Yes | Yes | `mainData` Sec 1 (`u24`) |
| `bp` | `number` (`0..9,999`) | `0` | Yes | Yes | `mainData` Sec 1 (`u14`) |
| `badges` | `boolean[1..8]` | `{}` | Yes | Yes | `mainData` Sec 1 (`8 × Bool`) |
| `pokedex` | `string` (Base64 bitfield) | `""` | Yes | Yes | `mainData` Sec 1 (`bit 2n-1` seen, `2n` owned) |
| `defeatedTrainers` | `string` (Base64 bitfield) | `""` | Yes | Yes | `mainData` Sec 1 (`bit battleId`) |
| `tms` / `hms` | `string` (Base64 bitfield) | `""` / `""` | Yes | Yes | `mainData` Sec 1 (`bit tmNum` / `hmNum`) |
| `completedEvents` | `{[string]: boolean}` | `{}` | Yes | Partial (104/116) | `mainData` Sec 1 (`u10` count + bit per `indexToEvent[1..104]`) |
| `expShareOn` | `boolean` | `false` | Yes | Yes | `mainData` Sec 1 (`Bool`) |
| `starterType` | `string` | `""` | Yes | Yes | `mainData` Sec 1 (`String`) |
| `party` | `ServerPokemon[1..6]` | `{}` | Yes | Yes | `mainData` Sec 2 (comma-separated `serialize()`) |
| `bag` | `Array<{num: number, quantity: number}>[1..5]` | `{{},{},{},{},{}}` | Yes | Yes | `mainData` Sec 3 (`u10` count + `{u10 num, u7 qty}`) |
| `obtainedItems` | `string` (Base64 bitfield) | `""` | Yes | Yes | `mainData` Sec 3 (bit `1..51` per `ObtainableItems`) |
| `daycare` | `{depositedPokemon: ServerPokemon[0..2], manHasEgg: bool}` | empty | Yes | Yes | `mainData` Sec 1 (up to 2 `serialize(true)` + `u7 depositedLevel`) |
| `honey` | `{slatheredAt: number, foe: ServerPokemon}?` | `nil` | Yes | Yes | `mainData` Sec 1 (`Float64` + `serialize(true)`) |
| `lastHoneyGivenDay` | `number` (15-bit day ID) | `0` | Yes | Yes | `mainData` Sec 1 (`u15`) |
| `lastDrifloonEncounterWeek` / `lastTrubbishEncounterWeek` | `number` (12-bit week ID) | `0` / `0` | Yes | Yes | `mainData` Sec 1 (`u12` each) |
| `lcht` | `number` (Float64 timestamp) | `0` | Yes | Yes | `mainData` Sec 1 (`Float64`) |
| `stampSpins` | `number` (`0..999`) | `0` | Yes | Yes | `mainData` Sec 1 (`u10`) |
| `pbStamps` | `Array<{sheet, n, color, style, quantity, id}>` | `{}` | Yes | Yes | `mainData` Sec 1 (`u4, u5, u5, u3, u7`) |
| `currentHoverboard` / `ownedHoverboards` | `string` / `string[]` | `""` / `{}` | Yes | Yes | `mainData` Sec 1 (`String`, `u5` + strings) |
| `pc` | `{currentBox, maxBoxes (8/50/63), boxes[1..63][1..30], boxNames, boxWallpapers}` | 8 boxes | Yes | Yes | Separate DataStore `PCData` (sharded at 259,900 chars) |
| `roPowers` | `{powerLevel: number[7], lastPurchasedAt: number[7]}` | zeros | Yes | Yes | Separate DataStore `ROPowerBackups` (97-bit Base64) |
| `fishingStreak` | `number` | `0` | Yes | **No** | Session-only |
| `flags` | `{gotAbsol, landorusEnabled, hasjkey, DinWM, TinD}` | `{}` | Yes | **No** | Transient server authorization flags |
| `ownedGamePassCache` | `{[passId]: boolean}` | `{}` | Yes | External | Cached from `MarketplaceService` / bag charms |
| `location` / `options` / `repel` | Client `etc` DTO | — | Yes | Yes | `mainData` Sec 1 (`options`, `repel`) & Sec 4 (`location` CFrame + chunk + room stack) |

### 2.2 `ServerPokemon` (`ServerScriptService.ServerModules.ServerPokemon`, `SCR_0060`) [`VERIFIED`]
| Field | Type / Bit Width (v4/v5) | Default / Domain | Persisted | Notes |
|---|---|---|---|---|
| `version` | `u6` | `4` (or `5` if `cheatSpeed` set) | Yes | BitBuffer header |
| `num` | `u10` (`1..802`) | Species National Dex # | Yes | Joined to `Pokedex` & `PokedexMisc` |
| `forme` | `String?` | `nil` or forme id (e.g. `'alola'`, `'bb'`, `'sky'`, `'wash'`) | Yes | Conditional 1-bit presence flag |
| `level` / `experience` | `u7` (`1..80`) / `u21` | Cap `_f.levelCap = 80` | Yes | EXP serialized (`u21`); level derived or explicit |
| `nickname` | `String?` | `nil` | Yes | Stripped on trade |
| `ivs` | `6 × u5` (`0..31`) | `[HP, Atk, Def, SpA, SpD, Spe]` | Yes | 30 bits total |
| `evs` | `6 × u8` (`0..252`, sum `<=510`) | `[0,0,0,0,0,0]` | Yes | 48 bits total |
| `nature` | `u5` (`1..25`) | Random `1..25` | Yes | Maps to +/-10% stat pair |
| `gender` | `String?` (`'M'`/`'F'`/nil) | Weighted by `Pokedex.genderRatio` | Yes | 1-bit flag + 1-bit M/F |
| `shiny` | `Bool` | Rolled via `shinyChance` | Yes | See `FORMULA_REFERENCE.md` |
| `hiddenAbility` / `swappedAbility` / `personality` | `Bool` / `Bool` / `u32` | `personality % 2` selects slot 1 vs 2 | Yes | Ability Capsule toggles `swappedAbility` |
| `moves` | `1..4 × {id: u10, pp: u6, ppup: u2}` | From `LearnedMovesLiteral` | Yes | **BUG:** 6-bit PP overflows 64 PP moves (`pp=64 -> 0`); `inPC=true` omits `pp` |
| `hp` / `status` | `u10` / `3-bit` (+ sleep turns) | Full HP / `nil` | Party only | Omitted when `inPC = true` (PC heals on deposit) |
| `happiness` | `u8` (`0..255`) | `PokedexMisc.base_happiness` (usually `70`) | Yes | Drives friendship evolutions & Return/Frustration |
| `item` | `u10?` (`ItemMeta.item_id`) | `nil` | Yes | Held item |
| `pokeball` | `u5` (`1..31`) | `1` (Poké Ball) | Yes | 31 balls incl. 18 custom PBB Type Balls |
| `egg` / `eggCycles` / `fossilEgg` | `Bool` / `u7` / `Bool` | `false` / `hatch_counter` | Yes | `fossilEgg` frozen until revived via `reviveFossil` |
| `ot` | `u32` | Catcher `UserId` (`12301` Ash-Greninja) | Yes | Determines traded EXP bonus (`1.5×`) & breeding odds |
| `untradable` | `Bool` | `true` for starter / gifted event mons | Yes | Enforced client-side only (`Trade` bug!) |
| `stamps` | `0..3 × {sheet, n, color, style}` | `{}` | Yes | Up to 1 (or 3 w/ `ThreeStamps` pass) |
| `cheatSpeed` | `u10?` (v5 only) | `nil` (`999` on `GiveAurSArceus`) | Yes (v5) | Overrides Speed stat directly; bypasses `isIllegal()` |

---

## 3. Static Master Game Database Schemas (`ServerStorage.BattleData` & `ServerStorage.Data`) [`VERIFIED`]

All 21 static data modules are compiled into the server singleton `_f.Database` at boot by `ServerModules.DataService` (`SCR_0050:L39-380`).

| Table / Module | ScriptID | Format | Exact Records | Primary Key | Key Columns / Fields |
|---|---|---|---:|---|---|
| `BattleData.Pokedex` | `SCR_0099` | Lua Table | **950** (`802` species + `148` formes) | `speciesId` (lowercase) | `num`, `species`, `baseSpecies`, `forme`, `types[1..2]` (numeric 1..18), `genderRatio`/`gender`, `baseStats[6]`, `abilities[1..2]`, `hiddenAbility`, `heightm`, `weightkg`, `eggGroups`, `otherFormes`, `evos`/`prevo`, `evolution` |
| `Data.PokedexMisc` | `SCR_0106` | CSV | **738** | `id` (dex #) | `id`, `identifier`, `color_id`, `shape_id`, `capture_rate`, `base_happiness`, `hatch_counter`, `growth_rate_id`, `egg_icon`, `classification`, `flavor_text` |
| `Data.Experience` | `SCR_0108` | CSV | **815** | `identifier` | `identifier`, `exp` (base EXP yield), `hp`, `atk`, `def`, `spa`, `spd`, `spe` (EV yields) |
| `Data.Evolution` | `SCR_0104` | CSV | **374** | `evolved_species_id` | 19 columns: `evolved_species_id`, `evolution_trigger_id` (`1`=LevelUp `308`, `2`=Trade `26`, `3`=UseItem `39`, `4`=Shedinja `1`), `trigger_item_id`, `minimum_level`, `gender_id`, `location_id`, `held_item_id`, `time_of_day`, `known_move_id`, `known_move_type_id`, `minimum_happiness`, `minimum_affection`, `relative_physical_stats`, `party_species_id`, `party_type_id`, `trade_species_id`, `needs_overworld_rain`, `turn_upside_down`, `priority` |
| `Data.LearnedMovesLiteral` | `SCR_0114` | Lua Array | **738** | `[dexNum]` | `{levelUp = {{lvl, moveNum...}}, machine = {moveNum...}, egg = {moveNum...}}` (`303` species have `egg`; `0` `tutor`; patched in `DataService` for Female Meowstic, Shaymin-Sky, Dark Palkia, HM Rock Climb `431`, TM Aurora Veil `694`) |
| `BattleData.Movedex` | `SCR_0102` | Lua Table + Callbacks | **717** (`maxNum=719`) | `moveId` | `num`, `accuracy`, `basePower`, `category` (`Physical:285`, `Status:240`, `Special:194`), `name`, `pp`, `priority`, `flags`, `secondary`/`secondaries`, `target`, `type`, `volatileStatus`/`status`/`boosts`, Showdown `on*` event callbacks |
| `Data.MoveDesc` | `SCR_0109` | Line-CSV | **626** | `MoveName` | `MoveName,ShortDescription` |
| `Data.TMs` | `SCR_0110` | CSV | **118** | `tm` | `tm` (`1..118`), `move` |
| `BattleData.Abilities` | `SCR_0098` | Lua Table + Callbacks | **196** | `abilityId` | `id`, `name`, `rating`, `num`, Showdown `on*` hooks (`onModifyAtk`, `onStart`, `onBasePower`, `onTryHit`, etc.) |
| `BattleData.Statuses` | `SCR_0100` | Lua Table + Callbacks | **27** | `statusId` | `brn`, `par`, `slp`, `frz`, `psn`, `tox`, `confusion`, `flinch`, `trapped`, `trapper`, `partiallytrapped`, `lockedmove`, `twoturnmove`, `choicelock`, `mustrecharge`, `futuremove`, `stall`, `gem`, `aura`, `raindance`, `primordialsea`, `sunnyday`, `desolateland`, `sandstorm`, `hail`, `deltastream`, `arceus` |
| `BattleData.TypeChart` | `SCR_0101` | Lua Matrix | **18 × 18** | `[defender][attacker]` | Values: `2` (`SUPER_EFFECTIVE`), `0.5` (`NOT_VERY_EFFECTIVE`), `0` (`DOES_NOT_AFFECT`), omitted=`1` |
| `BattleData.Items` | `SCR_0103` | Lua Table + Callbacks | **346** | `itemId` | `id`, `name`, `num`, `fling`, `isBerry` (67), `megaEvolves`/`megaStone` (48 incl. `gengariteh`), `isPokeball`, `isChoice`, Showdown `on*` hooks |
| `Data.ItemMeta` | `SCR_0117` | CSV | **668** | `item_id` | `item_id`, `name`, `sell_price`, `bag_kind` (`1`:311, `2`:45, `3`:46, `4`:67, `5`:131, blank:68), `battle_kind` (`1`:Balls 46, `2`:Medicine, blank:576), `desc` |
| `Data.ObtainableItems` | `SCR_0111` | Lua Array | **51** | `[1..51]` | Ordered `itemId` array (`#1 potion` Route 1 .. `#51`); bit-indexed in `PlayerData.obtainedItems` (**order immutable**) |
| `Data.Trainers` | `SCR_0116` | Lua Table | **41** classes, **217** battles | `TrainerClassData[name]`, `Battles[1..217]` | Class: `Gender`, `EyesMeetMusic`, `BasePayout`, `Difficulty` (`1..5`); Battle: `Name`, `TrainerClass`, `IntroPhrase`, `LosePhrase`, `Interact`, `RematchQuestion`, `WinEvent`, `Party[]` |
| `Data.Chunks` | `SCR_0105` | Lua Table | **71–73** chunks, **64** encounter lists | `chunkId` | `buildings`, `regions[name]`: `Music`, `MusicVolume`, `SignColor`, `BlackOutTo`, `NoFly`, `IsDark`, `Raining`, `Grass`/`OldRod`/`MiscEncounter`/`PalmTree`/`PineTree`/`HoneyTree` |
| `Data.Cries` & `AltCries` | `SCR_0112`/`0113` | CSV | **802** + **65** | `num` / `soundName` | `soundId` (`1..17` audio spritesheets mapped in `DataService:L104-107`), `startTime`, `duration` |
| `Data.GifData` | `SCR_0118` | Lua Table | **2,042** entries (`3,361` sheets) | `[_FRONT/_BACK/_SHINY_*][species]` | `sheets = {{id, rows, startPixelY?}}`, `nFrames`, `fWidth`, `fHeight`, `framesPerRow`, `scale?`, `inAir?` |
| `Data.IllegalPokemon` | `SCR_0115` | Line Bitmap | **720** (`138` flagged) | Line # = Dex # | `0` = legal, non-zero = flagged illegal in trade/RTD/battle checks |
| `MiningService.Items` | `SCR_0059` | Lua Table | **54** items + **7** iron shapes | index `1..54` | `id`, `Chance` (weighted as `Chance^1.2`), 2D bitmask `Shape`, spritesheet coords, `Rotation` |
| `PBStamps.StampData` | `SCR_0450` | Lua Table | **33** particles (**31** active), **208** variants × **4** styles = **832** stamps | `(sheet, n, color, style)` | `Tier` (`1..5`: 48/33/10/6/3%), `Color` (`1..20`), `Style` (`1..4`; Style 5 `Rise` unimplemented) |
