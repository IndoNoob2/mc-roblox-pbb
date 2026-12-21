# GAME DATA & CONFIGURATION CATALOG (PHASE 5)

> **Verification Status:** `VERIFIED` — Machine-verified against all 21 `ServerStorage.BattleData`/`Data` modules, `PlayerDataService.GetShop` (`SCR_0062`), `PlayerDataService` (`SCR_0061`), `MiningService.Items` (`SCR_0059`), `PBStamps.StampData` (`SCR_0450`), `ServerStorage.src.Assets` (`SCR_0474`), and `OwnerAdmin.Catalog` (`SCR_0081`).

---

## 1. Creature / Pokédex Coverage (`BattleData.Pokedex` + `PokedexMisc` + `IllegalPokemon`)
- **Total Entries:** `950` (`802` unique National Dex numbers `#1 Bulbasaur` to `#802 Marshadow`, Gen 1–7).
- **Alternate Formes (`148` entries across `107` species):** `44` Mega, `18` Alola, `7` `dark` (special event/boss formes), `3` Therian, `2` Mega-X, `2` Mega-Y, `2` Primal, Ash-Greninja (`greninjaash`) + Battle Bond (`greninjabb`), Zygarde 10% & Complete, custom `bidoofrainbow`, Halloween Mega Gengar (`gengariteh`), Pumpkaboo/Gourgeist sizes, Flabébé flower colors, Rotom appliances, Unown letters, etc.
- **Data Asymmetry Warning (`VERIFIED`):** `BattleData.Pokedex` covers up to `#802` (Gen 7), while `PokedexMisc` & `LearnedMovesLiteral` cover **`738`** rows (comment notes Gen 7 lacks `color_id`/`shape_id`) and `IllegalPokemon` covers **`720`** lines (`138` species flagged illegal, including legendaries/unobtainables such as Mewtwo `#150`, Mew `#151`, Lugia `#249`, Ho-Oh `#250`, Celebi `#251`, etc.; note `DataService` & `ServerPokemon` apply custom overrides/whitelists).

## 2. Moves, TMs, Abilities & Statuses
- **`Movedex` (`SCR_0102`):** `717` moves (`maxNum = 719`, save limit comment `ONLY SUPPORTS 1023`): `285 Physical`, `240 Status`, `194 Special`.
- **`TMs` (`SCR_0110`):** `118` TMs/HMs (`TM01 Hone Claws` .. `TM100+` + HMs including `HM01 Cut`, `HM02 Fly`, `HM03 Surf`, `HM04 Strength`, `HM05 Rock Smash`, `HM06 Rock Climb`).
- **`Abilities` (`SCR_0098`):** `196` battle abilities (Gen 1–7 incl. `battlebond`, `liquidvoice`, `longreach`, `slushrush`).
- **`Statuses` (`SCR_0100`):** `27` status/volatile/weather handlers (note: `choicelock` has an inverted condition bug at `L282`).
- **`TypeChart` (`SCR_0101`):** Complete 18-type Gen 6+ matrix (including `Fairy`).

## 3. Items, Shops & Economy Tables

### 3.1 Bag Pouches (`ItemMeta.bag_kind`, 668 total items)
| Pouch ID | Category | Item Count | Stack Cap | Notes |
|---:|---|---:|---:|---|
| `1` | Items / Held Items / Mega Stones / Fossils / Stones | 311 | 99 | Includes 48 Mega Stones, 11 Fossils, 18 Type Gems |
| `2` | Medicine | 45 | 99 | Potions, Status Cures, Revives, Rare Candy, 6 custom EV Resets |
| `3` | Poké Balls | 46 | 99 | 31 usable balls (`ServerPokemon.balls`) incl. **18 custom PBB Type Balls (`3.5×`)** |
| `4` | Berries | 67 | 99 | Standard Gen 6 berries |
| `5` | Key Items | 131 | 99 | Badges/Charms/Rods/Flute/Gracidea/UMV Battery/Hoverboard |
| *(blank)* | Internal / Uncategorized | 68 | — | Non-bag / deprecated items |
| *(separate)* | TMs & HMs | 118 | Bitfield (`0/1`) | Stored in `PlayerData.tms` & `PlayerData.hms`, infinite-use |

