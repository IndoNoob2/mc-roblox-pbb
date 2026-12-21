# D2 Technical Dossier: Battle Engine, ServerPokemon, Capture, Evolution, Formulas & Battle Client

**Target Game**: `Pengujian Beta` (Roblox PlaceId `96084932696793` — Pokémon Brick Bronze / PBB fork)  
**Scope**: Complete static reverse engineering of all **26 assigned scripts** in `D2_BATTLE_POKEMON_FORMULAS` (100% of lines read), plus **8 cross-referenced server/data modules** (`PlayerDataService`, `Elo`, `SDriver`, `TradeManager`, `BattleData.Statuses`, `BattleData.TypeChart`, `Data.Evolution`, `BattleData.Abilities`, `BattleData.Items`) verified directly in source to resolve external constants and callbacks.  
**Verification Legend**:
- `VERIFIED`: Directly confirmed in source code with exact script `fullPath`, function name, and line numbers.
- `PARTIALLY VERIFIED`: Core logic confirmed in assigned scripts; secondary data tables live in `AUTO_DATA_TABLES` or adjacent services.
- `INFERRED`: Logically deduced from verified code structure/comments without explicit runtime confirmation.
- `UNKNOWN`: Referenced externally or dynamically without static definition in inspected scripts.
- `NOT FOUND`: Confirmed absent/unimplemented across all inspected battle, item, and player-data scripts.

---

## Executive Summary & Key Findings

1. **Core Architecture (`VERIFIED`)**: The server battle engine (`ServerScriptService.ServerModules.BattleEngine`, 4,968 lines) is a direct Lua port of **Gen 6 Pokémon Showdown** (originally 2011–2015, adapted by Tate Mouser / `tbradm`), heavily extended for RPG progression (wild encounters, trainer battles, capture, EXP/EV yields, bag items, Mega Evolution, 2v2 multiplayer via `TwoPlayerSide`, ELO ranking, and spectating). It emulates JavaScript `this`-binding inside Showdown event callbacks by mutating Lua function environments (`getfenv(fn)['self'] = obj`).
2. **Data Persistence (`VERIFIED`)**: `ServerPokemon` (`0060.luau`, 1,515 lines) packs an entire Pokémon into a compact **Base64 BitBuffer** (versions 0–5; active versions are `4` standard or `5` when `cheatSpeed` is set).
3. **Key Verified Counts (`VERIFIED`)**:
   - **26** assigned scripts inspected (note: `ServerStorage.Plugins.Battle.Side` appears twice as byte-for-byte duplicates `0658.luau` and `0663.luau`, 370L each).
   - **31** Poké Ball IDs (`ServerPokemon.balls` / `Plugins.Pokemon.balls`), including **18** custom PBB Type-specific balls (`3.5x` catch multiplier).
   - **49** Mega Evolution color palettes (`MegaColors` in `BattleEngine.Extension`), including custom Shiny-only Halloween Mega Gengar (`GengarH` / `gengariteh`).
   - **25** Natures, **6** EXP growth curves, **10** Evolution Stones, **6** custom PBB EV Reset items, **3** client-only Repels.
   - **80** custom animation handlers in `MoveAnimations` (`0617.luau`): **6** status animations, **13** two-turn `prepare` animations, and **61** move animations.
   - **Level cap**: `_f.levelCap = 80` (`ServerScriptService.SDriver`, `0085.luau` L46).