### 3.2 Shop Catalogs (`PlayerDataService.GetShop`, `SCR_0062`) [`VERIFIED`]
| Shop ID | Location / Trigger | Currency | Catalog Highlights |
|---|---|---|---|
| *(default)* | Poké Marts | Pokédollars (`$`) | Badge-gated 0→5 badges: Poké Ball (200), Potion (300) → Great Ball (600), Super Potion (700), Repel (350) → Hyper Potion (1,200), Revive (1,500) → Ultra Ball (1,200), Full Heal (600), Max Repel (700) → Max Potion (2,500) → Full Restore (3,000). Buying `>=10` of any Poké Ball awards 1 bonus Premier Ball. |
| `'pbemp'` | Anthian Poké Ball Emporium | `$` & Robux | Standard balls + `Master Ball` (50 R$ DevProduct) + **7-day rotating Custom Type Balls (2,000 each)**: Sun (`toxic/insect/icicle`), Mon (`sky/zap`), Tue (`fist/flame/draco`), Wed (`spooky/pixie`), Thu (`earth/stone/dread`), Fri (`colorless/splash`), Sat (`mind/meadow/steel`). |
| `'stnshp'` | Anthian Stone Shop | `$` | All **18 Type Gems** (5,000), **8 Evolution Stones** (3,000, incl. ungated `icestone`), **32 Mega Stones** (10,000 / 15,000 / 20,000). |
| `'bpstore'` | Community Fork Store | `$` | Competitive BP items sold for Pokédollars: 6 EV Resets (2,000), Rare Candy (20,000), Razor Claw/Affection Ribbon (48,000), Weakness Policy/Eviolite/Air Balloon/Scope Lens (50,000), Focus Sash/Assault Vest (60,000), Flame/Toxic Orb (80,000), Shiny Stone (90,000), Life Orb (100,000), Macho Brace (120,000), Up-Grade/Metal Coat (150,000), Ability Capsule/Luck Incense (200,000). |
| `'bp'` | Battle Colosseum BP Shop | BP (`0..9,999`) | 37 items (`20–200 BP`): EV resets (20), Sawsbuck Coffee (32), battle items & 8 incenses (48), Assault Vest/Orbs (60), Dusk/Dawn/Shiny Stone (76), Life Orb (100), Macho Brace (120), Up-Grade/Metal Coat (150), Luck Incense/Ability Capsule (200). |
| *(Sushi)* | `PDS:buySushi` | `$5,000` | Weighted drop: `10/55` each for `cheri/chesto/rawst/pecha/aspear` berry, `5/55` (`9.09%`) `prismscale`. |

### 3.3 Foxy's Lucky Lotto Daily Prize Matrix (`PlayerDataService:L3235-3467`, Ticket `$3,000`) [`VERIFIED`]
| Weekday | Level 1 | Level 2 | Level 3 | Level 4 | Level 5 |
|---|---|---|---|---|---|
| **Monday** | Moomoo Milk | UMV Battery | Old Amber | Diancite | Mewtwonite Y |
| **Tuesday** | UMV Battery | PP Up | Heart Scale | Steelixite | Mewtwonite X |
| **Wednesday** | Water Stone | UMV Battery | PP Up | Diancite | Lucky Egg |
| **Thursday** | Moomoo Milk | Razor Claw | Old Amber | Destiny Knot | Sharpedonite |
| **Friday** | Fire Stone | Thunder Stone | Rare Candy | Oval Stone | Latiosite |
| **Saturday** | UMV Battery | Water Stone | King's Rock | **Master Ball** | Latiasite |
| **Sunday** | Thunder Stone | Moomoo Milk | Macho Brace | Zinc | Audinite |

> **Critical Exploit (`VERIFIED`):** `PDS:giveTicketItems(awardlevel)` does not verify that `buyTicket` was called/paid.

## 4. World, Encounter, Trainer & Minigame Data Summary
- **`Data.Chunks` (`SCR_0105`):** **73 chunk entries** (`chunk1`–`chunk55`, `chunk57` [no `chunk56`], `gym5`, `gym6`, `gym7`, `gym8a`–`gym8k`, `mining`, `colosseum`, `resort`) + `roamingEncounter`, with **64 `EncounterList`s** (`Grass`: 42, `OldRod`: 13, `MiscEncounter`: 2, `PalmTree`: 1, `PineTree`: 1, plus `HoneyTree`).
- **`Data.Trainers` (`SCR_0116`):** **41 Trainer Classes** (`BasePayout`, `Difficulty 1..5`, `EyesMeetMusic`), **217 Trainer Battles** (`#1`..`#217`), `3` `WinEvent` hooks (`BeatLumberjack`, `G5GetShovel`, `G5GetPickaxe`), rematch dialogue support.
- **`Data.ObtainableItems` (`SCR_0111`):** **51** overworld Pokéball items (`#1 potion` Route 1 through `#51`).
- **`MiningService.Items` (`SCR_0059`):** **54** mineable items (`4` Shards `36.26%`, `17` Arceus Plates `8.38%`, `11` Fossils `10.62%`, `6` Evo Stones `16.15%`, `15` other items `28.07%`, `1` Fossilized Egg `0.51%` -> `85% Togepi / 5% Uxie / 5% Mesprit / 5% Azelf`) + **7** iron obstacle shapes.
- **`PBStamps.StampData` (`SCR_0450`):** **31 active** (+2 disabled: `Sand`, `Cosmic`) particle icons × **20** colors = **208** `(particle, color)` variants across **5 tiers** (`48% / 33% / 10% / 6% / 3%`) × **4 active styles** = **832 distinct stamps**.
- **Saved Story Events (`indexToEvent` / `_f.PlayerEventIndex`):** **104** persisted bitflags (`#1 MeetJake` .. `#104 GSBallObtained`) + **12** unserialized/pseudo keys in `ServerModules.PlayerEvents` (`116` total keys).

## 5. External Platform & Monetization Configuration (`ServerStorage.src.Assets`, `SCR_0474`) [`VERIFIED`]
- **Place IDs (Legacy Fork Targets — none equal current `96084932696793`):** `Main = 5359699923`, `Battle = 5471671498`, `Trade = 5471699911`.
- **GamePasses (8):** `ExpShare (11019559)`, `MoreBoxes (11020960)`, `ShinyCharm (11019463)`, `AbilityCharm (11019399)`, `OvalCharm (11019443)`, `StatViewer (11020940)`, `RoamingCharm (11019427)`, `ThreeStamps (11020976)`.
- **Developer Products (16 + RoPowers):** `Starter (1056322923)`, `TenBP (1056323860)`, `FiftyBP (1056324755)`, `UMV1/3/6 (1056326163/6993/7731)` *(all grant 6 batteries!)*, `_10kP.._200kP (1056329484..332434)`, `PBSpins1/5/10 (1056334226/5138/6440)` *(grant 5/10/50 spins!)*, `AshGreninja (1056337796)`, `Hoverboard (1056338819)`, `MasterBall (1056340168)`, `RoPowers` *(all groups set to `1057673873` -> activates all 7 groups at once!)*. `LottoTicket` is `nil`.
- **Badges:** `Gym1..Gym6` (`192383323..668968355`), `DexCompletion` at `100/250/400/550` (`687781576..688159425`); Gyms 7–8 have no Roblox BadgeId; standalone scripts `JoinBadgeScript` (`2124451506`) & `MetOwnerBadgeScript` (`2124452790`, owner `22875524`).