4. **High-Impact Source Bugs & Exploits Verified (`VERIFIED`)**:
   - **Broken Choice Lock**: `BattleData.Statuses` (`0100.luau` L282) checks `if pokemon:getItem().isChoice` instead of `if not ...`, immediately unlocking Choice Band/Scarf/Specs users.
   - **Broken Hidden Power**: `BattlePokemon` (`0044.luau` L209–213) reads IV parity in wrong order (`hp,atk,def,spa,spd,spe` instead of `hp,atk,def,spe,spa,spd`) and indexes a 1-based Lua table with a 0-based result (`0..15`), producing `nil` for index 0 and making Dark (#16) unreachable.
   - **Broken NPC Trainer AI**: `BattleSide:AIChooseMove` (`0045.luau` L314, L336, L381–383) has three bugs (`chance = 0` overwrites table for Spore; inverted accuracy `100/accuracy`; shadowed `local maxDamage, minDamage` throwing nil arithmetic inside `pcall`), causing most damaging NPC turns to silently fall back to random move selection.
   - **Level-Up Move Skipping**: `BattleEngine:awardQueuedExp` (`0041.luau` L3987) initializes `nextLevelUpMove` with `lum[1] >= levelStart` instead of `> levelStart`, stalling the pointer whenever the Pokémon had a learnset entry at `levelStart` and skipping all higher-level moves learned in that battle.
   - **Capture PP/Sketch & Sleep Bug**: `BattleEngine:tryCapture` (`0041.luau` L4370–4383) iterates `pokemon.moves` (string IDs) instead of `pokemon.moveset` (tables), wiping PP tracking / breaking Sketch persistence, and writes `'slp'` without a duration suffix (dropped to `0` on serialize).
   - **6-Bit PP Serialization Overflow**: `ServerPokemon:serialize` (`0060.luau` L1344) writes move PP as 6-bit unsigned (`0..63`), overflowing 40-base-PP moves with 3 PP Ups (`64`).
   - **Unconditional Wild Escape**: `BattleEngine:tryRun` (`0041.luau` L3879–3895) has the escape formula commented out and always returns `true`.
   - **Client-Enforced PVP Timer**: 90-second PVP turn timeout (`ServerStorage.Plugins.Battle`, `0654.luau` L2001–2031) runs solely on the client; a modified client can stall indefinitely.
   - **EV Reset Stale Stats**: `UsableItemsServer` (`0472.luau` L343–402) sets `pokemon.evs[i] = 0` without calling `pokemon:calculateStats()`.

---

## 1. Creature / Pokémon Data Model (`ServerPokemon` + `BattlePokemon` + `Plugins.Pokemon`)

### 1.1 `ServerPokemon` Instance Schema (`VERIFIED`)
**Source**: `ServerScriptService.ServerModules.ServerPokemon` (`0060.luau`, L1–1515).

| Field | Type | Initialization / Range | Exact Citation |
| :--- | :--- | :--- | :--- |
| `PlayerData` | `ServerPlayerData` | Owner reference (cleared in `:destroy()`) | `0060.luau` L106, L1510–1512 |
| `flags` | `table` | Per-instance transient flags | `0060.luau` L107 |
| `personality` | `uint32` | `math.floor(2^32 * math.random())` if omitted | `0060.luau` L112 |
| `name` / `num` / `data` | `string`/`int`/`table` | Resolved via `getData()` (`PokemonByNumber` / `getPokedexData(id, forme)`, handling Meowstic-F & Pumpkaboo/Gourgeist) | `0060.luau` L115–129, L243–255 |
| `forme` | `string?` | Internal forme key (e.g., `'sky'`, `'hallow'`, `'bb'`, `'s'`, `'L'`, `'S'`, `'o'`, `'e'`) | `0060.luau` L243–255, L412–466 |
| `egg` | `boolean?` | `true` if unhatched egg (`level` defaults to `1` in constructor; `eggCycles` set by caller, e.g. `PlayerDataService:breed` defaults missing `eggCycles` to `40`) | `0060.luau` L151–157, L1293–1297; `0061.luau` L2576–2580 |
| `fossilEgg` | `boolean?` | `true` for unrevived fossil egg; excluded from step countdown | `0060.luau` L260–265, L1295; `0061.luau` L879 |
| `eggCycles` | `int` | Remaining 256-step cycles (`0..127` serialized in v3+) | `0060.luau` L1296; `0061.luau` L2576–2583 |
| `shiny` | `boolean` | Rolled in constructor if `self.shiny == nil` and `self.shinyChance` set | `0060.luau` L132–149 |
| `untradable` | `boolean?` | Blocks trading; stripped from Eevee & Eeveelutions on deserialize | `0060.luau` L1299, L1408–1416 |
| `hiddenAbility` | `boolean?` | Forces slot 3 (`data.hiddenAbility`) when species has one | `0060.luau` L1182–1191 |
| `swappedAbility` | `boolean?` | Flips normal ability parity (toggled by Ability Capsule) | `0060.luau` L1187–1190, `0472.luau` L24 |
| `nickname` | `string?` | Filtered via `TextService:FilterStringAsync`, ASCII `32..126`, strips `|`, max 12 chars | `0060.luau` L469–498 |
| `pokeball` | `int` (`1..31`) | Index into `Pokemon.balls` (default `1` = `'pokeball'`) | `0060.luau` L75–107, L1310 |
| `level` | `int` (`1..100`) | Derived from `experience` via `getLevelFromExperience()` or defaults to `1` (gameplay cap `_f.levelCap = 80`) | `0060.luau` L151–157, `0085.luau` L46 |
| `experience` | `int` (`0..2^21-1`) | Total XP; initialized from `getRequiredExperienceForLevel(level)` if absent | `0060.luau` L158, L1311 |
| `ivs` | `int[6]` (`0..31`) | `{hp, atk, def, spa, spd, spe}`. If `not data.eggGroups` (Undiscovered/Legendaries), 3 distinct random stats are forced to `31` | `0060.luau` L160–173 |
| `evs` | `int[6]` (`0..252`) | `{hp, atk, def, spa, spd, spe}`, sum capped at `510`. `getEVs()` proportionally scales down (`floor(ev * 510 / total)`) if `total > 510`, then clamps `min(252, ev)` | `0060.luau` L174–176, L757–781 |
| `gender` | `'M'\|'F'\|nil` | `gr = data.genderRate or 127`; if `gr < 254 and personality % 256 >= gr` → `'M'`, elseif `gr ~= 255` → `'F'`, else `nil` | `0060.luau` L178–185 |
| `nature` | `int` (`1..25`) | `(math.random(25) + math.floor(tick() * 100)) % 25 + 1` | `0060.luau` L187–189, L992–1021 |
| `stats` | `int[6]` | Cached `{maxhp, atk, def, spa, spd, spe}` computed by `:calculateStats()` | `0060.luau` L191, L898–918 |
| `hp` / `maxhp` | `int` | Current HP (`0..maxhp`), initialized by `:calculateStats()` if nil | `0060.luau` L191, L898–918 |
| `status` | `string?` | Persistent status: `'brn'`, `'frz'`, `'par'`, `'psn'`, `'tox'`, `'slp1'`, `'slp2'`, `'slp3'` | `0060.luau` L1327–1332 |
| `moves` | `table[1..4]` | Each `{id, pp, ppup}`. Deduplicated if passed; otherwise defaulted to latest 4 level-up moves `<= level`. Max PP: `(ppup and basePP > 1) and math.floor(basePP * (1 + 0.2 * ppup)) or basePP` | `0060.luau` L193–234, L965–990 |
| `happiness` | `int` (`0..255`) | Default `data.baseHappiness or 0`. `addHappiness(a, b, c)` picks `a` if `<100`, `b` if `<200`, `c` if `>=200`; `mult = 2` if `pokeball == 20` (`luxuryball`) and gain `> 0` | `0060.luau` L236–238, L1023–1036 |
| `happinessOT` | `int?` (`0..255`) | Serialized in v1+ but explicitly commented `"uh, this was never implemented..."` | `0060.luau` L1315–1318, L1436–1439 |
| `ot` | `int` (33-bit) | Original Trainer `UserId` (`12301` displays as `'Ash'` in `Plugins.Pokemon:getOT`) | `0060.luau` L1347, `0667.luau` L327 |
| `item` | `int\|string?` | Held item number or ID resolved via `getHeldItem()` | `0060.luau` L1038–1055, L1348–1354 |
| `marking` | `bool[5]?` | 5 PC box markings | `0060.luau` L1355–1369 |
| `stamps` | `table[0..3]?` | Poké Ball Seals: up to 3 entries `{sheet (4b), n (5b), color (5b), style (3b)}` | `0060.luau` L1370–1381 |
| `cheatSpeed` | `int?` (`0..1023`) | Developer/special Speed stat override (triggers v5 serialization & bypasses `isIllegal` alert!) | `0060.luau` L385–397, L910, L1289, L1383–1388 |

#### Notable `ServerPokemon` Subsystems (`VERIFIED`)
- **Illegal Pokémon Detection (`0060.luau` L22–48, L385–397)**: `isIllegal()` checks `ServerStorage.Data.IllegalPokemon[self.num]` unless `PlayerData.userId` is in the 23-ID hardcoded developer `whitelist`. If illegal and `not self.cheatSpeed`, sets `PlayerData.hasIllegalPokemon = true` and invokes `_f.DocIllegal`.
- **31 Poké Balls (`Pokemon.balls`, `0060.luau` L75–107 & `0667.luau` L37–70)**:
  `1` `pokeball`, `2` `greatball`, `3` `ultraball`, `4` `masterball`, `5` `colorlessball`, `6` `insectball`, `7` `dreadball`, `8` `dracoball`, `9` `zapball`, `10` `fistball`, `11` `flameball`, `12` `skyball`, `13` `spookyball`, `14` `premierball`, `15` `repeatball`, `16` `meadowball`, `17` `earthball`, `18` `netball`, `19` `diveball`, `20` `luxuryball`, `21` `icicleball`, `22` `quickball`, `23` `duskball`, `24` `cherishball`, `25` `toxicball`, `26` `mindball`, `27` `stoneball`, `28` `steelball`, `29` `splashball`, `30` `pixieball`, `31` `pumpkinball`.
- **Forme Resolution (`getFormeId`, `0060.luau` L412–466 & constructor L244–246)**:
  - **Vivillon (#666)**: uses `self.forme` or `self.ot % 18` (`0` = Meadow/`nil`, `1..17` map to the other 17 regional patterns).
  - **Pumpkaboo/Gourgeist (#710/#711)**: `'s'` → `'small'`, `'L'` → `'large'`, `'S'` → `'super'`.
  - **Flabébé / Floette / Florges (#669–#671)**: `'o'` → `'orange'`, `'y'` → `'yellow'`, `'w'` → `'white'`, `'b'` → `'blue'`, `'e'` → `'eternal'`.
  - **Arceus (#493)**: dynamically maps held `*plate` item to matching type forme (`getFormeId` L450–465).
  - **Meowstic (#678)**: female (`personality % 256 < 127`) loads `'meowsticf'` (`0060.luau` L244–246).
- **Ability Determination (`getAbilityName` L1182–1191, `getAbilityConfig` L1193–1202)**:
  1. If `self.hiddenAbility and data.hiddenAbility`: returns slot 3 (`data.hiddenAbility`).
  2. Else if `#data.abilities == 1`: returns `data.abilities[1]`.
  3. Else: `a = math.floor(self.personality / 65536) % 2`; if `self.swappedAbility` then `a = 1 - a`; returns `data.abilities[a + 1]`.
- **25 Natures (`0060.luau` L992–1021)**: 1-indexed (`1` Hardy .. `25` Quirky). Neutral natures: `1` Hardy, `7` Docile, `13` Serious, `19` Bashful, `25` Quirky. Stat indices: `2`=Atk, `3`=Def, `4`=SpA, `5`=SpD, `6`=Spe (`+10%` / `-10%`).

---

### 1.2 `BattlePokemon` Runtime Model (`VERIFIED`)
**Source**: `ServerScriptService.ServerModules.BattleEngine.BattlePokemon` (`0044.luau`, L1–1338).

- Wraps a serialized battle set (`set`) produced by `ServerPokemon:getBattleData()` (`0060.luau` L1076–1139) for one active/benched combatant in a `BattleSide`.
- **Key Runtime Fields (`0044.luau` L110–280)**: `side`, `battle`, `set`, `template`/`baseTemplate`, `species`, `name`, `fullname` (`"p1: Pikachu"`), `level`, `gender` (`'M'|'F'|''`), `shiny`, `ivs`, `evs`, `baseStats`, `stats` (`{atk,def,spa,spd,spe}`), `hp`, `maxhp`, `status`, `statusData`, `volatiles`, `boosts` (`{atk,def,spa,spd,spe,accuracy,evasion}` clamped `-6..6`), `moves` (string IDs), `moveset` (mutable move objects `{move, id, pp, maxpp, target, disabled, used}`), `baseMoveset`, `ability`/`baseAbility`/`abilityData`, `item`/`itemData`/`lastItem`/`usedItemThisTurn`/`ateBerry`, `position`, `index`, `teamn`, `originalPartyIndex`, `isActive`, `fainted`, `faintQueued`, `trapped`, `maybeTrapped`, `disabled`, `canMegaEvo`, `didMegaEvo`, `participatingFoes`, `illusion`, `transformed`, `types`/`addedType`.
- **Hidden Power Calculation (`0044.luau` L207–218) — BUG VERIFIED**:
  ```lua
  -- Source iterates {'hp','atk','def','spa','spd','spe'} (WRONG ORDER: Gen 3-6 puts 'spe' at bit 3 before spa/spd!)
  hpTypeX = hpTypeX + (iv % 2) * (2 ^ (i - 1))
  self.hpType = hpTypes[math.floor(hpTypeX * 15 / 63)] -- 0-BASED index into 1-based Lua array!
  self.hpPower = 60 -- Gen 6 fixed 60 BP
  ```
  - **Consequences (`VERIFIED`)**: (1) Wrong IV-to-type mapping compared to mainline games; (2) When `math.floor(hpTypeX * 15 / 63) == 0`, `hpTypes[0]` is `nil` (falls back or errors); (3) Index `16` (`Dark`) is completely unreachable (`max = 15`).
- **In-Battle Stat Boosts (`calculateStat` L401–435, `getStat` L437–468)**:
  - Boost table: `boostTable = {1.5, 2, 2.5, 3, 3.5, 4}` for stages `1..6`.
  - Positive boost: `stat = math.floor(stat * boostTable[boost])`.
  - Negative boost: `stat = math.floor(stat / boostTable[-boost])`.
  - `getStat(statName, unboosted, unmodified)` runs `'Modify' .. StatName` event unless `unmodified` is true (e.g., Paralysis `0.25x` Spe, Choice Scarf `1.5x` Spe, Huge Power `2x` Atk).
- **Fainting Happiness Penalty (`BattlePokemon:faint`, `0044.luau` L830–835)**: In `BATTLE_TYPE_WILD` (`0`) or `BATTLE_TYPE_NPC` (`1`), fainting deducts `playerPokemon:addHappiness(-1)`.
- **Forme Change (`BattlePokemon:formeChange`, `0044.luau` L744–770)**: Replaces `template`, recalculates non-HP stats (`atk,def,spa,spd,spe`) using `template.baseStats`, updates `types` and `weightkg`, preserves HP/maxhp (except permanent Mega overrides stored for Summary screen in `BattleEngine.Extension:runMegaEvo` L743–747).

---

### 1.3 `Plugins.Pokemon` Client Mirror (`VERIFIED`)
**Source**: `ServerStorage.Plugins.Pokemon` (`0667.luau`, L1–487).

- Client-side helper module mirroring `balls` (L37–70), `getIcon` (sprite-sheet coordinates for party/PC/summary icons, L154–215), `getOT(ot)` (L322–340: maps `12301` → `'Ash'`, caches `Players:GetNameFromUserIdAsync`), and post-level/stone evolution processing (`processMovesAndEvolution`, L450–484).
- **Inkay Orientation Check (`0667.luau` L458–476)**: When `evo.flip` is true, compares initial device gravity vector `evo.orientation0` (captured via `UserInputService:GetDeviceGravity()` on `-lvlup [sample]` or Rare Candy use) against current `orientation1` on the XZ/horizontal-projected vector; requires `dot(u0, u1) < -0.866` (`> 150°` upside-down rotation, `math.cos(math.rad(150)) ≈ -0.866`) before permitting Inkay → Malamar evolution!

---

### 1.4 Bit-Level Serialization & Deserialization Layout (`VERIFIED`)
**Source**: `ServerScriptService.ServerModules.ServerPokemon:serialize` (`0060.luau` L1287–1390) & `:deserialize` (`0060.luau` L1392–1508). Encoded via `BitBuffer:ToBase64()` / `:FromBase64(str)`.

| Order | Field | Bits | Version / Condition | Notes & Edge Cases |
| :---: | :--- | :---: | :--- | :--- |
| 1 | `version` | `6` | Always | Writes `5` if `self.cheatSpeed` else `4` |
| 2 | `inPC` | `1` | Always | `true` omits live `hp`, `status`, and per-move current `pp` |
| 3 | `num` | `10` | Always | National Dex # (`0..1023`) |
| 4 | `isEgg` | `1` | Always | Boolean flag |
| 4a | `fossilEgg` | `1` | `isEgg` & `v >= 3` | Distinguishes unrevived fossil egg |
| 4b | `eggCycles` | `7` (`6` if `v < 3`) | `isEgg` | Clamped `0..127` |
| 5 | `shiny` | `1` | Always | Boolean |
| 6 | `untradable` | `1` | `v >= 2` | On deserialize, forced `false` for Eevee + 8 Eeveelutions (`133,134,135,136,196,197,470,471,700`, L1411–1415) |
| 7 | `hiddenAbility` | `1` | Always | Boolean |
| 8 | `swappedAbility` | `1` | Always | Boolean |
| 9 | `hasNickname` | `1` | Always | If true, followed by variable-length `WriteString(nickname)`; async re-filtered on deserialize (L1423–1426) |
| 10 | `hasForme` | `1` | Always | If true, followed by `WriteString(forme)` |
| 11 | `pokeball` | `5` | Always | `1..31` (default `1`) |
| 12 | `experience` | `21` | Always | Unsigned `0..2,097,151` (covers max Slow/Fluctuating Lv100 XP `1,640,000`) |
| 13 | `personality` | `32` | Always | 32-bit PID |
| 14 | `nature` | `5` | Always | `1..25` |
| 15 | `happiness` | `8` | Always | Clamped `0..255` |
| 16 | `hasHappinessOT` | `1` (+ `8`) | `v >= 1` | Unused feature (serialized/read if present, never set) |
| 17 | `ivs[1..6]` & `evs[1..6]` | `6 × (5 + 8) = 78` | Always | Interleaved per stat: `iv` (5b, `0..31`) then `ev` (8b, `0..252`) |
| 18 | `hp` | `10` | `not inPC` | `0..1023` |
| 19 | `status` | `3` | `not inPC` | `0`=none, `1`=brn, `2`=frz, `3`=par, `4`=psn/tox (both deserialize to `'psn'`), `5`=slp1, `6`=slp2, `7`=slp3 |
| 20 | `moves[1..4]` | Loop up to 4 | Always | `hasMove`(1b; breaks on `false`) → `moveNum`(10b) → `ppup`(2b) → if `not inPC`: `pp`(6b). **BUG (L1344)**: 6-bit max is `63`, overflowing 40-PP moves with 3 PP Ups (`64` PP)! |
| 21 | `ot` | `33` | Always | `UserId` (`0..8.58B`). If `ot == 0` and `PlayerData.userId > 0`, posts Discord alert to `'ServerPokemon'` and overwrites `ot = PlayerData.userId` (L1468–1474) |
| 22 | `hasItem` (+ `itemNum`) | `1` (+ `10`) | Always | `0` ignored on deserialize |
| 23 | `hasMarking` (+ `5×1b`) | `1` (+ `5`) | Always | 5 boolean markings |
| 24 | `stamps` | `2` + `n × 17` | `v >= 4` | `nStamps` (2b, `0..3`), each: `sheet`(4b), `n`(5b), `color`(5b), `style`(3b) |
| 25 | `hasCheatSpeed` (+ `val`) | `1` (+ `10`) | `v >= 5` | Clamped `0..1023` |

---

### 1.5 Exact Stat Calculation Formula (`VERIFIED`)
**Sources**: `ServerPokemon:calculateStats` (`0060.luau` L898–918), `ServerPokemon:getStats` (`0060.luau` L920–935), `BattlePokemon` constructor (`0044.luau` L221–237), `BattlePokemon:recalculateStats` (`0044.luau` L307–332).

Let $BS_i$ = species base stat (`1`=HP, `2`=Atk, `3`=Def, `4`=SpA, `5`=SpD, `6`=Spe), $IV_i \in [0, 31]$, $EV_i \in [0, 252]$ ($\sum EV_i \le 510$), $L \in [1, 100]$.

- **HP ($i = 1$)**:
  - **Shedinja special case**: If $BS_1 = 1$, then $\text{MaxHP} = 1$ (`0060.luau` L916, `0044.luau` L236, L317).
  - **Standard**:
    $$\text{MaxHP} = \left\lfloor \frac{\left\lfloor 2 \cdot BS_1 + IV_1 + \lfloor EV_1 / 4 \rfloor + 100 \right\rfloor \cdot L}{100} + 10 \right\rfloor$$
  - **Source Bug in `ServerPokemon:calculateStats(withBaseStats)` (`0060.luau` L915–916)**: Uses `data.baseStats[1]` inside the HP formula instead of the override `bs[1]`, while checking `bs[1] == 1` for Shedinja. (In practice, Mega/Forme changes rarely alter HP, masking this bug.)
- **Non-HP Stats ($i \in \{2,3,4,5,6\}$)**:
  $$\text{raw}_i = \left\lfloor \frac{\left\lfloor 2 \cdot BS_i + IV_i + \lfloor EV_i / 4 \rfloor \right\rfloor \cdot L}{100} + 5 \right\rfloor$$
  $$\text{Stat}_i = \left\lfloor \text{raw}_i \times N_i \right\rfloor, \quad N_i = \begin{cases} 1.1 & \text{if Nature boosts } i \\ 0.9 & \text{if Nature lowers } i \\ 1.0 & \text{otherwise} \end{cases}$$
- **Developer Override (`0060.luau` L910, `0044.luau` L230)**: If `self.cheatSpeed` is set, `Spe = self.cheatSpeed` (bypasses formula).
- **Mega / In-Battle Forme Changes (`0044.luau` L748–760, `0042.luau` L720, L747)**: `formeChange` recalculates `atk, def, spa, spd, spe` with the new template's `baseStats`; `maxhp` is not altered. Summary display receives `baseStatOverride = template.baseStats` (`0042.luau` L747).

---

### 1.6 Exact Shiny Rate Formula (`VERIFIED`)
**Source**: `ServerPokemon:new` (`0060.luau` L132–149).

When `self.shiny == nil` and `self.shinyChance` is a number $> 0$:
1. `sc = self.shinyChance`
2. If `PlayerData:ownsGamePass('ShinyCharm', true)` → `sc = math.floor(sc / 2)` (L137–139).
3. If `PlayerData:ROPowers_getPowerLevel(5) >= 1` (RO-Power #5 = Shiny Power, note any level `>= 1` uses the same `/16` divisor!) → `sc = math.floor(sc / 16)` (L140–142).
4. Shiny condition (L146):
   $$\text{isShiny} \iff \big(\text{PlayerData:random}(sc) - 1\big) = \big(\text{PlayerData.userId} \bmod sc\big)$$
   Because `PlayerData:random(sc)` returns a uniform integer in $[1, sc]$ (`0061.luau` L232), the exact probability is $1 / sc$.

| Encounter / Source | Base `shinyChance` | + Shiny Charm | + RO-Power 5 | + Both | Exact Citation |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Standard Wild Encounter | `4096` (1/4096) | `2048` (1/2048) | `256` (1/256) | `128` (1/128) | `0041.luau` L371 |
| Fishing Streak ($k = \text{fishingStreak}$) | $\lfloor 4096 \cdot \max(0.025, \cos(\frac{\min(k,100)}{100}\frac{\pi}{2})) \rfloor$ (`4096` → `102` at $k \ge 100$) | `floor(sc/2)` (`51` at $k=100$) | `floor(sc/16)` (`6` at $k=100$) | `floor(floor(sc/2)/16)` (`3` at $k=100$) | `0041.luau` L416–419 (resets streak to `0` when shiny spawns, L448–450) |
| Eggs / Daycare Breeding | `20000` (1/20000) | `10000` | `1250` | `625` | `0061.luau` L2574 (**No Masuda Method implemented**) |
| Fossil Revival | `20000` | `10000` | `1250` | `625` | `0061.luau` L2871 |
| Honey Tree (`slatherHoney`) | `20000` | `10000` | `1250` | `625` | `0061.luau` L3208 |
| Story Absol / Purchased Starters / `/skip` Mudkip | `20000` | `10000` | `1250` | `625` | `0061.luau` L688, L760; `0085.luau` L179 |
| Purchased Ash-Greninja | `10000` | `5000` | `625` | `312` | `0061.luau` L810 |
| Shiny-Locked Wild (`foe[6] == false`) | `nil` (0%) | 0% | 0% | 0% | `0041.luau` L420–422 |

---

### 1.7 Exact Experience, Level-Up & EV Yield Formulas (`VERIFIED`)

#### A. Six Growth Rate Curves (`ServerPokemon:getRequiredExperienceForLevel`, `0060.luau` L1213–1241)
For $L = 1$, returns `0`. For $L \ge 2$ (using `expRate = data.expRate or 2`):
- **0 (Erratic)**:
  - $L < 50$: $\lfloor L^3 (100 - L) / 50 \rfloor$
  - $50 \le L < 68$: $\lfloor L^3 (150 - L) / 100 \rfloor$
  - $68 \le L < 98$: $\lfloor L^3 \lfloor (1911 - 10L) / 3 \rfloor / 500 \rfloor$
  - $L \ge 98$: $\lfloor L^3 (160 - L) / 100 \rfloor$
- **1 (Fast)**: $\lfloor 4 L^3 / 5 \rfloor$
- **2 (Medium Fast, default)**: $L^3$
- **3 (Medium Slow)**: $\lfloor \frac{6}{5} L^3 - 15 L^2 + 100 L - 140 \rfloor$
- **4 (Slow)**: $\lfloor 5 L^3 / 4 \rfloor$
- **5 (Fluctuating)**:
  - $L < 15$: $\lfloor L^3 (\lfloor (L + 1)/3 \rfloor + 24) / 50 \rfloor$
  - $15 \le L < 36$: $\lfloor L^3 (L + 14) / 50 \rfloor$
  - $L \ge 36$: $\lfloor L^3 (\lfloor L / 2 \rfloor + 32) / 50 \rfloor$

`getLevelFromExperience()` (`0060.luau` L1243–1265) binary-searches `[1, 100]` against these curves.

#### B. Battle EXP Gain Formula (`BattleEngine:queueExp` L3919–3959, `awardQueuedExp` L3960–4072)
Triggered when a Side 2 Pokémon faints (`BattlePokemon:faint`) or is captured (`Battle:tryCapture` L4412–4413), provided `self.yieldExp` is true (Wild & NPC battles only).
$$\text{EXP} = \left\lfloor \frac{a \cdot t \cdot b \cdot e \cdot L \cdot p \cdot f \cdot v}{7 \cdot s} \right\rfloor$$

| Variable | Meaning | Exact Value in Source | Citation |
| :---: | :--- | :--- | :--- |
| $a$ | Trainer battle multiplier | `1.5` if `self.isTrainer`, else `1` | `0041.luau` L3922 |
| $t$ | Traded / Foreign OT bonus | `1.5` if `pokemon.isNotOT` (`ot ~= PlayerData.userId`), else `1` | `0041.luau` L3928 |
| $b$ | Foe base EXP yield | `_f.Database.Experience[template.num]` via `getExpYield` | `0041.luau` L3923 |
| $e$ | Lucky Egg bonus | `1.5` if held item is `'luckyegg'`, else `1` | `0041.luau` L3930 |
| $L$ | Foe's level | `faintedPokemon.level` | `0041.luau` L3924 |
| $p$ | RO-Power #1 (EXP Power) | `1 + PlayerData:ROPowers_getPowerLevel(1) / 2` (`1.0`, `1.5`, `2.0`, `2.5`) | `0041.luau` L275, L3925 |
| $f, v$ | Affection / Evolution-ready bonus | Hardcoded `1`, `1` (`not implemented`) | `0041.luau` L3931–3932 |
| $s$ | Share divisor (Gen 6 non-split) | `1` for **every** participating Pokémon (not divided by participant count); `2` for non-participating party members if `self.expShare` is active (verified via pouch 5 `'expshare'`, L255–264) | `0041.luau` L3948–3958 |

- **Level Cap (`0041.luau` L3966–3972, `0085.luau` L46)**: Clamped at `playerPokemon:getRequiredExperienceForLevel(_f.levelCap)` where `_f.levelCap = 80`.
- **Level-Up Side Effects (`0041.luau` L3992–4012)**: For each level gained: `addHappiness(5, 4, 3)`, recalculates stats preserving `hpMissing = maxhp - hp`, emits `-lvlup` (with `[sample]` tag for Inkay #686), checks learnset.
- **BUG VERIFIED — Skipped Level-Up Moves (`0041.luau` L3986–4004)**: Line 3987 searches `if lum[1] >= levelStart then nextLevelUpMove = i; break end`. Because the loop runs `for level = levelStart+1, levelEnd`, if the species has a learnset entry at `levelStart`, `levelUpMoves[nextLevelUpMove][1]` equals `levelStart` and never matches `level`, freezing `nextLevelUpMove` and skipping all moves learned during that level-up.

#### C. Battle EV Yield Formula (`0041.luau` L3926, L3936–3943, L4031–4046)
Awarded to **both** participating Pokémon and Exp. Share non-participating healthy non-egg party members:
$$\Delta EV_i = \big((bEV_i + P_i) \times M \times K\big) \times R_4$$
- $bEV_i$: species base EV yield (`evs[i] or 0`).
- $P_i$: `+4` if holding matching Power item (`powerweight` HP, `powerbracer` Atk, `powerbelt` Def, `powerlens` SpA, `powerband` SpD, `poweranklet` Spe), else `0`.
- $M$: `2` if holding `'machobrace'`, else `1`.
- $K$: `2` if `pokemon.pokerus`, else `1`.
- $R_4$: `1 + PlayerData:ROPowers_getPowerLevel(4)` (RO-Power #4 = EV Power).
- **Shedinja Guard (`0041.luau` L4042)**: `if i == 1 and pokemon.set.id == 'shedinja' then gain = 0 end`.
- Clamped per-stat `<= 252` and total `<= 510` (`math.min(252, e + gain, e + 510 - total)`).

---

### 1.8 Exact Evolution System (`VERIFIED`)
**Sources**: `ServerPokemon:getEligibleEvolution` (`0060.luau` L598–712), `:generateEvolutionDecision` (`0060.luau` L557–596), `:evolve` (`0060.luau` L714–753), `ServerStorage.Data.Evolution` (`0104.luau` L1–393), `UsableItemsServer` (`0472.luau` L428–461), `PlayerDataService:performTrade` (`0061.luau` L2771), `BattleEngine:win` (`0041.luau` L1692–1704).

#### Triggers & Guards
- **Trigger `1` (Level-Up)**: Checked post-battle in `BattleEngine:win` (for every `self.leveledUpPokemon`) and immediately in `UsableItemsServer.rarecandy.onUse`. Cancellable by player (`cannotCancel = nil`).
- **Trigger `2` (Trade)**: Checked in `PlayerDataService:performTrade` (`0061.luau` L2771).
- **Trigger `3` (Use Item)**: Checked in `UsableItemsServer` for 10 stones (`sunstone`=80, `moonstone`=81, `firestone`=82, `thunderstone`=83, `waterstone`=84, `leafstone`=85, `shinystone`=107, `duskstone`=108, `dawnstone`=109, `icestone`=665). Sets `evoData.cannotCancel = true` (`0472.luau` L452).
- **Trigger `4` (Shedinja)**: Handled explicitly inside `ServerPokemon:evolve` (`0060.luau` L738–752): when evolving into Ninjask (`#291`), if `#PlayerData.party < 6` and player has at least 1 `'pokeball'` (consumed), spawns a Shedinja matching Ninjask's `level`, `shiny`, `ivs`, non-HP `evs` (`evs[1] = 0`), `personality`, `experience`, `ot`, `moves`, and `nature`.
- **Hard-Blocked Non-Evolving Formes (`0060.luau` L602–604)**: Eternal Floette (`670, 'e'`), Rainbow Bidoof (`399, 'rainbow'`), Heart Pikachu (`25, 'heart'`).
- **Everstone (`0060.luau` L605)**: Blocks triggers `1` and `2` when holding `'everstone'`.

#### Evolution Condition Matrix (`0060.luau` L610–711 vs `Data.Evolution` `0104.luau`)
| Condition Key | Status | Exact Implementation in `ServerPokemon:getEligibleEvolution` |
| :--- | :---: | :--- |
| `minimum_level` | `VERIFIED` | Requires `self.level >= evo.minimum_level` (L620) |
| `gender_id` | `VERIFIED` | `1` requires `gender == 'F'`; `2` requires `gender == 'M'` (L621–623) |
| `location_id == 8` | `VERIFIED` | Moss Rock (Leafeon): `PlayerData.currentChunk == 'chunk12'` and 2D XZ distance `< 15` studs from `Vector3.new(-628, 0, -276)` (L626–631) |
| `location_id == 10` | `VERIFIED` | Magnetic Field (Magneton/Nosepass): `PlayerData.currentChunk == 'chunk3'` (L632) |
| `location_id == 48` & `375,379,380,629,640,650` | **UNIMPLEMENTED / BROKEN** | Glaceon (Ice Rock `48`) & Gen 6/7 location IDs fall into `else break end` and **always fail** (L633–634) |
| `held_item_id` | `VERIFIED` | Requires `self:getHeldItem().num == evo.held_item_id`; marks `consumeItem = true` (consumed in `:evolve` L735–736) |
| `time_of_day` | `VERIFIED` | Uses `_f.isDay()` (`0085.luau`: day is `06:30 < clockTime < 17:50`, L642–644) |
| `known_move_id` | `VERIFIED` | Checks any slot in `self:getMoves()` matches `move.num` (L645–653) |
| `known_move_type_id` | `VERIFIED` | Only checks `== 18` (`'Fairy'`) for Sylveon (L654–661) |
| `minimum_happiness` | `VERIFIED` | Requires `self.happiness >= evo.minimum_happiness` (e.g., `220`) (L662) |
| `minimum_beauty` | **DISABLED** | Always breaks; comment notes Prism Scale trade replaces Beauty for Feebas (L663) |
| `minimum_affection` | `VERIFIED` (Custom PBB) | Reworked: requires holding `'affectionribbon'` and sets `consumeItem = true` (L664–667) |
| `relative_physical_stats` | `VERIFIED` | Tyrogue: compares `clamp(stats[2] - stats[3], -1, 1) == evo.relative_physical_stats` (L668–672) |
| `party_species_id` | **UNIMPLEMENTED / BROKEN** | Commented out (`-- Mantyke -> Mantine`); always breaks (L673–677) |
| `party_type_id` | `VERIFIED` | Only checks `== 17` (`'Dark'`) in another non-egg party member for Pancham → Pangoro (L678–690) |
| `trade_species_id` | **UNIMPLEMENTED / BROKEN** | Karrablast/Shelmet always breaks (L691) |
| `needs_overworld_rain` | **UNIMPLEMENTED / BROKEN** | Sliggoo → Goodra always breaks (L692) |
| `turn_upside_down` | `VERIFIED` (Client-driven) | Server check commented out (L693–703); `generateEvolutionDecision` sets `flip = true` when `self.num == 686` (L594), and client enforces `>150°` gravity flip in `Plugins.Pokemon` (`0667.luau` L458–476) |
| Wurmple split | `VERIFIED` | `math.floor(self.personality / 65536) % 10 < 5` → `#266` Silcoon; `>= 5` → `#268` Cascoon (L705–706) |

#### Special In-Battle Formes (`VERIFIED`)
- **Mega Evolution (`BattleEngine.Extension:canMegaEvo` L688–708, `runMegaEvo` L709–759)**:
  - Requires `megaAdornment` (verified via `'megakeystone'` in pouch 5 in `BattleEngine` L3629 / `TwoPlayerSide` L41).
  - Limit 1 Mega Evolution per `teamn` per battle (`ally.canMegaEvo = false`, L752–757).
  - Supports **Rayquaza** via `altForme.requiredMove` (`'Dragon Ascent'`, L694–697) and custom **Halloween Mega Gengar** (`item.id == 'gengariteh'` requires `pokemon.set.forme == 'hallow'` AND `pokemon.shiny == true`, L703–706).
  - Blocked if user is currently executing Sky Drop (L714–718).
  - Uses 49 species color palettes (`MegaColors`, `0042.luau` L20–70, `{normalColors, shinyColors}` converted to `BrickColor.Number`).
- **Primal Reversion (`BattleData.Items`: `blueorb` `0103.luau` L744–764, `redorb` L2651–2671)**:
  - Triggers on `onSwitchInPriority = -6` for Kyogre / Groudon, calls `formeChange('Kyogre-Primal' / 'Groudon-Primal')`, sets `baseTemplate`, sets permanent ability (`Primordial Sea` / `Desolate Land`), emits `detailschange` and message.
  - **Client Gap (`0662.luau` L2124–2129)**: Generic non-Mega `detailschange` sprite swap is commented out (`-- todo`) on the client (only `[forMega]` and `Greninja-Ash` update the sprite!).
- **Battle Bond / Ash-Greninja (`BattleData.Abilities` `0098.luau` L18–48, `Plugins.Battle.Actions` `0662.luau` L1687–1690, L2118–2123)**:
  - `onSourceFaint`: if attacker is `Greninja`, `forme == 'BB'`, alive, and not yet transformed, calls `formeChange('Greninja-Ash')` and boosts `Water Shuriken` (`multihit = 3` in `onModifyMove`). Client intercepts `Greninja-Ash` in `detailschange` and plays Mega Evolution animation with Cyan/Bright blue/Deep blue (`0662.luau` L2118–2123).
- **Z-Moves (`BattleEngine.Extension` `0042.luau` L773–836)**: **STUB / NOT WIRED**. Contains `-- coming soon` functions (`zMoveTable`, `getZMove`, `canZMove`, `runZMove`), but `zMove` parameter is commented out in `runMove` (`0042.luau` L97), never invoked from `BattleSide`/`BattleEngine`, and `calcRecoilDamage` (L775) has a 0-indexed JS-port bug (`move.recoil[0]`).

---

### 1.9 Breeding, Daycare & Egg Hatching (`VERIFIED` via `PlayerDataService` cross-ref)
**Source**: `ServerScriptService.ServerModules.PlayerDataService` (`0061.luau` L853–891, L1445–1486, L2341–2685).

- **Compatibility & Egg Generation Chance (`getBreedChance`, `0061.luau` L2342–2377)**:
  - Ineligible (returns `0`): Undiscovered (`not eggGroups`), Eternal Floette (`670, 'e'`), 2 Dittos, same-gender non-Ditto, genderless without Ditto, disjoint egg groups.
  - Eligible `%` roll per completed egg cycle (`Daycare_tryBreed` rolls `random(100) <= chance`):
    - Same species, different OT: **70%** (**88%** w/ Oval Charm).
    - Same species, same OT **or** different species, different OT: **50%** (**80%** w/ Oval Charm).
    - Different species, same OT: **20%** (**40%** w/ Oval Charm).
- **Offspring Generation (`breed`, `0061.luau` L2379–2585)**:
  - Species: base species of mother (or non-Ditto parent); 50/50 split for Nidoran♀/♂ and Volbeat/Illumise; Manaphy breeds Phione; 9 baby Pokémon require mother holding specific Incense (L2405–2425). Pumpkaboo/Flabébé roll weighted random formes; Alolan formes inherited from mother.
  - Move inheritance priority (deduplicated, truncated to last 4): Volt Tackle (Pichu + Light Ball) → egg moves from **both** parents → shared level-up moves → species Lv1 moves.
  - IV inheritance: `3` random stats inherited from random parent (`5` if either parent holds **Destiny Knot**); `1` guaranteed stat if holding a **Power Item** (random parent if both hold one).
  - Nature inheritance: `100%` from **Everstone** holder (50/50 if both hold Everstone).
  - Ability inheritance: Hidden Ability roll is `1/512` (`1/256` with **Ability Charm**) via `random2(...) == 69` (**NOTE**: standard Gen 6 60% mother HA inheritance is commented out at L2561!); otherwise `80%` chance to inherit mother's normal ability slot (when non-Ditto).
  - Poké Ball inheritance: Mother's ball if non-Ditto and not Master Ball (`4`) or Cherish Ball (`24`), else Poké Ball (`1`).
  - Shiny chance: `shinyChance = 20000` (L2574; no Masuda Method).
  - Egg cycles: `math.ceil(eggCycles * 0.85)` if player owns Oval Charm.
- **Step Cycle & Egg Hatching (`completedEggCycle` L853–891, `checkForHatchables` L1445–1486)**:
  - Client fires `PDS:completedEggCycle` every 256 steps.
  - **Anti-speedhack gate (L857–864)**: silently rejects if elapsed time since previous cycle `< maxStepTime`: `30s` on foot, `20s` on Basic Hoverboard, `15s` on Deluxe Hoverboard.
  - Cycle decrement: `reduceBy = (hasFlameBodyOrMagmaArmor ? 2 : 1) * (1 + ROPowers_getPowerLevel(2))`.
  - Decrements `p.eggCycles` for all non-fossil eggs; adds `+2/+2/+1` walking happiness to non-egg party members; adds **+256 EXP** to each Pokémon deposited in Daycare (L888–890).
  - When `p.eggCycles <= 0`, creates a `hatch` decision (one at a time) and sends `'hatch'` to client; completion marks Dex owned, clears `p.egg`, sets `p.ot = userId`, applies nickname.
- **Daycare Withdrawal Cost (`takeDCPokemon`, `0061.luau` L2675)**: `100 + 100 * levelGrowth` Pokédollars; force-learns missed level-up moves (`ServerPokemon:forceLearnLevelUpMoves`, `0060.luau` L872–896).

---

## 2. Server Battle Engine Architecture

### 2.1 Origin & Lua-Showdown Runtime Adaptation (`VERIFIED`)
**Sources**: `BattleEngine` (`0041.luau`), `BattleEngine.Extension` (`0042.luau`), `BattleEngine.Data` (`0043.luau`), `BattleEngine.Notes` (`0046.luau`), `BattleUtilities` (`0471.luau`).

- **Showdown Port**: Ported from Pokémon Showdown JS (`battle-engine.js`, Gen 6 ruleset) into Luau. `BattleEngine.Data` (`0043.luau`, 581L) serves as the `Tools` / data-lookup layer (`getTemplate`, `getMove`, `getAbility`, `getItem`, `getEffect`, `getType`, `getImmunity`, `getEffectiveness`, `getCategory`, `getExpYield`) with local caching and fallback merging from `ServerStorage.BattleData.*` and `_f.Database`.
- **JS `this` Emulation (`0041.luau` L521–536)**: `Battle:call(fn, ...)` and `Battle:callAs(obj, fn, ...)` mutate `getfenv(fn)['self'] = self` (or `obj`) before invoking callbacks, then restore the previous `self` afterward! This allows Showdown-style handlers written as `function(target, source, effect)` to read `self` as the `Battle` instance without explicit parameter passing.
- **JS Semantics Shims (`BattleUtilities`, `0471.luau` L3–35)**: Defines sentinel tables `null` and `undefined` (locked metatables that throw on index/assignment) and `Not(v)` (`v == null or v == undefined or v == '' or v == 0 or not v`) to mimic JS falsiness in Lua.
- **Developer Flow Notes (`0046.luau` L1–23)**: Documents the input flow (`request` → client `choice` → `BattleEngine:choose` → `parseChoice` → when both sides ready, `commitDecisions` → `side:resolveDecision` → `BattleEngine:go`) and explains `maybeTrapped` (hidden trapping ability detection until switch attempt).

---

### 2.2 Battle Types, Game Types & Side Architecture (`VERIFIED`)
**Sources**: `BattleEngine` (`0041.luau` L36–41, L200–580, L4850–4968), `BattleSide` (`0045.luau`), `TwoPlayerSide` (`0047.luau`).

- **Battle Type Enum (`0041.luau` L36–39)**:
  - `0` = `BATTLE_TYPE_WILD` (yields EXP/EVs, capturable, allows bag items & fleeing, no prize money).
  - `1` = `BATTLE_TYPE_NPC` (singles, doubles, gym/boss, or tag-team with NPC partner via `TwoPlayerSide`; yields EXP/EVs & prize money; not capturable; no fleeing).
  - `2` = `BATTLE_TYPE_PVP` (ranked/unranked Colosseum; no EXP/EVs; Level 50 flat scaling option; Team Preview; optional ELO & BP rewards; spectatable).
  - `3` = `BATTLE_TYPE_2V2` (4 players across two `TwoPlayerSide`s, 3 Pokémon per player in Team Preview, doubles format; **spectating temporarily disabled**, `0041.luau` L4884).
- **Game Types (`0041.luau` L306–315)**: `'singles'` (1 active/side), `'doubles'` (2 active/side), plus partial Showdown stubs for `'triples'` and `'rotation'`.
- **NPC Tag-Team Partners (`0041.luau` L505–545)**:
  - `jakeChunk11` (uses `TwoPlayerSide`): selects starter counter based on player's `starterType`, **BUG (L512)**: hardcoded `['Fire']` instead of reading `starterType`, so Jake's team always defaults to the Fire-counter (Vaporeon) branch!
  - `tessChunk23`: fixed 3-Pokémon partner team.
- **NPC Trainer AI (`BattleSide:AIChooseMove`, `0045.luau` L270–430) — CRITICAL BUGS VERIFIED**:
  - Evaluates damaging moves via `battle:getDamage`, status moves (`spore`, `thunderwave`, `willowisp`, `toxic`, etc.), and healing moves (`recover`, `roost`, etc.).
  - **Bug 1 (L314)**: `spore` sets `chance = 0` (overwriting the `chance` table with a number!), crashing subsequent `chance[i]` indexing.
  - **Bug 2 (L336)**: Accuracy weighting multiplies by `100 / accuracy` instead of `accuracy / 100` (preferring inaccurate moves!).
  - **Bug 3 (L381–383)**: Shadows `local maxDamage, minDamage` inside an inner block, leaving outer `maxDamage`/`minDamage` as `nil` and causing an arithmetic error on comparison.
  - Because `AIChooseMove` is wrapped in `pcall` (or falls back when nil), **most NPC trainer turns silently fall back to picking a random legal move**.

---

### 2.3 Turn Resolution & Event Priority Pipeline (`VERIFIED`)
**Sources**: `BattleEngine` (`0041.luau` L745–797, L883–941, L1046–1173, L2315–2345, L2696–2950, L3879–3895), `BattleEngine.Extension` (`0042.luau` L97–687).

#### A. Action Queue Priority (`resolvePriority`, `0041.luau` L2696–2748)
| Choice / Action | Priority | Notes |
| :--- | :---: | :--- |
| `forceSwitchFirst` | `9999` | Emergency forced switch |
| `useitem` | `999 - side.n` | `998` for Player (p1), `997` for Opponent (p2) |
| `team` / `pass` | `102` | Team Preview order commit |
| `start` / `instaswitch` | `101` | Battle start / instant switch-in |
| `beforeTurn` | `100` | Pre-turn phase |
| `beforeTurnMove` | `99` | Focus Punch charge, Beak Blast, etc. |
| `runSwitch` | `7.1` | Switch-in execution (`onSwitchIn`) |
| `switch` | `7` | Pursuit triggers before switch completion |
| `megaEvo` | `6.9` | Resolves after switches, before moves (speed computed pre-Mega in Gen 6!) |
| `move` | `move.priority` (`-7..+5`) | Modified by `ModifyPriority` event (Prankster, Gale Wings, Quick Claw/Custap Berry `+0.1`) |
| `residual` | `-100` | End-of-turn weather, terrain, status damage, Leftovers, Leech Seed, Perish Song, Trick Room decay |

#### B. Priority Sorting & Speed Ties (`comparePriority` L745–775, `sortByPriority` L777–797)
Actions sort by:
1. `order` ascending (`false` treated as `0`)
2. `priority` descending
3. `speed` descending (inverted during **Trick Room** via `onModifySpe` / `getActionSpeed`)
4. `subOrder` ascending
5. **Speed tie-breaker**: Random `50/50` coin flip **cached per pair of action tables** (`tieCache[a][b]`) during a single sort pass so Lua's `table.sort` strict weak ordering invariant cannot crash.

#### C. Event Dispatch & Fixed-Point Math (`singleEvent` L883–941, `runEvent` L1046–1173, `modify` L2315–2345)
- **Recursion Guard**: `eventDepth >= 8` aborts with stack overflow error (`0041.luau` L1048).
- **Suppression**: `runEvent` collects handlers from active Pokémon (ability, item, status, volatiles), side conditions (Reflect, Light Screen, Tailwind, Spikes, Stealth Rock, Toxic Spikes, Sticky Web), weather, and pseudo-weather (Trick Room, Gravity, Magic Room, Wonder Room). Suppresses abilities under **Mold Breaker / Teravolt / Turboblaze** (explicit ability suppression list, L1087–1117) or **Gastro Acid**; suppresses items under **Klutz / Embargo / Magic Room**; suppresses weather under **Air Lock / Cloud Nine**.
- **Gen 5/6 Fixed-Point Chaining (`0041.luau` L2315–2345)**:
  - `chainModify(num, den)`:
    $$M_{\text{prev}} = \lfloor \text{mod} \cdot 4096 \rfloor, \quad M_{\text{next}} = \lfloor \text{num} \cdot 4096 / \text{den} \rfloor \text{ (or } \lceil \cdot \rceil \text{ if } \text{ceilModifier)}$$
    $$\text{mod}' = \frac{\text{rshift}(M_{\text{prev}} \cdot M_{\text{next}} + 2048,\; 12)}{4096}$$
  - `modify(val, num, den)` (**pokeRound half-down**):
    $$\text{modify}(v, n, d) = \left\lfloor \frac{v \cdot \lfloor n \cdot 4096 / d \rfloor + 2047}{4096} \right\rfloor$$

#### D. Escape / Fleeing (`BattleEngine:tryRun`, `0041.luau` L3879–3895)
- Returns `false` if `battleType ~= BATTLE_TYPE_WILD`.
- Otherwise runs `residualEvent('BattleEnd')`, `applyPostBattleUpdates()`, and **unconditionally returns `true`**.
- The Gen 3/4 escape formula (`F = A * 128 / B + 30 * C`, commented out at L3884–3894) is disabled (and even contained a bug querying `'spd'` instead of `'spe'`).

---

### 2.4 Exact Damage Formula (`VERIFIED`)
**Source**: `BattleEngine:getDamage` (`0041.luau` L2352–2534).

Executed in **strict sequential order** with exact intermediate truncation/pokeRound:
1. **Immunity & Fixed-Damage Short-Circuits (L2364–2382)**:
   - Type/ability immunity (`target:runImmunity(move.type)`) → returns `false`.
   - `move.ohko` → returns `target.maxhp`.
   - `move.damageCallback` → invokes callback.
   - `move.damage == 'level'` → returns `pokemon.level` (Seismic Toss / Night Shade).
   - Fixed `move.damage` → returns `move.damage` (Dragon Rage / Sonic Boom).
2. **Initial Base Power (L2394–2403)**: Computes `basePowerCallback` if present; returns `undefined` if `0`; clamps $\ge 1$.
3. **Critical Hit Roll (L2405–2416)** *(runs **before** `BasePower` event)*:
   - `critRatio = clampIntRange(move.critRatio, 0, 4)` (1-indexed table `critMult = {16, 8, 2, 1}`):
     - Ratio `1` (normal): $1/16$ (`6.25%`)
     - Ratio `2` (+1 stage): $1/8$ (`12.5%`)
     - Ratio `3` (+2 stages): $1/2$ (`50%`)
     - Ratio `4` (+3+ stages): $1/1$ (`100%`)
   - If `move.crit` is true, dispatches `CriticalHit` event (Battle Armor / Shell Armor / Lucky Chant return `false`).
4. **Modified Base Power (L2419–2422)**: `basePower = runEvent('BasePower', ...)` (Technician, Helping Hand, Facade, etc.); returns `0` if falsy, else clamps `math.max(basePower, 1)`.
5. **Effective Attack & Defense (L2424–2465)**:
   - Selects `atk`/`spa` and `def`/`spd` (respecting `defensiveCategory` e.g. Psyshock, `useTargetOffensive` e.g. Foul Play).
   - On Crit: ignores negative offensive boosts (`atkBoosts < 0`) and positive defensive boosts (`defBoosts > 0`).
   - Computes `calculateStat` then runs `ModifyAtk`/`ModifySpA` and `ModifyDef`/`ModifySpD`.
6. **Core Base Damage (L2467)**:
   $$D_0 = \left\lfloor \frac{\left\lfloor \lfloor 2L/5 + 2 \rfloor \cdot BP \cdot A / D \right\rfloor}{50} \right\rfloor + 2$$
7. **Spread Modifier (L2470–2474)**: If `move.spreadHit` (multi-target in doubles), $D_1 = \text{modify}(D_0,\; \text{spreadModifier or } 0.75)$.
8. **Weather Modifier (L2477)**: $D_2 = \text{runEvent}(\text{'WeatherModifyDamage'}, \dots, D_1)$ (Sun/Rain: `1.5x` / `0.5x`; Heavy Rain/Harsh Sun nullify opposing moves).
9. **Critical Hit Multiplier (L2480–2485)**: If `move.crit`, $D_3 = \text{modify}(D_2,\; \text{critModifier or } 1.5)$ (Gen 6 `1.5x`).
10. **Random Roll (L2489, L2532–2534)**:
    $$D_4 = \left\lfloor \frac{D_3 \cdot (100 - \text{math.random}(0, 15))}{100} \right\rfloor \quad (85\%..100\%,\; 16 \text{ discrete values})$$
11. **STAB (L2492–2498)**: If `move.hasSTAB` or (`type ~= '???'` and `pokemon:hasType(type)`):
    $$D_5 = \text{modify}(D_4,\; \text{move.stab or } 1.5)$$
    *(Adaptability sets `move.stab = 2` in `BattleData.Abilities` `0098.luau`.)*
12. **Type Effectiveness (L2501–2515)**:
    - `multiplier = target:runEffectiveness(move)` (product across target's types via `BattleData.TypeChart` `0101.luau`).
    - `typeMod = clamp(floor(log2(multiplier) + 0.5), -6, 6)`.
    - If `typeMod > 0`: emits `-supereffective`, $D_6 = D_5 \cdot 2^{\text{typeMod}}$.
    - If `typeMod < 0`: emits `-resisted`, applies $D_6 = \lfloor D_6 / 2 \rfloor$ iteratively `-typeMod` times (truncating after each halving!).
13. **Burn Penalty (L2517–2521)**: If `pokemon.status == 'brn'` and `basePower > 0` and `move.category == 'Physical'` and `not pokemon:hasAbility('guts')` and `move.id ~= 'facade'`:
    $$D_7 = \text{modify}(D_6,\; 0.5)$$
14. **Final Modifier (L2524)**: $D_8 = \text{runEvent}(\text{'ModifyDamage'}, \dots, D_7)$ (Reflect/Light Screen `0.5x` singles / `2732/4096` doubles, Filter/Solid Rock `0.75x`, Life Orb `5324/4096`, Sniper `1.5x`, Tinted Lens `2x`, Metronome, etc.).
15. **Minimum Clamp (L2526–2530)**: If `basePower > 0` and $\lfloor D_8 \rfloor == 0$, returns `1`; else returns $\lfloor D_8 \rfloor$.

---

### 2.5 Exact Accuracy, Evasion, Multi-Hit, OHKO, Recoil & Status Formulas (`VERIFIED`)
**Sources**: `BattleEngine.Extension:tryMoveHit` (`0042.luau` L326–453), `BattleData.Statuses` (`0100.luau` L1–625).

- **Accuracy & Evasion Stage Multipliers (`0042.luau` L347–367)**:
  - Net stage `boost = clampIntRange(attacker.boosts.accuracy - target.boosts.evasion, -6, 6)` (respecting `ignoreAccuracy`/`ignoreEvasion`).
  - Table for `|boost| = 1..6`: `boostTable = {4/3, 5/3, 2, 7/3, 8/3, 3}`.
  - If `boost > 0`: `accuracy = accuracy * boostTable[boost]`; if `boost < 0`: `accuracy = accuracy / boostTable[-boost]`.
  - Runs `Accuracy` event (Compound Eyes `1.3x`, Hustle `0.8x`, Wide Lens `1.1x`, No Guard `true`).
  - **Hit Check (`0042.luau` L368) — LUA PORTING QUIRK**:
    ```lua
    if accuracy ~= true and math.random(99) >= accuracy then -- MISS
    ```
    In Lua, `math.random(99)` returns an integer in `[1, 99]` (99 outcomes, not `[0, 99]` 100 outcomes!). Thus a `95%` move misses on `{95,96,97,98,99}` = `5/99 ≈ 5.05%`, `100%` never misses (`99 < 100`), and `1%` always misses (`1 >= 1`).
- **OHKO Moves (`0042.luau` L335–345)**:
  - Immune if `attacker.level < target.level` or target is semi-invulnerable (`onImmunity` / Sturdy).
  - Otherwise base accuracy = `30 + (attacker.level - target.level)` (not affected by accuracy/evasion stages).
- **Multi-Hit Distribution (`0042.luau` L396–409)**:
  - Fixed integer `move.multihit`: hits exact count (e.g., Ash-Greninja Water Shuriken = `3`).
  - Range `{2, 5}`: selects uniformly from `{2, 2, 3, 3, 4, 5}` → **33.3%** (2 hits), **33.3%** (3 hits), **16.7%** (4 hits), **16.7%** (5 hits). (Skill Link forces `5` via `ModifyMove`.)
- **Recoil Damage (`0042.luau` L438)**: `clampIntRange(math.floor(totalDamage * move.recoil[1] / move.recoil[2] + 0.5), 1)` (half-up rounding, min 1).
- **Status Effects & Durations (`ServerStorage.BattleData.Statuses`, `0100.luau`)**:
  - **Burn (`brn`, L24–41)**: Residual order `9`, deals `target.maxhp / 8` (Gen 6 `1/8`, not Gen 7 `1/16`); Physical damage halved in `getDamage`.
  - **Poison (`psn`, L127–139)**: Residual order `9`, deals `target.maxhp / 8`.
  - **Badly Poisoned (`tox`, L140–170)**: Residual order `9`, `stage` increments `1..15` each turn, deals `math.max(1, math.floor(target.maxhp / 16)) * stage`. Resets `stage = 0` on switch-in.
  - **Paralysis (`par`, L42–69)**: Speed modified by `0.25x` (Gen 6 `1/4`, unless Quick Feet); `25%` (`math.random(4) == 1`) full paralysis on `onBeforeMove`.
  - **Sleep (`slp`, L70–106)**: On infliction, `startTime = math.random(2, 4)` (sleeps `1..3` turns before waking on the turn `time` hits `0`); Early Bird decrements `time` twice per turn; Rest overrides `startTime = 3`.
  - **Freeze (`frz`, L107–126)**: `20%` (`math.random(5) == 1`) thaw chance before moving; thawed immediately by Fire-type hit or user using a `defrost` move.
  - **Confusion (`confusion`, L171–215)**: Duration `math.random(2, 5)` (`1..4` turns); `50%` (`math.random(2) == 1`, Gen 6 odds) self-hit using `40` BP typeless Physical `getDamage(pokemon, pokemon, 40)`.
  - **Partially Trapped (`partiallytrapped`, L232–275)**: `math.random(5, 6)` turns (`8` if source holds Grip Claw); deals `maxhp / 8` (`maxhp / 6` with Binding Band) at residual order `11`.
  - **Protect / Detect Stall (`stall`, L341–368)**: Success probability $1 / \text{counter}$, where `counter` triples each consecutive turn (`1 → 3 → 9 → 27 → 81 → 243 → 729`, capped at `counterMax = 729`).
  - **BUG VERIFIED — Choice Lock Broken (`choicelock`, `0100.luau` L276–296)**: Line 282 checks `if pokemon:getItem().isChoice then pokemon:removeVolatile('choicelock'); return end` (missing `not`!). Because Choice Band/Scarf/Specs have `isChoice = true`, `choicelock` **deletes itself immediately** on move disable check, allowing Choice item holders to freely switch moves!

---

### 2.6 Exact Capture / Poké Ball Formula (`VERIFIED`)
**Source**: `BattleEngine:tryCapture` (`0041.luau` L4236–4416).

Uses Gen 6 12-bit fixed-point helper $\text{round}(n) = \lfloor n \cdot 4096 \rfloor / 4096$ (L4241–4243):

1. **Master Ball Shortcut (L4238–4240)**: `'masterball'` immediately returns `4` shakes (guaranteed capture).
2. **Catch Rate & Multipliers (L4244–4311)**:
   - $R = \min(255, \lfloor \text{captureRate} \rfloor)$ (falls back to `baseSpecies.captureRate` if nil).
   - **Ball Multiplier ($B$)**:
     - `1.5`: `greatball`, `sportball`, `safariball`
     - `2.0`: `ultraball`
     - `3.0`: `netball` (if Water or Bug), `repeatball` (if `self.alreadyOwnsFoeSpecies`)
     - `3.5`: `duskball` (if `self.isDark`), plus **all 18 custom PBB Type Balls** when target has the matching type (`colorlessball` Normal, `insectball` Bug, `dreadball` Dark, `dracoball` Dragon, `zapball` Electric, `fistball` Fighting, `flameball` Fire, `skyball` Flying, `spookyball` Ghost, `meadowball` Grass, `earthball` Ground, `icicleball` Ice, `toxicball` Poison, `mindball` Psychic, `stoneball` Rock, `steelball` Steel, `splashball` Water, `pixieball` Fairy)
     - `5.0`: `quickball` (if `self.turn == 1`)
     - `nestball`: $\max(1,\; (41 - L) / 10)$
     - `timerball`: $\min(4,\; 1 + \text{turn} \cdot 1229 / 4096)$
     - `diveball`: **`1.0` — UNIMPLEMENTED** (`--todo 3.5 when in water`, L4260–4261)
     - `1.0`: `pokeball`, `premierball`, `luxuryball`, `cherishball`, `pumpkinball`, or unmatched conditional balls
   - **Status Multiplier ($S$)**: `2.5` (`slp`/`frz`), `1.5` (`brn`/`par`/`psn`/`tox`), `1.0` (none).
   - **RO-Power #6 (Catch Power) ($O$)**: `self.RoPowerCatchMultiplier = 1 + ROPowers_getPowerLevel(6)` (`0041.luau` L279).
3. **Modified Catch Rate ($a$) & Shake Threshold ($b$) (L4313–4314)**:
   $$a = \text{round}\!\left(\text{round}\!\left(\text{round}\!\left(\frac{\text{round}((3 H_{\max} - 2 H) \cdot R \cdot B)}{3 H_{\max}}\right) \cdot S\right) \cdot O\right)$$
   $$b = \left\lfloor \frac{65536}{\text{round}\!\left(\text{round}(255 / a)^{0.1875}\right)} \right\rfloor$$
4. **Critical Capture (L4316–4336)**:
   - Let $sc$ = player's owned Pokédex species count.
   - Multiplier $m$: `2.5` ($sc > 600$), `2.0` ($> 450$), `1.5` ($> 300$), `1.0` ($> 150$), `0.5` ($> 30$), `0` ($\le 30$).
   - $c = \lfloor a \cdot m / 6 \rfloor$; Critical Capture occurs if $\lfloor \text{random}() \cdot 256 \rfloor < c$.
5. **Shake Checks (L4338–4355)**:
   - If $a > 255$: auto-capture (`1, true` if critical; else `4`).
   - Otherwise loops `i = 1..4`: rolls $r = \lfloor \text{random}() \cdot 65536 \rfloor$; breaks if $r \ge b$. If `critical` and first check passes, returns `1, true` (caught in 1 shake); otherwise needs `4` passed checks.
6. **Post-Capture Routing & Bugs (L4358–4415)**:
   - Emits `-capture`, updates HP/status, records `pokeball` index (`1..31`), emits `-dex` if newly owned, emits `nickname` prompt (`arq_data`), routes to party (if `< 6`) or PC via `PlayerData:caughtPokemon(playerPokemon)` (`0061.luau` L1812–1831; emits `-xfr` with box # if sent to PC), awards capture EXP (`queueExp` + `awardQueuedExp`), and calls `self:win('p1')`.
   - **BUGS VERIFIED**: (1) L4372 iterates `pokemon.moves` (string IDs) instead of `pokemon.moveset` (tables), so `move.id` and `move.pp` are `nil` (wipes wild PP consumption and breaks Sketch capture retention); (2) L4370 writes raw `'slp'` without `'slp1'..'slp3'`, causing sleep to be lost upon serialization.

---

### 2.7 Prize Money, Blackout Loss, Battle Points (BP) & ELO Rating (`VERIFIED`)

- **Trainer Prize Money (`BattleEngine:win`, `0041.luau` L1679–1690)**:
  $$\text{Money} = \text{Payout} \times \big(1 + \text{ROPowers\_getPowerLevel}(3)\big) \times (\text{doublePrizeMoney} ? 2 : 1)$$
  `doublePrizeMoney` is set to `true` when any player Pokémon holding **Amulet Coin** (`0103.luau`) or **Luck Incense** (`0103.luau`) participates in battle.
- **Blackout Penalty (`BattleEngine:win`, `0041.luau` L1653–1674)**:
  $$\text{Loss} = \min\!\big(\text{Base}[\text{nBadges}] \times \max_{p \in \text{party}}(\text{level}_p),\; \text{PlayerData.money}\big)$$
  where $\text{Base}[0..8] = \{8, 16, 24, 36, 48, 64, 80, 100, 120\}$.
- **PVP Battle Points (`BattleEngine:finish`, `0041.luau` L4541–4545, L4686–4692)**:
  - When `p1` and `p2` join a PVP match, checks `battle:PVPBattleAwardsBP(minId .. '_' .. maxId)` (anti-farming cooldown in DataPersistence).
  - Winner receives `math.min(5, math.max(1, winStreak))` BP (1 to 5 BP based on win streak).
- **ELO Rating System (`BattleEloManager` `0048.luau` L1–261 + `ServerModules.Elo` `0053.luau` L1–218)**:
  - Configuration (`0048.luau` L15–24, defaults in `0053.luau`): key `'StandardPVPd'`, `allowFloatingRanks = true`, `newPlayerRank = 800`, `rankFloor = 100`, `kFactorSpread = 400`, `allowIncreaseOnLose = false`, `rankTransformation = function(rank) return math.floor((rank - 800) * 4 + 0.5) end`.
  - Dynamic K-factor (`0048.luau` L20–24): `32` if `rank < 2100`, `24` if `rank < 2400`, `16` if `rank >= 2400`.
  - Expected win probability (`0053.luau` L103–106):
    $$E_1 = \frac{10^{R_1 / 400}}{10^{R_1 / 400} + 10^{R_2 / 400}}, \quad E_2 = 1 - E_1$$
  - Updated raw rating (`0053.luau` L107–120):
    $$R_i' = \max\!\big(100,\; R_i + K(R_i) \cdot (S_i - E_i)\big), \quad S_i \in \{1, 0, 0.5\}$$
    (If `S_i == 0` and `R_i' > R_i`, clamped to `R_i` since `allowIncreaseOnLose = false`.)
  - **Rankings & Rewards (`0048.luau` L15, L26–27, L110–255)**: Persisted via `OrderedDataStore` keyed `'StandardPVPd'` (`UPDATE_PERIOD = 60s`). Top 20 displayed on Colosseum `LeaderboardStand.Screen.SurfaceGui`; Top 15 (with raw rank `> 800`) receive overhead 3D Crowns (`CROWN_ID = {530930077, 531031263, 531530967}` — **Gold** #1–5, **Silver** #6–10, **Bronze** #11–15).

---

### 2.8 Complete `BattleEvent` & `BattleFunction` Network Protocol (`VERIFIED`)
**Sources**: `BattleEngine` (`0041.luau` L4673–4778), `Plugins.Battle` (`0654.luau`), `Plugins.Battle.Actions` (`0662.luau`).

#### A. Client → Server Remote Whitelists (`0041.luau` L4673–4674)
- **`BattleEvent` (`publicEvents`, 7 verbs)**:
  1. `destroy` — clean up finished battle instance.
  2. `forfeit` — concede battle (passes `player`).
  3. `choose` — submit turn decision string (`move 1 +1 [mega]`, `switch 3`, `team 123456`, `useitem potion 1`, `pass`, `shift`) (passes `player`).
  4. `join` — join PVP or 2v2 battle (routes to `join2v2` if `battle.is2v2`, binds `listeningPlayers['p2']`, checks `PVPBattleAwardsBP`).
  5. `learnMove` — respond to level-up/evolution move-replacement prompt (`arq_id`, slot `1..4` or `nil` to decline).
  6. `nicknamePokemon` — submit nickname after capture (`arq_id`, nickname string).
  7. `finish` — notify server that client finished playing battle-end animations (triggers post-battle awards/BP/ELO commit and cleanup).
- **`BattleFunction` (`publicFunctions`, 11 verbs)**:
  1. `new` — instantiate new battle (returns `battle.creationData` including cloned 3D `scene` parented to `PlayerGui`).
  2. `getCD` — fetch `creationData` + cloned `scene` for second/2v2/spectating players.
  3. `spectate` — subscribe player to live PVP battle log stream (`disabled` for 2v2).
  4. `endSpectate` — unsubscribe spectator.
  5. `tryRun` — request wild battle escape (unconditionally `true` for wild).
  6. `isTrapped` — verify `maybeTrapped` switch block, returning `(trapped, sourceStr, effectName)`.
  7. `getLearnMoveData` — fetch detailed move metadata for move-replacement modal (`arq_id`).
  8. `queryState` — poll current battle state/request.
  9. `active` — refresh active Pokémon request data after mid-battle level-up/move learn.
  10. `getTrainer` — return NPC trainer lose phrase & metadata.
  11. `getEvolutionData` — fetch post-battle pending evolution decisions (`leveledUpPokemon`).

#### B. Server → Client `BattleEvent` Kinds & Log Verbs (`0041.luau` & `0662.luau`)
- **Top-level S→C event kinds**: `request` (JSON/table of legal moves/switches/forceSwitch/teamPreview), `update` (batched pipe-delimited log array + synced sprite/data tables), `winupdate` (final log + victory metadata), `callback` (error/rejection feedback e.g. `trapped`, `cant`), `inactiveside`, `sideupdate`, `score`, `log`.
- **Major Pipe-Delimited Log Verbs Parsed in `Plugins.Battle.Actions` (`0662.luau` L1–2411)**:
  - **Lifecycle**: `player`, `teamsize`, `gametype`, `gen`, `tier`, `rated`, `rule`, `clearpoke`, `poke`, `teampreview`, `start`, `turn`, `win`, `tie`, `inactive`, `message`, `raw`.
  - **Field / Switch**: `switch`, `drag`, `replace`, `detailschange` (`[forMega]` / `Greninja-Ash`), `faint`, `swap`, `cant`, `move` (`[still]`/`[miss]`/`[from]`/`[zeffect]`), `-prepare`, `-mustrecharge`.
  - **HP & Stats**: `-damage`, `-heal`, `-sethp`, `-status`, `-curestatus`, `-cureteam`, `-boost`, `-unboost`, `-setboost`, `-swapboost`, `-invertboost`, `-clearboost`, `-clearallboost`, `-clearpositiveboost`, `-clearnegativeboost`, `-copyboost`.
  - **Effects**: `-weather`, `-fieldstart`, `-fieldend`, `-sidestart`, `-sideend`, `-crit`, `-nocrit`, `-supereffective`, `-resisted`, `-immune`, `-item`, `-enditem`, `-ability`, `-endability`, `-transform`, `-mega`, `-primal`, `-burst`, `-start`, `-end`, `-singlemove`, `-singleturn`, `-activate`, `-hint`, `-center`, `-fail`, `-block`, `-notarget`, `-miss`, `-hitcount`, `-ohko`, `-combine`, `-waiting`, `-anim`.
  - **PBB Custom Verbs**: `-capture` (`[crit]`), `-dex`, `nickname`, `-xfr` (PC box transfer), `-exp` (`[boosted]`), `-partyexp`, `-lvlup` (`[sample]` for Inkay), `-xpr`, `-learnmove`, `-cometo` (Revive/Max Revive), `-useitem`, `-trapped`, `-cantrun`.
- **Disconnect / Forfeit / Timeout Handling (`0041.luau` L4500–4620, `0654.luau` L2001–2031)**:
  - Server detects `Players.PlayerRemoving` → forces disconnect/forfeit in PVP/2v2 (`forfeit` immediately ends match and updates ELO).
  - **Security Vulnerability (`VERIFIED`)**: The 90-second PVP turn timer (`0654.luau` L2001–2031) is enforced **purely on the client** (`Plugins.Battle` calls forfeit locally when countdown hits `0`). There is no authoritative server-side turn timeout loop.

---

## 3. Usable Items (`UsableItemsServer`, `UsableItemsClient` & `PlayerDataService`)

**Sources**: `ServerStorage.src.UsableItemsServer` (`0472.luau`, L1–463), `ServerStorage.src.UsableItemsClient` (`0473.luau`, L1–197), `ServerScriptService.ServerModules.PlayerDataService` (`0061.luau`, L916–1311).

### 3.1 Item Use Architecture (`VERIFIED`)
- **Overworld Dispatch (`PlayerData:useItem`, `0061.luau` L1091–1121)**: Checks both `_f.UsableItems[itemId]` (`UsableItemsServer`) and `UsableItemsClient[itemId]`. Validates `hasTarget` (`not noTarget`), `consume` (`not nonConsumable`), party index, and bag quantity `>= 1`. Calls `usableItemServer.onUse(target)` (aborting if `false`), decrements bag stack by 1 unless `nonConsumable`, and returns `(used, updatedPartyData)` — or `1`/`0` remaining-stock flag for `*repel` items.
- **In-Battle Dispatch (`BattleEngine:useItem` & `PlayerData:getBattleBag`, `0061.luau` L916–936)**: Filters pouches `1..4` for items with `item.battleCategory` and `item.isPokeball or type(item.onUse) == 'function'`. In battle, `onUse(pokemon, battle)` receives the `BattlePokemon` and `Battle` instance (note: non-battle items check `if battle then return end`).
- **Developer TODO (`0472.luau` L3–4)**: Notes that item-induced happiness changes are not yet scripted.

### 3.2 Complete Catalog of Implemented Usable Items (`VERIFIED`)

| Category | Item ID(s) | In-Battle? | Consumed? | Exact Effect & Preconditions | Citation |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **HP Healing** | `potion` (+20), `superpotion` (+50), `freshwater` (+50), `hotchocolate` (+60), `moomoomilk` (+100), `hyperpotion` (+200), `maxpotion` (`maxhp`) | Yes | Yes | Requires `not egg and hp > 0 and hp < maxhp`. In battle calls `battle:heal(amt, pokemon, pokemon, {id=..., effectType='Item'}, true)`. Out of battle clamps `min(maxhp, hp + amt)`. | `0472.luau` L78–91, L173–256; `0473.luau` L39–43, L65–94 |
| **HP + Status** | `fullrestore` | Yes | Yes | Requires `not egg and hp > 0` and (HP `< maxhp` OR status OR `volatiles['confusion']`). Heals to `maxhp`, calls `cureStatus()`, removes `'confusion'` volatile. | `0472.luau` L92–124; `0473.luau` L49–54 |
| **Status Cures & Berries** | `antidote` / `pechaberry` (`psn`/`tox`), `awakening` / `chestoberry` (`slp*`), `burnheal` / `rawstberry` (`brn`), `iceheal` / `aspearberry` (`frz`), `paralyzeheal` / `cheriberry` (`par`), `fullheal` (any status or `confusion`) | Yes | Yes | Requires `not egg and hp > 0` and matching status (or confusion for `fullheal`). Calls `cureStatus()` in battle or clears `pokemon.status = nil` out of battle. Berries are direct table aliases (L421–425). | `0472.luau` L33–71, L125–172, L421–425; `0473.luau` L8–22, L44–48, L55–64, L174–178 |
| **Revival** | `revive` (`ceil(maxhp/2)`), `maxrevive` (`maxhp`) | Yes | Yes | Requires `not egg and hp <= 0`. In battle increments `side.pokemonLeft`, clears `fainted`/`faintQueued`/`status`, sets `hp = 1`, silently heals remainder, emits `-cometo`. | `0472.luau` L292–339; `0473.luau` L106–115 |
| **Level-Up** | `rarecandy` | No | Yes | Requires `not egg and level < _f.levelCap` (80). Increments `level`, sets `experience = getRequiredExperienceForLevel(level)`, calls `addHappiness(5, 4, 3)`, `calculateStats()`, preserves `hpMissing`, generates level-up move & trigger-`1` evolution decisions; client plays sound `287531241` & samples Inkay gravity if `evo.flip`. | `0472.luau` L258–291; `0473.luau` L96–105 |
| **Evolution Stones (10)** | `sunstone` (80), `moonstone` (81), `firestone` (82), `thunderstone` (83), `waterstone` (84), `leafstone` (85), `shinystone` (107), `duskstone` (108), `dawnstone` (109), `icestone` (665) | No | Yes | Requires `not egg` and `pokemon:getEligibleEvolution(3, _f.isDay(), num) ~= nil`. Generates evolution decision with `evoData.cannotCancel = true`. | `0472.luau` L428–461; `0473.luau` L180–194 |
| **Ability Swap** | `abilitycapsule` | No | Yes | Requires `not egg and not hiddenAbility and #data.abilities > 1`. Flips `pokemon.swappedAbility = not pokemon.swappedAbility` and updates lead ability via `PDChanged`. | `0472.luau` L18–32 |
| **Forme Change** | `gracidea` | No | **No** (`nonConsumable`) | Requires `not egg and num == 492 (Shaymin) and forme == nil and status ~= 'frz'`. Permanently sets `forme = 'sky'` and `data = PokemonById.shayminsky` (note: no night/PC revert hook found in these files). | `0472.luau` L7–17; `0473.luau` L4–6 |
| **Key Toggle** | `expshare` | No | **No** (`nonConsumable`, `noTarget`) | Client `onUse` prompts yes/no dialog and toggles `_p.PlayerData.expShareOn`. Server `onUse` is commented out; `BattleEngine:new` reads `t.expShare` and verifies pouch 5 owns `'expshare'` (`0041.luau` L255–264). | `0472.luau` L72–77; `0473.luau` L23–38 |
| **Custom EV Resets (6)** | `hpreset`, `attackreset`, `defensereset`, `spatkreset`, `spdefreset`, `speedreset` | No | Yes | Requires `not egg and pokemon.evs[i] > 0`. Sets `pokemon.evs[i] = 0`. **BUG**: Never calls `pokemon:calculateStats()`, so live stats remain stale until next level-up/battle/relog! | `0472.luau` L343–402 |
| **Repels (3, Client-driven)** | `repel` (200 steps, kind 1), `superrepel` (400 steps, kind 2), `maxrepel` (500 steps, kind 3) | No | Yes | `noTarget = true`. Client blocks if `_p.Repel.steps > 0`, sets `_p.Repel.steps = {100, 200, 250} * 2` and `kind = 1..3`. Server has no `onUse` handler, only decrements item count and returns `1`/`0` remaining stock. | `0472.luau` L403–418 (commented); `0473.luau` L127–171; `0061.luau` L1116–1118 |

### 3.3 Bag, TM/HM, Move Tutor & Absent Items (`VERIFIED`)
- **TM / HM Teaching (`PlayerData:getTMs` L982–1032, `teachTM` L1034–1089)**: TMs and HMs are infinite-use bitflags (`self.tms`, `self.hms`). Validates machine learnset (`getLearnedMoves().machine`), checks duplicate move, appends directly if `< 4` moves, else returns move metadata + `createDecision` callback to overwrite slot `1..4`.
- **Move Deleter (`PlayerData:deleteMove`, `0061.luau` L1160–1175)**: Blocks eggs, 0 moves, or 1-move Pokémon; removes selected slot.
- **Move Relearner / Heart Scale (`PlayerData:remindMove`, `0061.luau` L1177–1262)**: Re-teaches any forgotten `levelUp` move at `<= pokemon.level` for **1 Heart Scale** (`paymentMethod == 1`) **or** **30,000 Pokédollars** (`paymentMethod == 2`).
- **Held Items & Bag Rules (`0061.luau` L1123–1158, L1306–1309)**: Only items in pouches `1..4` (Items, Medicine, Poké Balls, Berries) can be held or tossed; `'masterball'` cannot be tossed (L1155); purchasing `>= 10` of any Poké Ball awards 1 free `'premierball'` (L1306–1309).
- **Canonical Items `NOT FOUND` in Usable Items**:
  - **Vitamins** (`hpup`, `protein`, `iron`, `calcium`, `zinc`, `carbos`) — `NOT FOUND` in `UsableItemsServer`/`UsableItemsClient`.
  - **PP Restore & Boosters** (`ether`, `maxether`, `elixir`, `maxelixir`, `ppup`, `ppmax`) — `NOT FOUND` (even though `ppup` is stored in `ServerPokemon` & serialized!).
  - **Escape Rope** — `NOT FOUND` in `UsableItemsServer`/`UsableItemsClient` (`Dig` overworld helper `getDigger` exists in `0061.luau` L363–365).
  - **EV-Reducing Berries** (Pomeg–Tamato), **Sacred Ash**, **X-Items** (X Attack, X Defense, etc.), **Soda Pop / Lemonade / Lava Cookie / Casteliacone** — `NOT FOUND`.

---

## 4. Client Battle Presentation (`Plugins.Battle*`, `BattleGui`, `MoveAnimations`, `RemainingPartyGui`)

### 4.1 3D Arena Construction, Cameras & Character Rigs (`VERIFIED`)
**Sources**: `ServerStorage.Plugins.Battle` (`0654.luau`, L1–2491), `ServerStorage.Plugins.Battle.Extras` (`0656.luau`, L1–530), `ServerStorage.Plugins.Battle.BattleStartAnims` (`0655.luau`, L1–65).

- **Arena Placement**: Cloned 3D battle scene (`battle.creationData.scene`) is anchored in Workspace at `sceneOffset = Vector3.new(0, 95, 385)` (`0654.luau` L2059), safely isolated above/away from overworld map chunks.
- **Camera System (`0654.luau` L90–260)**:
  - **Singles**: `FieldOfView = 28`, smoothly interpolated CFrame orbiting/panning between idle view, trainer throw-in, attack close-up, and Mega Evolution cuts.
  - **Doubles / 2v2**: `FieldOfView = 40` to frame 4 active sprites simultaneously.
  - Supports dynamic camera shake, target focus tweens, and custom battle start transitions (`BattleStartAnims`, `0655.luau` L1–65: 3 presets — `8×6` top-left→bottom-right tile wipe, `8×6` bottom-right→top-left tile wipe, and fade-to-black).
- **3D Trainer Models (`0654.luau` L340–620, `0656.luau` L1–280)**:
  - Clones player/opponent/NPC R6 or R15 avatars onto the arena stands at **`0.6x` scale**, playing scripted Poké Ball throw animations when sending out leads or throwing capture balls, then stepping out of frame.
- **Audio Cues (`0654.luau`, `0661.luau`, `0616.luau`, `0662.luau`)**:
  - Species cries from `Data.Cries` / `AltCries` pitched down on fainting (`Sprite:animFaint`).
  - Dedicated sound effects for hit normal / super-effective / not-very-effective, stat boost / drop, Poké Ball bounce / shake / click / starburst, EXP bar tick, level-up chime (`287531241`), and battle BGM switching via `MusicManager`.

---

### 4.2 2D Animated Billboard Sprites, Stamps, Mega & Capture Animations (`VERIFIED`)
**Sources**: `ServerStorage.Plugins.Battle.Sprite` (`0661.luau`, L1–1056), `ServerStorage.Plugins.Battle.Pokemon` (`0657.luau`, L1–178), `ServerStorage.Plugins.Battle.Side` (`0658.luau` & duplicate `0663.luau`, L1–370), `ServerStorage.Plugins.Battle.Tools` (`0660.luau`, L1–86).

- **2D-in-3D Sprite Rendering (`Sprite`, `0661.luau` L25–180)**:
  - Each active Pokémon renders an `AnimatedSprite` (spritesheet GIF) onto a `SurfaceGui` mounted on an invisible anchored `Part` sized `(fWidth / 25 * scale, fHeight / 25 * scale, 0.6)`.
  - Elevated vertically by `inAir` (for flying/levitating sprites) and billboarded onto the horizontal XZ plane facing the camera every frame via `RunService:BindToRenderStep('SpritePartCFrameRenderStep', ...)` (`0661.luau` L25–40).
  - Handles shiny sparkles, **Crystal Onix / Crystal Steelix** special sparkle emitter, **Substitute** doll model swap, **Transform** sprite copy, and **Illusion** disguise reveal.
- **Poké Ball Stamp Emitters (`Sprite:animSummon`, `0661.luau` L300–450)**:
  - Renders up to 3 attached ball seals (`stamps`) using 4 motion styles: `'fountain'`, `'explode'`, `'wave'`, and `'spiral'`, plus rainbow color cycling.
- **Mega Evolution Cutscene (`Sprite:animMega`, `0661.luau` L550–740)**:
  - Full 3D animated sequence: Keystone glow, converging energy orb + translucent icosahedron/shell tinted with the species' `MegaColors` (normal or shiny palette), blinding flash, sprite swap to `-mega` / `-megax` / `-megay`, and burst particles. Reused for **Ash-Greninja** (`0662.luau` L2118–2123).
- **Capture Ball Animation (`Sprite:animCapture`, `0661.luau` L750–960)**:
  - Parabolic Poké Ball arc from player trainer to wild target, beam absorption shrinking sprite into ball, damped ground bounces, `1..3` tilts/shakes (or rapid mid-air critical wobble on `[crit]`), breakout flash if failed, or dark latch + 3-starburst particle celebration if caught.

---

### 4.3 Battle HUD, Menus, Party Bar & Team Preview (`VERIFIED`)
**Sources**: `ServerStorage.Plugins.BattleGui` (`0616.luau`, L1–2619), `ServerStorage.Plugins.BattleGui.RemainingPartyGui` (`0618.luau`, L1–154), `ServerStorage.Plugins.Battle.TeamPreview` (`0659.luau`, L1–676).

- **`BattleGui` (`0616.luau`, 2,619L)**:
  - **18 Type Colors**: Defined table mapping all 18 Pokémon types to `Color3` button palettes (L16–35).
  - **Statbars**: `UserHealthGui` (name, gender, level, smooth-tweened green/yellow/red HP bar, numeric `hp/maxhp`, status pill, live **EXP progress bar**) and `FoeHealthGui` (adds owned-species Poké Ball icon for wild battles).
  - **Command Menus**: Main 4-button menu (**Fight**, **Bag**, **Pokemon**, **Run** [becomes **Forfeit** in PVP/2v2]), 4-slot **Move Selector** (type color, PP `cur/max`, category/power/accuracy hover details), **animated rainbow Mega Evolution toggle button**, and **Doubles Target Picker** highlighting valid allies/foes.
  - **Move Replacement Modal (`chooseMoveToForget`)**: Displays 4 known moves + candidate move; **blocks forgetting HMs** (`cut`, `surf`, `fly`, `rockclimb`, `rocksmash`)!
  - **Evolution Cutscene UI (`animateEvolution`, L2200–2550)**: 8-second accelerating oscillation between pre-evo and evolved sprites with glowing particle backdrop and a **Cancel** button (hidden when `cannotBeCanceled` / Stone evolution).
- **`RemainingPartyGui` (`0618.luau`, 154L)**:
  - Displays 6 Poké Ball status indicators (healthy / statused / fainted / empty) at bottom-left for player (omitting NPC partner's slots) and top-right for opponent (hidden in wild battles).
- **`TeamPreview` (`0659.luau`, 676L)**:
  - 60-second countdown modal for PVP (`singles`/`doubles`/`triples` up to 6) and `2v2` (3 Pokémon per player). Supports drag-and-drop reordering and live partner team-pick sync over network (`2v2e` / `2v2TPUS`).

---

### 4.4 Log Command Dispatcher & Anti-Exploit Obfuscation (`VERIFIED`)
**Source**: `ServerStorage.Plugins.Battle.Actions` (`0662.luau`, L1–2411).

- Translates every Showdown + PBB pipe-delimited log token emitted by `BattleEngine` into sequential client animations, statbar updates, sound effects, and dialogue messages (yielding until each animation finishes before advancing the queue).
- **Anti-Exploit Obfuscation (`0662.luau` L1935)**: Inside a log handler, silently renames `game:GetService('ScriptContext').Name = tostring(os.time() - tick() / math.pi / math.exp(4.629))` to break naive client exploit scripts that index `game.ScriptContext` by name.

---

### 4.5 `MoveAnimations` Complete Inventory (`VERIFIED`)
**Source**: `ServerStorage.Plugins.BattleGui.MoveAnimations` (`0617.luau`, L1–1700).

- **6 Status Animations**: `psn` (purple bubbles), `brn` (rising flames), `par` (electric bolts), `slp` (`Z` particles), `confused` (3 orbiting 3D rubber ducks!), `heal` (green rising crosses/sparkles).
- **13 Two-Turn `prepare` Animations**: `bounce`, `dig`, `dive`, `fly`, `freezeshock`, `geomancy`, `iceburn`, `razorwind`, `shadowforce`, `solarbeam`, `skullbash`, `skyattack`, `skydrop`.
- **61 Custom Move Animations**:
  `absorb`, `aerialace`, `aurasphere`, `bite`, `bounce`, `bubble`, `bubblebeam`, `closecombat`, `crosschop`, `crosspoison`, `crunch`, `cut`, `dig`, `dive`, `doubleteam`, `dragonclaw`, `drainingkiss`, `dualchop`, `ember`, `energyball`, `explosion`, `selfdestruct`, `falseswipe`, `firefang`, `flamethrower`, `fly`, `furycutter`, `furyswipes`, `gigadrain`, `icebeam`, `icefang`, `lightscreen`, `megadrain`, `metalclaw`, `moonblast`, `nightslash`, `protect`, `psychocut`, `razorleaf`, `reflect`, `rockslide`, `sacredsword`, `scald`, `scratch`, `secretsword`, `shadowball`, `shadowclaw`, `shadowforce`, `skydrop`, `slash`, `solarbeam`, `spikes`, `tackle`, `teleport`, `thunderbolt`, `thunderfang`, `toxicspikes`, `vinewhip`, `watergun`, `watershuriken`, `xscissor`.
- All other moves fall back to generic physical lunge (`tackle`) or hit-flash + type-effectiveness sound.
- **Author's Unimplemented Animation Queue (`0617.luau` L13–26)**: `psychic`, `earthquake`, `brave bird`, `stealth rock`, `dragon rush`, `leafage`, `sticky web`.

---

## 5. Per-Script Summary Table (All 26 Assigned Scripts) & Bedrock Porting Assessment

### 5.1 Complete 26-Script Inventory (`VERIFIED`)
Total across 26 scripts: **24,373 lines** (**24,003 unique lines** excluding byte-for-byte duplicate `0663.luau`).

| # | File | Script ID | Lines | Bytes | Full Path | Primary Role | Bedrock Porting Complexity |
| :-: | :--- | :---: | :---: | :---: | :--- | :--- | :---: |
| 1 | `0041.luau` | #41 | 4,968 | 162,727 | `ServerScriptService.ServerModules.BattleEngine` | Core Showdown Lua battle server: turn loop, event pipeline, damage/capture/EXP/EV/win/flee formulas, `BattleEvent`/`BattleFunction` remotes, spectate. | **CRITICAL** |
| 2 | `0042.luau` | #42 | 837 | 31,288 | `ServerScriptService.ServerModules.BattleEngine.Extension` | Move execution (`runMove`, `useMove`, `tryMoveHit`), accuracy/OHKO/multi-hit/recoil, Mega Evolution + 49 `MegaColors`, Z-Move stubs. | **HIGH** |
| 3 | `0043.luau` | #43 | 581 | 20,486 | `ServerScriptService.ServerModules.BattleEngine.Data` | Battle data accessor/cache layer (`getTemplate`, `getMove`, `getAbility`, `getItem`, `getEffect`, `getType`, `getEffectiveness`, `getExpYield`). | **MEDIUM** |
| 4 | `0044.luau` | #44 | 1,338 | 42,236 | `ServerScriptService.ServerModules.BattleEngine.BattlePokemon` | Per-combatant battle state: stats, boosts, volatiles, HP/status/PP, Hidden Power (bugged), `formeChange`, faint happiness penalty. | **HIGH** |
| 5 | `0045.luau` | #45 | 614 | 19,176 | `ServerScriptService.ServerModules.BattleEngine.BattleSide` | Per-side state: active slots, side conditions, choice validation, NPC trainer AI (`AIChooseMove` — 3 bugs), team preview & request builders. | **HIGH** |
| 6 | `0046.luau` | #46 | 23 | 693 | `ServerScriptService.ServerModules.BattleEngine.Notes` | Comment-only developer architecture notes on input pipeline and `maybeTrapped`. | **NONE** (Docs) |
| 7 | `0047.luau` | #47 | 287 | 7,646 | `ServerScriptService.ServerModules.BattleEngine.TwoPlayerSide` | Subclass of `BattleSide` splitting 1 side across 2 players/NPC partner (`teamn` 1 & 2, split Mega keystones, dual requests) for 2v2 & tag battles. | **MEDIUM** |
| 8 | `0048.luau` | #48 | 261 | 7,553 | `ServerScriptService.ServerModules.BattleEngine.BattleEloManager` | Ranked PVP ELO config, `OrderedDataStore` persistence, Colosseum top-20 leaderboard & top-15 Gold/Silver/Bronze crowns. | **LOW–MEDIUM** |
| 9 | `0060.luau` | #60 | 1,515 | 45,167 | `ServerScriptService.ServerModules.ServerPokemon` | Persistent Pokémon object: fields, stat/shiny/EXP formulas, evolution rules, 31 balls, formes, nickname filter, v0–v5 BitBuffer serialization, illegal check. | **HIGH** |
| 10 | `0471.luau` | #471 | 96 (95) | 2,780 | `ServerStorage.src.BattleUtilities` | JS compatibility shims (`null`, `undefined`, `Not`), shallowcopy, filter, indexOf, isArray, `HttpService:JSONEncode`. | **LOW** |
| 11 | `0472.luau` | #472 | 463 | 13,646 | `ServerStorage.src.UsableItemsServer` | Authoritative server item handlers: potions/drinks, status cures/berries, revives, Rare Candy, Ability Capsule, Gracidea, 6 EV Resets, 10 Evo Stones. | **LOW–MEDIUM** |
| 12 | `0473.luau` | #473 | 197 | 5,384 | `ServerStorage.src.UsableItemsClient` | Client `canUse` predicates, Rare Candy / Stone evolution trigger hooks, Exp. Share toggle dialog, and 3 client-side Repels. | **LOW** |
| 13 | `0616.luau` | #616 | 2,619 | 82,005 | `ServerStorage.Plugins.BattleGui` | Complete battle HUD: HP/XP statbars, Fight/Bag/Party/Run menus, Move & Mega buttons, Doubles targeting, HM-locked move forgetter, 8s Evolution UI. | **CRITICAL** (Bedrock UI gap) |
| 14 | `0617.luau` | #617 | 1,700 | 50,472 | `ServerStorage.Plugins.BattleGui.MoveAnimations` | 3D/particle battle VFX: 6 status anims, 13 two-turn `prepare` anims, 61 custom move animations. | **HIGH** |
| 15 | `0618.luau` | #618 | 154 | 4,666 | `ServerStorage.Plugins.BattleGui.RemainingPartyGui` | 6-Poké-Ball party status indicator HUD for player (bottom-left) and opponent (top-right). | **MEDIUM** |
| 16 | `0654.luau` | #654 | 2,491 | 76,005 | `ServerStorage.Plugins.Battle` | Main client battle controller: arena loading at `(0,95,385)`, cameras (FOV 28/40), trainer clones, turn orchestration, PVP 90s client timer, spectate client. | **HIGH** |
| 17 | `0655.luau` | #655 | 65 | 2,052 | `ServerStorage.Plugins.Battle.BattleStartAnims` | 3 screen transition wipe/fade animations entering battle. | **LOW** |
| 18 | `0656.luau` | #656 | 530 | 15,423 | `ServerStorage.Plugins.Battle.Extras` | Trainer model cloning/scaling (`0.6x`), ball-throw rigs, arena lighting/backdrop helpers. | **MEDIUM** |
| 19 | `0657.luau` | #657 | 178 | 4,063 | `ServerStorage.Plugins.Battle.Pokemon` | Lightweight client-side combatant mirror tracking displayed HP, status, boosts, sprite, and statbar reference. | **LOW** |
| 20 | `0658.luau` | #658 | 370 | 10,828 | `ServerStorage.Plugins.Battle.Side` | Client-side battle side representation managing active positions, side hazards/screens visuals, and trainer models. | **LOW–MEDIUM** |
| 21 | `0659.luau` | #659 | 676 | 21,839 | `ServerStorage.Plugins.Battle.TeamPreview` | 60s PVP/2v2 drag-and-drop team preview ordering GUI with live partner pick sync (`2v2e`/`2v2TPUS`). | **MEDIUM–HIGH** |
| 22 | `0660.luau` | #660 | 86 | 2,160 | `ServerStorage.Plugins.Battle.Tools` | Client battle string/ID helpers (`escapeHTML`, species/move display formatters). | **LOW** |
| 23 | `0661.luau` | #661 | 1,056 | 33,114 | `ServerStorage.Plugins.Battle.Sprite` | 2D billboarded GIF sprite renderer (`RenderStepped`), 4 Poké Ball Stamp styles, Mega Evo 3D orb cuts, Capture throw/bounce/shake/crit/starburst VFX. | **HIGH** |
| 24 | `0662.luau` | #662 | 2,411 | 99,547 | `ServerStorage.Plugins.Battle.Actions` | Complete Showdown + PBB pipe-log interpreter driving client text, animations, cries, statbars, Ash-Greninja/Mega hooks (+ `ScriptContext` rename). | **HIGH** |
| 25 | `0663.luau` | #663 | 370 | 10,828 | `ServerStorage.Plugins.Battle.Side` | **BYTE-FOR-BYTE DUPLICATE** of `0658.luau` (dead/duplicate ModuleScript in Place hierarchy). | **SKIP** (Duplicate) |
| 26 | `0667.luau` | #667 | 487 | 13,720 | `ServerStorage.Plugins.Pokemon` | Client Pokémon helpers: 31 ball names, icon sheet math, OT name lookup (`12301 -> Ash`), move-learn/evolution handler & Inkay `>150°` gravity check. | **MEDIUM** |

---

### 5.2 Minecraft Bedrock Edition Porting Risks & Engineering Notes (`VERIFIED` architectural constraints)

1. **Showdown Event Engine vs. Bedrock Script API (`@minecraft/server` TypeScript/JS) — HIGH LEVERAGE / MEDIUM-HIGH EFFORT**:
   - **Good news**: Because `BattleEngine` was originally ported *from JavaScript* (Pokémon Showdown) into Lua using fragile `getfenv(fn)['self']` hacks (`0041.luau` L521–536) and fake `null`/`undefined`/`Not` shims (`0471.luau`), porting back to **TypeScript** for Bedrock `@minecraft/server` is actually cleaner and eliminates all Lua 1-indexing / `getfenv` / `math.random(99)` porting bugs!
   - **Watchdog / Tick Budget Risk**: Bedrock runs Script API synchronously on the 20 TPS game tick loop with a strict script watchdog. Resolving an entire turn synchronously is fast (a few ms), *provided* move/animation delays are decoupled onto a `system.runInterval` state machine rather than blocking `wait()` yields (Roblox `wait()` / coroutines do not exist identically in Bedrock JS).
   - **Data Volume**: `BattleData` (Pokedex, Movedex 14k lines, Abilities 3k lines, Items 3.3k lines) compiles to ~1–2 MB of bundled JS/JSON inside the Behavior Pack; keep lookup tables lazy or frozen to minimize world-load memory spikes.

2. **Client Battle UI (`BattleGui` 2,619L + `TeamPreview` 676L + `RemainingPartyGui` 154L) — CRITICAL PORTING RISK**:
   - Bedrock `@minecraft/server-ui` (`ActionFormData` / `ModalFormData`) provides **modal dialogs**, NOT persistent animated interactive HUDs with custom hover tooltips, drag-and-drop team preview, 4-quadrant fight menus, animated HP/XP bars, or dual-target pickers.
   - **Mitigation**: Either (a) implement battle commands via structured `ActionFormData` menus + JSON UI (`hud_screen.json`) / `actionbar` / `title` overlays for live HP/XP/party status (accepting modal turn input instead of always-on buttons), or (b) build an extensive custom Resource Pack JSON UI (`server_form` bindings via title-prefix markers) — noting that Bedrock's Ore UI migration poses ongoing compatibility risk for custom JSON UI overrides.

3. **2D Animated Billboard Sprites & 80 Custom Move Animations (`Sprite` 1,056L + `MoveAnimations` 1,700L) — HIGH PORTING EFFORT**:
   - Roblox renders animated GIF spritesheets on arbitrary 3D `SurfaceGui` parts with per-frame `RenderStepped` CFrames and arbitrary `Part`/`SpecialMesh` creation.
   - Bedrock has **no runtime mesh/part creation**. Battle creatures must be represented as custom Bedrock entities (either actual 3D blockbench models or custom billboarded flat-quad geometry entities driven by flipbook/UV-offset render controllers + entity properties for species/shiny/forme/mega/status), and `MoveAnimations` must be rebuilt as Bedrock **Molang particle effects (`.particle.json`)**, entity animations, and `dimension.spawnParticle()` calls.
   - Arena camera control (`FOV 28`/`40` smooth CFrame tweens) maps cleanly to Bedrock's `player.camera.setCamera('minecraft:free', ...)` API!

4. **Persistence & BitBuffer Serialization (`ServerPokemon` 1,515L) — MEDIUM RISK**:
   - Bedrock `world.setDynamicProperty` / `player.setDynamicProperty` stores strings up to **32,767 bytes per key** (per dynamic property). The compact Base64 BitBuffer layout (~40–70 bytes per Pokémon!) easily fits a 6-Pokémon party in ~400 bytes and 50 PC boxes (1,500 Pokémon) split cleanly across one dynamic property per box (`pc_box_1..50`).
   - **Recommended Schema Fixes During Port**: Upgrade PP field from **6 bits → 7 bits** (fixes 64 PP overflow), add proper `'slp1'..'slp3'` conversion on capture, fix `inPC` / `untradable` handling, and replace Roblox `UserId` (33-bit) with Bedrock `player.id` / hashed numeric OT mapping.

5. **Inkay Evolution & Device Gravity (`Plugins.Pokemon` L458–476) — PLATFORM INCOMPATIBILITY**:
   - Bedrock Script API has **no access to client gyroscope / gravity sensors** (`UserInputService:GetDeviceGravity()`). Replace Inkay's `flip` requirement with a Bedrock-native trigger (e.g., leveling up while sneaking, holding a named item, or standing upside-down/underwater/at night).

6. **Recommended Bug Fixes to Apply Immediately When Porting**:
   - Fix `BattleData.Statuses.choicelock` (`0100.luau` L282): invert `if pokemon:getItem().isChoice` → `if not pokemon:getItem().isChoice`.
   - Fix `BattlePokemon` Hidden Power (`0044.luau` L209–213): use Gen 3–6 IV bit order `{hp, atk, def, spe, spa, spd}` and 0-based JS indexing (`0..15` mapping cleanly to Fighting..Dark).
   - Fix `BattleSide:AIChooseMove` (`0045.luau` L314, L336, L381–383): fix Spore table clobber, accuracy multiplier (`accuracy / 100`), and shadowed `maxDamage`/`minDamage`.
   - Fix `BattleEngine:awardQueuedExp` (`0041.luau` L3987): `lum[1] > levelStart` (strict `>`) so level-up moves are never skipped.
   - Fix `BattleEngine:tryCapture` (`0041.luau` L4370–4383): iterate `pokemon.moveset` instead of `pokemon.moves`, and serialize sleep turn count properly; implement `diveball` water check (`3.5x`).
   - Fix `BattleEngine.Extension:tryMoveHit` (`0042.luau` L368): roll `Math.floor(Math.random() * 100) >= accuracy` (`0..99`, exact 100 outcomes).
   - Move the **90-second PVP turn timer** (`0654.luau` L2001–2031) to **server-authoritative** `system.runInterval` tick tracking.
   - Call `calculateStats()` after `UsableItemsServer` EV resets (`0472.luau` L343–402), and fix `ServerPokemon:calculateStats(withBaseStats)` HP lookup (`0060.luau` L915).
   - Decide whether to restore the Gen 3–6 wild flee formula (using `'spe'`, not `'spd'`), implement missing evolutions (Glaceon Ice Rock, Mantyke+Remoraid, Karrablast/Shelmet, Sliggoo rain), and add missing canonical usable items (Vitamins, PP Up/Max, Ethers/Elixirs, Escape Rope).
