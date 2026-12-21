# D5 Technical Dossier — Runtime Minigames, Gyms, Puzzles, Mining, Stamps, ThirdParty, SubContexts, Test Suites & Hidden/Legacy Systems

**Target Place:** `Pengujian Beta` (`placeId: 96084932696793`) — reuploaded/modded *Pokémon Brick Bronze* build  
**Analyst:** Subagent D5 (Total Static Reverse Engineering)  
**Scope & Partition Audit:** `script_partition.json` key `D5_MINIGAMES_HIDDEN_LEGACY` (lines 94–131) assigns **38 scripts** (note: the parent brief cited "34 scripts"; all **38** partitioned scripts were read at 100% line coverage).  
**Cross-Referenced Non-D5 Scripts Read for Caller/Server Verification (11):** `SDriver` (`0085.luau`), `Driver` (`0610.luau`), `PlayerDataService` (`0061.luau`), `ServerPokemon` (`0060.luau`), `Misc` (`0054.luau`), `PlayerEvents` (`0056.luau`), `BattleEngine` (`0041.luau`), `Battle.Sprite` (`0661.luau`), `Plugins.Events` (`0647.luau`), `Plugins.InanimateInteract` (`0621.luau`), `Plugins.DataManager` (`0613.luau`), plus `Data.Chunks` (`0105.luau`) and `src.Assets` (`0474.luau`).

**Verification Legend:**
- **`VERIFIED`** — Directly observed in extracted script source with exact file, function, and line citations.
- **`PARTIALLY VERIFIED`** — Code behavior verified, while external binary/Model/GUI/RemoteAsset internals (e.g., `require(512475604)`, 3D Studio Part geometry) cannot be inspected from Luau source alone.
- **`INFERRED`** — Logical deduction grounded in verified code evidence (explicitly flagged).
- **`UNKNOWN` / `NOT FOUND`** — Absent from extracted scripts or opaque external asset.

---

## Executive Highlights (Critical & Unexpected Findings)

1. **Modded Monetization / Economy Payout Mismatches (`VERIFIED`):**
   - **UMV Batteries:** Client UI (`ServerStorage.RuntimeModules.Mining`, `BuyBatteries` L768–842) sells `UMV1` (1 for 5 R\$), `UMV3` (3 for 11 R\$), and `UMV6` (6 for 18 R\$), but server `PlayerData:onDevProductPurchased` (`0061.luau` L551–557) grants **6 batteries for all three products**!
   - **Poké Ball Stamp Spins:** Intro dialogue (`0647.luau` L12041, L12067) promises **"three free spins"**, while server `PlayerEvents.PBSIntro` (`0056.luau` L247) awards **+100 spins**! Likewise, the spinner purchase menu (`ServerStorage.RuntimeModules.PBStamps`, `openSpinner` L275–277) displays `1 / 5 / 10` spins (`8 / 35 / 65 R$`), whereas server `PlayerData:onDevProductPurchased` (`0061.luau` L568–579) grants **5 / 10 / 50 spins**!
2. **Active Third-Party Security & Stability Risk — `RorianBraviary` (`VERIFIED`):**
   - Bound live in `SDriver` (`0085.luau` L118–122) and accessible to players in Anthian Shopping District (`0647.luau` L8736–8812). Although the external `http://roblox.plus:2052/...` proxy fetch is commented out (`RBModule` L54–82), `Functions.Update` (`RBModule` L63) **actively calls `require(512475604)`** on the server — a remote MainModule code-execution vector explicitly feared by `tbradm` in `RorianBraviary` L10–29.
   - `RBModule` also leaks `ResultsPerPage`, `Page`, `KeyWord`, and `Category` as **server globals** (L137–140, cross-player corruption), ignores the invoking `plyr` parameter in `relay.OnServerInvoke` (L328), passes unsanitized `KeyWord` directly to Lua `:match()` (L152, L166, pattern-injection error), and its client `Transmitter` (`0466.luau` L32–34) floods `relay:InvokeServer("SizeChange", ...)` every `wait()` frame (~30 Hz).
3. **Mining Probability Skew (`Chance^1.2`) & 54-Item Table (`VERIFIED`):**
   - `MiningService:generate()` (`0058.luau` L44) raises every item's `Chance` weight to the **1.2 power** (`i.Chance^1.2`), inflating the 4 Shards (`Chance = 22` each) from `29.83%` linear share to **`36.26%`** per roll while compressing the Fossilized Egg (`Chance = 2`, 5% each for Uxie/Mesprit/Azelf, 85% Togepi) from `0.68%` to **`0.51%`** per roll.
4. **`PuzzleJ` Identity Resolved (`VERIFIED`):**
   - Not Jirachi or Unown — `PuzzleJ` (`0447.luau`) is the **Purple King's Jewel** matching-pillar puzzle in **Desert Castle Ruins (`chunk32`)**, part of the 4-Jewel quest (`RJO`/`GJO`/`PJO`/`BJO`) unlocking **Victini** in `chunk34`.
5. **Why `RotomGBC.Interaction.DPad` Is Disabled (`VERIFIED`):**
   - `DPad` (`0443.luau`) is commented out in `Interaction` (`0442.luau` L4, L24, L45) because `Events.onHauntedGameBoyClicked` (`0647.luau` L6189–6200) **skips the entire playable GBC minigame on touch devices** (`if not Utilities.isTouchDevice() then`) and jumps directly to the Lv. 25 wild Rotom encounter.
6. **`VoltorbFlip` Is Unused, Unintegrated & Fatally Bugged (`VERIFIED`):**
   - Standalone Buildthomas (2013/2016) demo in `ServerStorage.Stuff.VoltorbFlip` with zero `_p`/`PlayerData` hooks and a fatal type-comparison bug (`tile.Image == Backfaces[false]`, string vs table, `0458.luau` L241 & L351) that prevents flipping any tile.
7. **Hidden Decoy Alt Formes in `Todo.UpdateLog` (`VERIFIED`):**
   - Commented internal developer notes (`0470.luau` L9, L24–26) document intentionally planted fake alt formes (`Dark Palkia`, `Red Umbreon`, `Blue Victini`, `Dark Ice Ho-Oh`) alongside historical anti-exploit/bug notes.

---

## 1. Underground / Underwater Mining Minigame (UMV)

**Scripts Audited:**
- `ServerScriptService.ServerModules.MiningService` (`0058.luau`, 316 lines)
- `ServerScriptService.ServerModules.MiningService.Items` (`0059.luau`, 494 lines)
- `ServerStorage.RuntimeModules.Mining` (`0445.luau`, 933 lines)
- **Cross-References:** `PlayerDataService` (`0061.luau` L551–557, L2817–2921), `Misc` (`0054.luau` L117–200), `PlayerEvents` (`0056.luau` L84–86), `Plugins.Events` (`0647.luau` L3375–3599), `Data.Chunks` (`0105.luau` L1412–1422), `src.Assets` (`0474.luau`).

### 1.1 Entry Requirements, Submarine Welding & Battery Economy

- **Location & Entry NPC (`VERIFIED`):** Accessed via `SubmarineGuide` inside `DomeLab` (Lagoona Lake, `chunk9`; `0647.luau` L3375–3599). `onBeforeEnter_DomeLab` preloads the `Mining` runtime module (`L3376`). Players must save (`_p.Menu:saveGame()`, L3561/L3583) before diving into chunk `'mining'` (`Lagoona Trenches`, music `323075164`, `0105.luau` L1412–1422).
- **First Dive vs. Paid Dives (`VERIFIED`):**
  - **Free Test Drive:** Before `completedEvents.TestDriveUMV`, `rideUMV(true)` triggers `PlayerEvents.TestDriveUMV` (`0056.luau` L84–86), calling `PlayerData:diveInternal()` with no battery cost or `DamBusted` check.
  - **Standard Dive:** `PlayerData:dive()` (`0061.luau` L2909–2913) enforces `_f.Context == 'adventure'` and `completedEvents.DamBusted`, then deducts `1` `umvbattery` (Key Item pouch 5, `countBatteries` L2817–2821) before calling `diveInternal()`, which instantiates `self.mineSession = _f.MiningService:new(self)` and returns `mineSession:next()` (L2901–2907).
- **Submarine Welding (`VERIFIED`):** `MiningSystem:ToggleSubmarine(true)` (`0445.luau` L614–649) invokes RemoteFunction `ToggleSubmarine` (`0054.luau` L117–200), which clones `ServerStorage.Models.Misc.UMVModel`, welds it to the player's character (R6 Torso or R15 UpperTorso), returns the propeller `Motor` weld + bubble `ParticleEmitter`, and sets `pd.mineSession = nil` (destroying the session) when toggling `false` (`0054.luau` L195–199).
- **Battery Drain & Session Cap (`VERIFIED`):**
  - Client starts at `BatteryLevel = 100` (`0445.luau` L574, L902).
  - Walking drains **-1 battery per 9 steps** via `_p.WalkEvents:bindToStep('UMV', function() self:DecrementBattery(1) end, 9)` (`0445.luau` L619).
  - Completing each mining wall drains **-6 battery** via `MiningSystem:DecrementBattery(6)` (`0445.luau` L444).
  - Server enforces `MAX_MINES_PER_SESSION = 17` (`0058.luau` L4, derived from $\lceil 100 / 6 \rceil = 17$). If a client calls `nextDig` beyond 17 digs (`self.mineCount > MAX_MINES_PER_SESSION`, L39–41), the server silently generates a wall containing **0 items and only iron obstacles** (`-- todo: snitch`).
  - Line 8 of `0058.luau` preserves a commented-out legacy developer table: `--local infiniteDives = {tbradm=true,lando64000=true,zombie7737=true,Srybon=true,MySixthSense=true,chrissuper=true}`.
- **Modded Developer Product Discrepancy (`VERIFIED`):**
  - Client `MiningSystem:BuyBatteries()` (`0445.luau` L768–842) advertises 3 bundles (`UMV1` = 1 battery / 5 R\$, `UMV3` = 3 batteries / 11 R\$, `UMV6` = 6 batteries / 18 R\$; icons `323405182`, `323405557`, `323595992`).
  - Server `PlayerData:onDevProductPurchased` (`0061.luau` L551–557) awards **6 `umvbattery` items for ALL THREE products** (`UMV1`, `UMV3`, and `UMV6`).

### 1.2 Wall Spawning, Grid Dimensions, Durability & Tools

- **MinePoint Spawning (`VERIFIED`):** `MiningSystem:Enable` spawns **5** animated `WallSparkle` `MinePoint`s on `Wall` parts in the `mining` chunk (`0445.luau` L521–545, L857–859). Clicking within **2 studs** of a `MinePoint` and **9 studs** of `HumanoidRootPart` (20-stud camera raycast ignoring character & `Plant`, L866–870) relocates that `MinePoint` and launches `startMining()`.
  - **Bug — Inverted Wall Weighting (`VERIFIED`):** Both `MinePoint:Relocate` (L550) and `MiningSystem:CreateMinePoint` (L610) pick a wall via `Utilities.weightedRandom(Walls, function(wall) return 10/wall.Width end)`, making narrower walls *more* likely to receive sparkles instead of proportional to width.
  - **Bug — Array Mutation During `pairs` Cleanup (`VERIFIED`):** `MiningSystem:Resurface` (L656–658) iterates `for _, mp in pairs(self.MinePoints) do mp:Destroy() end`, while `MinePoint:Destroy()` (L559–563) calls `table.remove(MiningSystem.MinePoints, i)`, skipping indices and leaking `MinePoint` sparkle loops across sessions.
  - **Minor Typo (`VERIFIED`):** Quit confirmation dialog (`0445.luau` L914) reads `"Your UVM battery will be lost."` (`UVM` instead of `UMV`).
- **Grid Dimensions & Rock Depth (`VERIFIED`):**
  - Grid size is **`14 × 10`** (140 tiles; `0058.luau` L154, L167–176; `0445.luau` L232–252).
  - Spritesheet: `rbxassetid://499485954` (32×32 tiles; rock durability layers `1..6` mapped at column `X = 17`, rows `Y = {2, 3, 5, 6, 7, 9}`; `0445.luau` L8–10, L249).
  - **Object Generation (`0058.luau` L43–62):**
    1. Rolls `math.random(2, 4)` buried items using `Utilities.weightedRandom(items, function(i) return i.Chance^1.2 end, PlayerData:random)`. Each item is rotated `math.random(0, 3)` times 90° clockwise (`BuriedObject:Rotate`, L124–140) and attempted up to **3** random non-overlapping placements (`TryAddBuriedObject`, L48–50, L180–189; exact bitmask overlap check in `BuriedObject:Overlaps`, L96–122).
    2. `MiningGrid:GenerateGrid()` (L165–178) sets `difficulty = #self.BuriedItems` (actual placed item count, typically `2..4`). Every cell starts at `v = math.random(3) * 2` $\in \{2, 4, 6\}$; if `difficulty == 3`, each cell has a `1/3` chance of `+2` (capped at `6`); if `difficulty == 4`, each cell has a `1/2` chance of `+2` (capped at `6`).
    3. Rolls `math.random(4, 6)` indestructible iron blocks using linear `i.Chance` (L54–62), rotated `0..3` times, up to 3 placement attempts each.
- **Wall Collapse Meter (`VERIFIED`):**
  - Maximum stability = **`50` Hits** (`0445.luau` L86, L268–270; `0058.luau` L216). Progress bar fills `(50 - Hits) / 50`. Reaching `Hits <= 0` collapses the wall (1s vertical curtain drop + screen rumble, `0445.luau` L401–437), unless all buried non-iron items were already uncovered (`dugAll = true`, L388–393).
- **Tools — Drill vs. Dynamite (`VERIFIED`):**
  - Visually themed as **Drill** and **Dynamite** (not Pickaxe/Hammer), sharing identical `toolHitPatterns` on server (`0058.luau` L7) and client (`0445.luau` L11):

| Tool ID | Name & Icon Asset | Stability Cost | 3×3 Damage Matrix (`[oy][ox]`) | Total Max Damage | Visual FX (`0445.luau` L272–325) |
|---|---|---|---|---|---|
| `1` | **Drill** (Blue, `rbxassetid://322852227`) | **1** Hit | `{{0, 1, 0}, {1, 2, 1}, {0, 1, 0}}` | 6 rock layers (center -2, 4 orthogonal -1) | 0.1s rumble (`0.01` amp), 10 grey rock particles |
| `2` | **Dynamite** (Red, `rbxassetid://322852292`) | **2** Hits | `{{1, 2, 1}, {2, 2, 2}, {1, 2, 1}}` | 14 rock layers (center & orthogonal -2, 4 corners -1) | 0.2s rumble (`0.02` amp), 10 red→yellow explosion particles |

- **Iron Splash-Blocking Rule (`VERIFIED`):** When clicking `(x, y)`, center damage is applied first. If `Grid[x][y] == 0` AND `IsIronAt(x, y)` is true, **all 8 surrounding splash hits are cancelled** (`0058.luau` L221–233; `0445.luau` L331–347). Hitting an iron cell while rock remains above it (`Grid[x][y] > 0` after the center hit) still deals normal splash damage.

### 1.3 Complete Mining Loot, Iron & Fossilized Egg Tables (`VERIFIED`)

`ServerScriptService.ServerModules.MiningService.Items` (`0059.luau`) defines **54** loot entries, **7** iron obstacle shapes, and **4** Fossilized Egg species. Because `MiningService:generate()` (`0058.luau` L44) weights items by `Chance^1.2`:
- Linear weight sum: $\sum w_i = 295$
- Actual selection weight sum: $\sum w_i^{1.2} = 450.360716$
- Each mine attempts `2..4` draws (mean `3.0` draws; rare placement failure if 3 random tries overlap).

#### Category Rollup (`VERIFIED` from `0059.luau` + `0058.luau` L44)

| Category | Item Count | Linear Weight Sum | Linear % | Actual `Chance^1.2` Sum | Actual Draw % |
|---|---:|---:|---:|---:|---:|
| Shards (`greenshard`..`yellowshard`) | 4 | 88 | 29.83% | 163.2929 | **36.26%** |
| Utility / Held / Treasure Stones & Items | 15 | 87 | 29.49% | 126.4387 | **28.07%** |
| Evolution Stones (Leaf/Fire/Water/Thunder/Moon/Sun) | 6 | 48 | 16.27% | 72.7544 | **16.15%** |
| Fossils (11 species) | 11 | 37 | 12.54% | 47.8190 | **10.62%** |
| Arceus Plates (17 types) | 17 | 33 | 11.19% | 37.7583 | **8.38%** |
| Fossilized Egg (`IsEgg = true`) | 1 | 2 | 0.68% | 2.2974 | **0.51%** |
| **Total** | **54** | **295** | **100.00%** | **450.3607** | **100.00%** |

#### Full 54-Item Loot Table (`0059.luau` L3–434)

*Shape notation: `W×H` bounding box; `Solid` = all cells occupied (`OccupiedSlots == nil`), otherwise row-by-row `x`/`o` mask.*

| # | `ItemId` / Type | Lines | `Chance` | `Chance^1.2` | Actual %/Draw | Size | Sheet Pos | Shape / Occupied Cells (`x`=filled, `o`=empty) |
|---:|---|---|---:|---:|---:|---|---|---|
| 1 | `greenshard` | L244–253 | 22 | 40.8232 | 9.06% | 4×3 | (13,19) | `xxxx / xxxx / xxox` (11 cells) |
| 2 | `redshard` | L254–263 | 22 | 40.8232 | 9.06% | 3×3 | (17,19) | `xxx / xxo / xxx` (8 cells) |
| 3 | `blueshard` | L264–273 | 22 | 40.8232 | 9.06% | 3×3 | (20,19) | `xxx / xxx / xxo` (8 cells) |
| 4 | `yellowshard` | L274–283 | 22 | 40.8232 | 9.06% | 4×3 | (23,19) | `xoxo / xxxo / xxxx` (9 cells) |
| 5 | `lightclay` | L401–411 | 10 | 15.8489 | 3.52% | 4×4 | (5,26) | `xoxo / xxxo / xxxx / oxox` (11 cells) |
| 6 | `hardstone` | L417–421 | 10 | 15.8489 | 3.52% | 2×2 | (24,25) | Solid (4 cells) |
| 7 | `leafstone` | L10–20 | 8 | 12.1257 | 2.69% | 3×4 | (23,1) | `oxo / xxx / xxx / oxo` (8 cells) |
| 8 | `firestone` | L21–25 | 8 | 12.1257 | 2.69% | 3×3 | (26,1) | Solid (9 cells) |
| 9 | `waterstone` | L26–35 | 8 | 12.1257 | 2.69% | 3×3 | (29,1) | `xxx / xxx / xxo` (8 cells) |
| 10 | `thunderstone` | L36–45 | 8 | 12.1257 | 2.69% | 3×3 | (19,5) | `oxx / xxx / xxo` (7 cells) |
| 11 | `moonstone` | L46–54 | 8 | 12.1257 | 2.69% | 4×2 | (22,5) | `oxxx / xxxo` (6 cells) |
| 12 | `sunstone` | L55–64 | 8 | 12.1257 | 2.69% | 3×3 | (26,4) | `oxo / xxx / xxx` (7 cells) |
| 13 | `revive` | L65–74 | 8 | 12.1257 | 2.69% | 3×3 | (29,4) | `oxo / xxx / oxo` (5 cells) |
| 14 | `everstone` | L141–145 | 8 | 12.1257 | 2.69% | 4×2 | (19,11) | Solid (8 cells) |
| 15 | `ironball` | L396–400 | 8 | 12.1257 | 2.69% | 3×3 | (24,22) | Solid (9 cells) |
| 16 | `heartscale` | L132–140 | 7 | 10.3304 | 2.29% | 2×2 | (17,11) | `xo / xx` (3 cells) |
| 17 | `ovalstone` | L412–416 | 7 | 10.3304 | 2.29% | 3×3 | (13,26) | Solid (9 cells) |
| 18 | `starpiece` | L80–89 | 4 | 5.2780 | 1.17% | 3×3 | (22,7) | `oxo / xxx / oxo` (5 cells) |
| 19 | `damprock` | L90–99 | 4 | 5.2780 | 1.17% | 3×3 | (25,7) | `xxx / xxx / xox` (8 cells) |
| 20 | `icyrock` | L100–110 | 4 | 5.2780 | 1.17% | 4×4 | (28,7) | `oxxo / xxxx / xxxx / xoox` (12 cells) |
| 21 | `heatrock` | L111–120 | 4 | 5.2780 | 1.17% | 4×3 | (23,10) | `xoxo / xxxx / xxxx` (10 cells) |
| 22 | `smoothrock` | L121–131 | 4 | 5.2780 | 1.17% | 4×4 | (9,26) | `ooxo / xxxo / oxxx / oxoo` (8 cells) |
| 23 | `rarebone` | L231–243 | 4 | 5.2780 | 1.17% | 3×6 | (29,13) | `xxx / oxo / oxo / oxo / oxo / xxx` (10 cells) |
| 24 | `rootfossil` (Lileep) | L284–295 | 4 | 5.2780 | 1.17% | 5×5 | (27,19) | `xxxxo / xxxxx / xxoxx / oooxx / ooxxo` (17 cells) |
| 25 | `skullfossil` (Cranidos) | L296–306 | 4 | 5.2780 | 1.17% | 4×4 | (1,22) | `xxxx / xxxx / xxxx / oxxo` (14 cells) |
| 26 | `armorfossil` (Shieldon) | L307–317 | 4 | 5.2780 | 1.17% | 5×4 | (5,22) | `oxxxo / oxxxo / xxxxx / oxxxo` (14 cells) |
| 27 | `domefossil` (Kabuto) | L318–328 | 4 | 5.2780 | 1.17% | 5×4 | (10,22) | `xxxxx / xxxxx / xxxxx / oxxxo` (18 cells) |
| 28 | `helixfossil` (Omanyte) | L329–339 | 4 | 5.2780 | 1.17% | 4×4 | (15,22) | `oxxx / xxxx / xxxx / xxxo` (14 cells) |
| 29 | `clawfossil` (Anorith) | L340–350 | 4 | 5.2780 | 1.17% | 5×4 | (19,22) | `xxxoo / xxxxo / oxxxx / oooxx` (13 cells) |
| 30 | `coverfossil` (Tirtouga) | L351–362 | 4 | 5.2780 | 1.17% | 5×5 | (23,28) | `oxxxx / xxxxx / xxxxx / xxxxx / ooxxo` (21 cells) |
| 31 | `plumefossil` (Archen) | L363–367 | 4 | 5.2780 | 1.17% | 4×4 | (29,24) | Solid (16 cells) |
| 32 | `oddkeystone` | L4–9 | 3 | 3.7372 | 0.83% | 4×4 | (19,1) | Solid (16 cells) |
| 33 | `maxrevive` | L75–79 | 2 | 2.2974 | 0.51% | 3×3 | (19,8) | Solid (9 cells) |
| 34–49 | 16 Arceus Plates (`insect`, `dread`, `zap`, `fist`, `flame`, `sky`, `meadow`, `earth`, `icicle`, `toxic`, `mind`, `stone`, `iron`, `spooky`, `splash`, `pixie`) | L146–230 (excl. L156–160) | 2 each | 2.2974 each | 0.51% each (8.16% combined) | 4×3 | (1..25, 13..19) | Solid (12 cells each) |
| 50 | `jawfossil` (Tyrunt) | L368–379 | 2 | 2.2974 | 0.51% | 5×5 | (28,28) | `oxxxx / oxxxx / xxxxx / xxxxx / oxxoo` (20 cells) |
| 51 | `sailfossil` (Amaura) | L380–384 | 2 | 2.2974 | 0.51% | 4×4 | (13,29) | Solid (16 cells) |
| 52 | **Fossilized Egg** (`IsEgg=true`) | L422–433 | 2 | 2.2974 | 0.51% | 5×5 | (17,26) | `xxxxx / xxxxx / xxxxx / xxxxx / xxxoo` (23 cells) |
| 53 | `dracoplate` | L156–160 | **1** | 1.0000 | **0.22%** | 4×3 | (9,13) | Solid (12 cells) — *half the weight of all other 16 plates!* |
| 54 | `oldamber` (Aerodactyl) | L385–395 | **1** | 1.0000 | **0.22%** | 4×4 | (1,26) | `xxxo / xxxx / xxxx / oxxx` (14 cells) |

#### Indestructible Iron Obstacles (`0059.luau` L443–485; Linear Weight Sum = 12)

| # | Shape | Lines | `Chance` | Linear % | Size | Sheet Pos | Mask |
|---:|---|---|---:|---:|---|---|---|
| 1 | S-tetromino | L444–452 | 2 | 16.67% | 3×2 | (27,11) | `oxx / xxo` |
| 2 | 2×2 square | L453–456 | 2 | 16.67% | 2×2 | (30,11) | Solid |
| 3 | 4×2 rect | L457–460 | 1 | 8.33% | 4×2 | (1,30) | Solid |
| 4 | Z-tetromino | L461–468 | 2 | 16.67% | 3×2 | (5,30) | `xxo / oxx` |
| 5 | T-tetromino | L469–476 | 2 | 16.67% | 3×2 | (8,30) | `xxx / oxo` |
| 6 | 3×3 square | L477–480 | 1 | 8.33% | 3×3 | (26,25) | Solid |
| 7 | 4×1 bar | L481–484 | 2 | 16.67% | 4×1 | (1,32) | Solid |

#### Fossilized Egg Pool & Fossil Revival (`VERIFIED`)

- **Fossilized Egg Pool (`0059.luau` L487–492; rolled linearly in `0058.luau` L255):**
  - **`Togepi`**: weight **85** (85.0% of eggs; **0.4336%** per item draw)
  - **`Uxie`**: weight **5** (5.0% of eggs; **0.0255%** per item draw)
  - **`Mesprit`**: weight **5** (5.0% of eggs; **0.0255%** per item draw)
  - **`Azelf`**: weight **5** (5.0% of eggs; **0.0255%** per item draw)
- **Revival Rules (`PlayerDataService` `0061.luau` L2823–2899; `Events` `0647.luau` L3378–3489):**
  - Fossilized Eggs are created with `{egg = true, fossilEgg = true}` (`0058.luau` L254–258; serialized as a 1-bit flag in `ServerPokemon` v3+, `0060.luau` L1295, L1401–1403) and **cannot advance egg cycles until revived** by `FossilReviver` in `DomeLab` (`PlayerData:reviveFossil(partyIndex)` sets `p.fossilEgg = nil`, `0061.luau` L2894–2899).
  - Standard fossils revive via `PlayerData:reviveFossil(itemId)` (`0061.luau` L2823–2893) at **Level 10** with boosted **`shinyChance = 20000`** (note: standard is 4096, so 20000 is *rarer* or capped — check shiny roll semantics in battle/pokemon dossier; exact parameter is `shinyChance = 20000` at L2835).

### 1.4 Server Replay Verification & Awarding (`VERIFIED`)

- Client records every click in `BitBuffer` `self.hBuf`: **1 bit** (`Tool == 2`), **4-bit unsigned `x`**, **4-bit unsigned `y`** (`0445.luau` L327–329; 9 bits per click), and submits `self.hBuf:ToBase64()` via `PDS:finishDig` (`0445.luau` L398; `0061.luau` L2918–2921).
- Server `MiningGrid:Finish(PlayerData, str)` (`0058.luau` L207–313):
  1. Guards single execution via `if self.finished then return end; self.finished = true` (L208–209).
  2. Replays clicks from `str` inside `pcall` until `hits >= 50` (early exits cleanly on BitBuffer EOF when client finished with `dugAll`, L213–235), enforcing identical `toolHitPatterns` and `IsIronAt` splash-blocking.
  3. Checks every non-iron `BuriedItem`: if every occupied cell has `grid[gx][gy] == 0`, awards either a Fossilized Egg (to `party` if `< 6`, else `PC_sendToStore`, L252–265) or bag item via `PlayerData:addBagItems` (L267–269).
  4. Immediately spawns an autosave (`PlayerData:saveGame(PlayerData.lastSaveEtc)`, L275–279).
  5. Returns grammar-formatted `msg1` (`"Obtained ..."` / `"No items were found..."`) and optional `msg2` (`"Sent the Fossilized Egg to the PC."`, L281–312).

---

## 2. Poké Ball Stamps / Capsule System

**Scripts Audited:**
- `ServerStorage.RuntimeModules.PBStamps` (`0449.luau`, 921 lines)
- `ServerStorage.RuntimeModules.PBStamps.StampData` (`0450.luau`, 461 lines)
- **Cross-References:** `SDriver` (`0085.luau` L107), `PlayerDataService` (`0061.luau` L568–579, L2724–2790, L2924–3109, L3848–3857, L4060–4075), `ServerPokemon` (`0060.luau` L1370–1381, L1489–1502), `Battle.Sprite` (`0661.luau` L511–662, L832–842), `Plugins.Events` (`0647.luau` L12012–12084), `PlayerEvents` (`0056.luau` L245–250).

### 2.1 Dual-Context Loading & Shop Flow (`VERIFIED`)

- `PBStamps` is loaded on **both server** (`SDriver` `0085.luau` L107: `_f.PBStamps = require(storage.RuntimeModules.PBStamps)(_f)`) **and client** (`Events.onBeforeEnter_PBStampShop`, `0647.luau` L12014 in Fluoruma City `chunk39`).
- **Shop NPC (`0647.luau` L12012–12084):** Intro event `PBSIntro` explains stamps and promises **"three free spins"** (L12041, L12067), but `PlayerEvents.PBSIntro` (`0056.luau` L245–250) actually executes `PlayerData:addStampSpins(100)` (**+100 spins** — modded payout!). Afterwards, the clerk offers `Spin` (`stamps:openSpinner()`), `Apply Stamps` (chooses non-egg party Pokémon -> `stamps:openInventory(bmap, slot)`), or `Cancel`.

### 2.2 Spinner Mechanics, Tier Odds & `uPBSpins` Sync (`VERIFIED`)

- **RNG (`PBStamps.getRandomStamp`, `0449.luau` L40–78):** Called server-side by `PlayerData:spinForStamp()` (`0061.luau` L2975–2989) using `PlayerData:random2` (and client-side with `math.random` solely for cosmetic filler icons on the spinning reel, L115–116):
  - **Tier Roll (`tr = rand(100)`):**
    - `1..3` → **Tier 5 (Legendary): 3%** (card base RGB `127, 0, 0`)
    - `4..9` → **Tier 4 (UltraRare): 6%** (card base RGB `219, 189, 101`)
    - `10..19` → **Tier 3 (Rare): 10%** (card base RGB `107, 17, 216`)
    - `20..52` → **Tier 2 (Uncommon): 33%** (card base RGB `32, 63, 216`)
    - `53..100` → **Tier 1 (Common): 48%** (card base RGB `21, 198, 27`)
    - *(Note: all tier card colors are post-processed at L35–38 via `HSV(h, s*0.7, min(1, v*1.2))`.)*
  - **Quantity Roll (`qr = rand(100)`):** `1..5` → **×3 (5%)**; `6..20` → **×2 (15%)**; `21..100` → **×1 (80%, stored as `nil`)**.
  - **Style Roll (`L64`):** `style = rand(4)` (uniform 25% across Styles 1–4).
    - **Unused Style 5 (`VERIFIED`):** `styleIcons` (`0449.luau` L14–23) extracts **5** icons (`i = 0..4`) from `rbxassetid://673676504`, and a comment in `Events.luau` (`0647.luau` L12022–12026) lists 5 intended styles: `Fountain, Explode, ExplodeWave, Swirl, Rise`. Only styles `1..4` are rolled or implemented in `Battle.Sprite` — **`Rise` (Style 5) was never implemented**.
- **Wheel Physics & Live Sync (`0449.luau` L476–652):**
  - Fetches initial spin count via `PDS:nSpins` (L477) and binds event **`uPBSpins`** (L480–482; unbound on close at L652) so server Robux purchases push updated spin totals live into the animated 3-digit odometer (`setNumSpins`, L426–474).
  - Reel scrolls continuously at `SPIN_SPEED = 2.3` tiles/sec (`L11`). Clicking `Use Spin` sets `stop = true` (L369); after `et >= 0.3` and `spins >= 1`, client decrements display, calls `PDS:spinForStamp` (L604), switches to constant deceleration `-SPIN_DECEL = -0.4` tiles/sec² (L608; braking time $t = 2.3 / 0.4 = 5.75\text{ s}$), predicts resting index `wr` (L611–619), and injects `wonStamp` into the strip when tile `i == wr` spawns (L529). Upon stopping (`pos == ep`), the winning tile zooms `1.5×` to center screen and prints `"You got ...!"` (L540–578).
- **Modded Buy-Spins Payout Discrepancy (`VERIFIED`):**
  - Comments (`0449.luau` L251–253) list original draft pricing (`1/5/10` rolls = `10/45/85 R$`); UI displays (`L275–277`) **`1 spin (8 R$)` (`PBSpins1`), `5 spins (35 R$)` (`PBSpins5`), `10 spins (65 R$)` (`PBSpins10`)**; server `PlayerData:onDevProductPurchased` (`0061.luau` L568–579) grants **`5 / 10 / 50` spins** respectively!

### 2.3 Complete StampData Catalog (`0450.luau`, `VERIFIED`)

- **Color Palette (`pColors`, L7–29 — 20 entries):** `1:Maroon (107,0,0)`, `2:Red (255,0,0)`, `3:Orange (255,106,0)`, `4:Tan (211,162,110)`, `5:Brown (99,64,27)`, `6:Yellow (255,216,0)`, `7:Gold (206,174,82)`, `8:Green (0,255,0)`, `9:DarkGreen (0,151,14)`, `10:SkyBlue (0,255,255)`, `11:Cyan (0,174,200)`, `12:NavyBlue (0,0,110)`, `13:Purple (78,0,255)`, `14:Magenta (159,0,255)`, `15:Pink (255,0,255)`, `16:Grey (125,125,125)`, `17:White (255,255,255)`, `18:Black (0,0,0)`, `19:NoColor (255,255,255)`, `20:Rainbow (255,255,255)`.
- **Pool Sizes & Per-Spin Drop Probabilities (`VERIFIED`):** Across **2 spritesheets** (`33` defined slots, **`31` active** + **`2` disabled**), there are **208 `(particle, color)` variants** × **4 styles** = **832 distinct stamps**:

| Tier | Name | Tier Roll % | Variants in Pool | % per `(Particle, Color)` | % per Exact `(Particle, Color, Style)` |
|---:|---|---:|---:|---:|---:|
| 1 | Common | 48% | 57 | 0.8421% | 0.2105% |
| 2 | Uncommon | 33% | 46 | 0.7174% | 0.1794% |
| 3 | Rare | 10% | 42 | 0.2381% | 0.0595% |
| 4 | UltraRare | 6% | 40 | 0.1500% | 0.0375% |
| 5 | Legendary | 3% | 23 | 0.1304% | 0.0326% |
| **Total** | — | **100%** | **208** | — | *(832 total stamps)* |

- **Spritesheet 1 (`Id = 677876100`, L32–326, 25 slots, 5×5 grid of 200×200px):**
  1. `Bubble`: C(SkyBlue, Cyan, NavyBlue), R(Purple), UR(Gold), L(Rainbow)
  2. `Bone`: U(Grey), R(Tan), UR(Maroon, Gold)
  3. `Bug`: U(Grey), R(DarkGreen, NavyBlue), UR(Gold)
  4. `Confetti`: U(Red, SkyBlue, Green, Pink, Orange, Yellow, Purple), UR(Gold), L(Rainbow)
  5. `Feather`: C(Grey), U(SkyBlue), R(Magenta), UR(Gold), L(Rainbow)
  6. `Flame`: C(Orange, Yellow), U(Red), R(NavyBlue, SkyBlue), UR(Gold), L(Rainbow)
  7. `Leaf`: C(DarkGreen, Brown), U(Yellow, Orange), R(Red), UR(Gold, Pink), L(Rainbow)
  8. `Orb`: C(Red, Green, SkyBlue, Orange, Yellow, Purple), U(Maroon, Cyan, Pink), R(NavyBlue), UR(Gold), L(Rainbow)
  9. `Lightning`: C(Yellow), R(Cyan, NavyBlue, Maroon), UR(Pink, Gold), L(Rainbow)
  10. `Note`: C(Red, Green, SkyBlue, Orange, Yellow, Purple, Black), U(DarkGreen, NavyBlue, Pink), UR(Gold), L(Rainbow)
  11. `Radioactive`: U(Yellow, Black, Purple), R(NavyBlue, Green), UR(Pink, Gold), L(Rainbow)
  12. `Toxic`: U(Yellow, Black, Purple), R(NavyBlue, Green), UR(Pink, Gold), L(Rainbow)
  13. **`Sand` (DISABLED, L185–190):** `Colors = {}` (`-- Tan = Uncommon` commented out; unobtainable)
  14. `Skull`: R(Tan, Grey), UR(Maroon, NavyBlue, Magenta, Pink), **L(Gold, Rainbow)** *(only non-Rainbow/non-NoColor Legendary: Gold Skull!)*
  15. `Smoke`: C(Grey), U(Tan), R(Maroon, NavyBlue, DarkGreen), UR(Gold), L(Rainbow)
  16. `Snowflake`: C(White, SkyBlue), U(Cyan, NavyBlue), R(Maroon), UR(Pink, Gold), L(Rainbow)
  17. `Water`: C(NavyBlue, Cyan), U(SkyBlue), R(Purple, DarkGreen), **UR(Pink, Gold, Rainbow)** *(quirk: Rainbow Water is Tier 4 UltraRare, not Tier 5 Legendary!)*
  18. `Ghost`: R(Purple, NavyBlue, Maroon, Green), UR(Cyan, Pink, Gold), L(Rainbow)
  19. `Atom`: U(Red, Cyan, Yellow)
  20. `Boulder`: C(Brown), UR(Gold)
  21. `Chip`: **L(NoColor)** *(special Legendary)*
  22. `Crystal`: C(SkyBlue, Green, Red), U(Purple, Yellow, Orange), R(NavyBlue, Maroon, Magenta), UR(Pink, Gold), L(Rainbow)
  23. `Flower`: C(Green, Cyan, Red, Yellow, Orange), R(Pink, Magenta), L(Rainbow)
  24. `Gear`: C(Grey), R(Cyan), UR(Gold)
  25. **`Cosmic` (DISABLED, L314–324):** `Colors = {}` (6 Uncommon colors — NavyBlue/Maroon/Purple/Magenta/Green/Yellow — all commented out; unobtainable)
- **Spritesheet 2 (`Id = 677876170`, L327–421, 8 slots):**
  1. `Shuriken`: U(Grey), R(Cyan), UR(Gold)
  2. `Star`: C(Red, Orange, Yellow, Green, SkyBlue, Purple), R(Pink, Gold), L(Rainbow)
  3. `Paw`: U(Brown), R(Gold)
  4. `Pok[e'] Ball`: **L(NoColor)** *(special Legendary)*
  5. `Ring`: C(Red, SkyBlue, Yellow, Green, Orange, Purple), R(Maroon, NavyBlue, DarkGreen), UR(Pink, Gold), L(Rainbow)
  6. `Spiral`: C(Red, Orange, Yellow, Green, Cyan, Purple), U(NavyBlue, Maroon), UR(Gold), L(Rainbow)
  7. `Twister`: C(Brown), U(Cyan), R(NavyBlue), UR(Maroon)
  8. `Heart`: C(Pink), U(Red, Orange, Yellow, Green, SkyBlue, Purple), UR(Gold), L(Rainbow)

### 2.4 Equipping, Send-Out Particle VFX, Persistence & Discovered Bugs (`VERIFIED`)

- **Slot Cap & Live Preview (`0449.luau` L664–917; `0061.luau` L3026):**
  - Free players get **1 stamp slot** per Pokémon; owners of GamePass `ThreeStamps` (`11020976`, `0474.luau`) get **3 slots** (locked slots show padlock icon `678162072`, L775–784).
  - `openInventory` mounts a temporary battle scene `bmap` (`FOV = 28`), instantiates `_p.Battle._SpriteClass` (`L689`), and runs live previews via `sprite:animSummon(1)` (`L726`, `L895`). Clicking `Done` commits via `PDS:setStamps(pokemonSlot, pStamps)` (`L909`).
- **Battle Send-Out VFX (`Battle.Sprite` `0661.luau` L511–662, L832–842):**
  - Inside `animSummon`, if `self.pokemon.pbs` is populated, `stampEmitter` spawns at `0.8 / speed` s with a `0.1s` stagger per equipped stamp (L833–841).
  - Each stamp emits **6** billboard `ImageLabel` particles (`200×200` cropped from `sheetId`, lifetime `0.7s`, fade-out over final `25%` of life, `color == 20` sets `rainbow = true` cycling `Color3.fromHSV(i/6, 1, 1)` across the 6 particles):
    - **Style 1 (`fountain`, L541–569):** Parabolic upward fountain burst (`h = 3..4` studs, `x = ±3` studs, `size = 0.6..1.1`).
    - **Style 2 (`explode`, L570–596):** Radial 3D outward burst (`radius = 4` studs, random spherical direction).
    - **Style 3 (`wave`, L597–628):** Horizontal ring expanding outward (`radius = 4.5` studs) with sinusoidal vertical wave (`sin(a*2π)`).
    - **Style 4 (`spiral`, L629–661):** Helical rising spiral (`height = 5` studs, `radius = 1.5..2.5` studs, `1.5` rotations).
- **Binary Serialization & Trade Stripping (`VERIFIED`):**
  - **Player Save v13+ (`0061.luau` L3848–3857, L4060–4075):** `stampSpins` (10-bit unsigned, max 999), `#pbStamps` (10-bit unsigned), then **24 bits per inventory stamp** (`sheet` 4b, `n` 5b, `color` 5b, `style` 3b, `quantity` 7b max 99).
  - **Pokémon Save v4+ (`0060.luau` L1370–1381, L1489–1502):** `count` (2-bit unsigned, `0..3`) + **17 bits per equipped stamp** (`sheet` 4b, `n` 5b, `color` 5b, `style` 3b).
  - **Trade Stripping Bug (`VERIFIED`):** `PlayerData:performTrade` (`0061.luau` L2724–2790) refunds outgoing Pokémon's stamps to the sender's inventory and strips incoming Pokémon's stamps when inserted into the party (`L2760`), **but omits `pokemon.stamps = nil` on the overflow-to-PC branch (`L2788–2790`)**, allowing stamps to transfer across players when a recipient's party is full!
- **Additional Bugs Found (`VERIFIED`):**
  - **`ed.name` Case Bug (`0449.luau` L100):** `PBStamps:getExtendedStampData` reads `ed.name` (lowercase) instead of `ed.Name` (as defined in `StampData`), always returning `nil` for `name`.
  - **UI Unequip Blind Spot (`0449.luau` L815–820):** Unequipping a stamp whose inventory quantity was `0` fails inside `pcall(unpack(stampButtonPairs[stamp.id]))` because `stampInventory` only sends stamps with `quantity > 0`; the unequipped stamp does not reappear in the scroll list until closing and reopening the menu.
  - **Zero-Quantity Persistence Bloat (`0061.luau` L3074):** `PlayerData:setStamps` decrements `pbStamps` quantities down to `0` without pruning zero-count entries, continuing to serialize them as 24-bit records.

---

## 3. Gym Puzzles & Special World Mechanics

### 3.1 `Gym3Puzzle` — Rosecove City Water Gym (`0439.luau`, 514 lines, `VERIFIED`)

- **Caller:** `Events.onBeforeEnter_Gym3` (`0647.luau` L5123–5270) runs 3 sequential pipe puzzles (`Puzzle1`, `Puzzle2`, `Puzzle3`), calling `Gym3Puzzle:AutoComplete(pm)` for any level already completed in `PlayerData.completedEvents`.
- **Activation & Overhead Camera (`ActivatePuzzle` L468–510, `moveCam` L45–69):** A `Heartbeat` loop watches `HumanoidRootPart` against `pm.ControlStand.Pad.Position` within `±2` studs in X and Z (L493). Stepping on the pad unbinds indoor camera and tweens to an overhead angled view (`Base.Position + (0, 57.6, -0.5)`, `FOV = 30`, `easeOutCubic`) and enables mouse controls; stepping off disables controls and returns to indoor camera (`FOV = 70`).
- **Piece Dragging & AABB Collision (`mouseDown` L313–422, `deselect` L293–307):**
  - Clicking `pm.WaterSupply.Faucet` triggers `fill()` (L327–329).
  - Clicking any `Draggable` piece inside `pm.Pieces` lifts its `Union` `+0.5` studs on Y (L342/L353), caches relative part offsets in `pieceCache`, projects mouse rays onto `planeY = Base.Position.Y + 1.5` (L357–363), clamps inside `Base` half-extents minus `1.5` studs (`clampPos`, L286–290), and resolves overlaps with other `3×3`-stud pieces via raycast + recursive axis-separation pushout **`bcast`** (`dx < 2.99 and dz < 2.99`, L386–406). Releasing snaps `Main` to the 3-stud grid (`xGridOffset`, `zGridOffset`, L298–304).
- **Water-Flow Simulation (`fill` L142–282):** Rotates `Faucet.Main` $2\pi$ rad (L160–164), spawns `Steel blue` non-colliding water blocks from `WaterSupply.Source` at `speed = 3` (1 tile per `1/3` s), and steps 3 studs per iteration using downward raycasts (`fporwif`, ignoring `Main` parts outside `pm.Pieces`/`pm.Receiver`, L172–180):
  - Empty slot → bends downward via cloned `WaterCorner` and terminates (L181–198).
  - `pm.Receiver` → extends 3 studs and calls `win(pm, false)` (L199–209).
  - Entry probe `(0, 1.5, -0.5)` below `planeY + 0.25` confirms pipe opening; exit probe `(0, 1.5, -2.5)` detects straight pipe (L212–220); otherwise lateral probes `(-1, 1.5, -1.5)` / `(+1, 1.5, -1.5)` animate 90° left or right turns (L223–272). Mismatched entry halts flow cleanly (L274–279).
- **Win Sequence (`win` L73–140):** Switches `Receiver` lights from `Bright red` to `Bright green` Neon, raises `PuzzleWater` **`+11` studs** over 5 seconds (`easeInOutCubic`), lifts all `FloatingObjects` (matching `WaterLevel`), enables `WaterParticles` emitters (accelerating upward, disabling at `a > 0.85`), animates any Humanoid NPCs on floats via `npc:new(obj):Animate()`, destroys `pm.Blockade`, and fires `PuzzleCompleted(currentLevel)`.

### 3.2 `Gym5` — Aredia City Ground Gym (`0446.luau`, 201 lines, `VERIFIED`)

- **Caller:** `Events.onLoad_gym5` (`0647.luau` L11292–11418).
- **2-Tier Excavation Progression (`activate` L162–193, `setLevel` L151–160):**
  - `level = 0`: Cannot dig.
  - `level = 1` (`completedEvents.G5Shovel`, granted by Miner Chuck): Digs `map.AllDirt`, cursor icon `rbxassetid://602001280` (40×40px, L24–28, L137–140).
  - `level = 2` (`completedEvents.G5Pickaxe`, granted by Miner Carson): Digs both `AllDirt` and `AllStone`, cursor icon `rbxassetid://602003755` (L29–33, L141–144).
- **Targeting & Dig Animation (`getTarget` L63–74, `removeBlock` L76–105, `mouseDown` L107–121):**
  - Range capped at **`MAX_DIST = 22` studs** from `Character.Head` (L8, L112). Falls back to 40-stud raycast ignoring transparent parts and `Accoutrement` if `mouse.Target` is blocked (L69–71).
  - While digging, applies `0.5×` speed multiplier (`Gym5_SpeedMultiplier`, L116–118) and shrinks the targeted block into the floor (`dif.Y < -6`), ceiling (`|dif.X|+|dif.Z| < 6 and dif.Y > 4`), or dominant horizontal face over `0.5s` before calling `block:Destroy()`.
- **Anti-Trap Surface Recall (`surfaceButton`, L35–61, L180–192):** A `Heartbeat` loop displays a `"Return to Surface"` button whenever `MasterControl.WalkEnabled` is true and `HumanoidRootPart.Position.Y < 80`, fading out and teleporting the player to `CFrame.new(-130, 83, 350)` facing `-Z` (180° Y).

### 3.3 `Gym6` — Fluoruma City Grass Gym (`0448.luau`, 735 lines, `VERIFIED`)

- **Caller:** `Events.onLoad_gym6` (`0647.luau` L12086–12192).
- **Carry Physics (`fruitTouched` L357–458, `activate` L460–530):**
  - Touching either a `Materials` wood-ball (`Main`, counter-weighted with per-part `BodyForce` = `mass * 196.2` on child planks, L484–517) or any `Fruit` child (`L520–527`) disables climbing and `RunningShoes`, plays `Carry`/`R15_Carry` animation, tweens the object over `0.7s` into an overhead arc, and welds it to `Right Arm` / `RightHand` (L422–434).
- **Wood Ball Bridge Building & Dropping (`woodUpdate` L132–152, `buildOrDrop` L215–355):**
  - While carrying a wood ball, `Heartbeat` checks distance to all remaining `BuildNode`s; within **9 studs** (L136–146), the bottom HUD button switches from grey `"Drop"` to orange `"Build"` (`RGB 234, 164, 60`).
  - Clicking **Build** destroys the node, matches wood-ball planks to target `Bridge` planks by `BrickColor.Number` (cloning if short, destroying extras), and launches each plank along a `0.7s` parabolic arc (`+5*sin(πa)` Y, `0.05s` stagger, L261–295) before setting `CanCollide = true`.
  - Clicking **Drop** faces away from `Bucket` if within 14 studs (L308–311) and arcs the wood ball back to the ground over `0.7s` (L336–348).
- **Fruit Aiming, Trajectory Preview & Throwing (`fruitUpdate` L71–129, `throwFruit` L154–212):**
  - Desktop renders a white Neon landing `disk` (`5×0.2×5`) and pooled `0.4`-stud Neon parabolic `dots` sampled every `0.05s` under gravity $g = 196.2\text{ studs/s}^2$ (`-98.1*t^2`, L109), with launch angle $\theta = 90^\circ - 45^\circ \cdot (dx/10)$ for $dx < 10$ else $45^\circ$ (L95/L185), capped at **`MAX_THROW_VELOCITY = 75` studs/s** (L23, L99, L200–202). Aiming at any part of `Bucket` auto-snaps target to `bucket.Main.Position + (0, 7, 0)` (L86–88, L165–167). Mobile (`Utilities.isTouchDevice()`) hides trajectory preview and throws on `TouchTap` (L450).
- **Pulley / Counterweight Drawbridge Kinematics (`0448.luau` L531–702):**
  - Polls every `0.5s` counting `Fruit` objects inside the `10×14×10` bounding box above `bucket.Main.Position` (`Y ∈ [bp.Y, bp.Y+14], |X-bp.X|<5, |Z-bp.Z|<5`, L682–691).
  - Whenever `nFruitInBasket` changes, `adjustCount` (L650–680) tweens a full 7-segment rope/knot/pulley geometry simulation: lowers `Drawbridge` around `Hinge` to angle `-0.1 * (newCount == 5 and 6 or newCount)` rad (`-0.1, -0.2, -0.3, -0.4, -0.6` rad), updates tangent rope segments `ropeL`/`ropeR`, translates `Knot` and Y-junction ropes `ropeKT`/`ropeKL`/`ropeKR` along `rPlane`, and lowers `Bucket` + `BucketRopes`.
  - At **`5` fruits**, destroys `map.LeaderGoalNub` and breaks the loop, permanently locking the drawbridge down so the player can cross to the Gym Leader (L694–697).

### 3.4 `PuzzleJ` — Purple King's Jewel Puzzle (`0447.luau`, 114 lines, `VERIFIED`)

- **Identity & Story Role (`VERIFIED`):** NOT Jirachi or Unown. Cross-referencing `Events.onLoad_chunk32` (`0647.luau` L11643–11670) and `InanimateInteract` (`0621.luau` L949–1111) proves `PuzzleJ` is the **Purple Jewel (`PJO`)** puzzle inside **Desert Castle Ruins (`chunk32`)**, one of the 4 King's Jewels (`Red/Green/Purple/Blue` = `RJO/GJO/PJO/BJO`, placed via `RJP/GJP/PJP/BJP` on `jewelStand`s) required to unlock **Victini** in `chunk34`! *(Note: `InanimateInteract.restartPuzzleJ` at `0621.luau` L987–989 is an empty stub because `#RestartPuzzleJ` clicks are intercepted directly inside `PuzzleJ`'s own `MouseDown` handler at L96–98.)*
- **Mechanics (`toggle` L50–88, `ray` L43–48, `MouseDown` L90–99, `restart` L23–41):**
  - Clicking any pillar in `puzzleModel` cycles its Y-height **`1 → 2 → 3 → 4 → 1`** (updating `Size` and `CFrame` to stay grounded) and recolors it across 4 `BrickColor`s: `1='Medium red'`, `2='Sand blue'`, `3='Sand red'`, `4='Grime'` (L9, L52–60).
  - Fires 4 orthogonal 2-stud whitelist rays (`±X`, `±Z`, L62–65). Any adjacent pillar matching `obj.Size.y` is collected into `downs`.
  - If `#downs > 0`, the clicked pillar and all matching orthogonal neighbors hop upward (`sin(πa)` over `0.5s`), sink into the floor (`-height*a` over `0.5/3.14 * height` s), and are destroyed (L66–83).
  - When `#model:GetChildren() == 0`, `win()` disconnects input, destroys `model`, and fires `puzzle.completed` (L16–21), which triggers `Events` to raise the Purple Jewel (`PJO`).
  - Clicking `#RestartPuzzleJ` sinks remaining pillars `-4` studs over `1s`, clones `backupModel` into `workspace.CurrentCamera`, and raises it `+4` studs over `1s` (L23–41).
- **Bugs Found (`VERIFIED`):**
  1. **Global Leaks:** `ray` (L43), `toggle` (L50), and `MouseDown` (L90) lack `local`, leaking into `_G`/environment.
  2. **Re-Entrant Restart Glitch:** `MouseDown` (L96–98) does not set `animating = true` during `restart()`, allowing concurrent clicks/restarts while the 2-second reset tween is running.

### 3.5 `AnchoredRig` — Forward-Kinematics Cutscene Engine (`0438.luau`, 149 lines, `VERIFIED`)

- **Purpose:** Client-side hierarchical forward-kinematics animator for anchored Roblox `Model`s (using `Main` or `Hinge` pivot parts, `indexModels` L24–48).
- **API:**
  - `rig:connect(model0, model1, orientToRoot)` (L50–68): Builds parent→child joint graph with local rest transform `rCF` (and optional `rCF1` root-aligned rotation frame when `orientToRoot == true`).
  - `rig:move(model, cf)` (L77–85): Recursively transforms a joint's BaseParts and all descendant joints via `resolveChildPose` (L70–75).
  - `rig:pose(jointName, cf, t, tfn)` (L95–115): Tweens (or snaps if `t == nil`) joint `jointName` to local CFrame `cf` with per-joint cancellation tokens (`model.thread`); passing `cf = nil` cancels active tweens.
  - `rig:poses(...)` (L117–129): Launches multiple `{jointName, cf, t, tfn}` poses concurrently and yields for `maxT`.
  - `rig:reset()` (L131–135) & `rig:destroy()` (L138–145).
- **Verified Callers Across Codebase (3):**
  1. **Kyogre Lighthouse Cutscene** (`Events.luau` `0647.luau` L4504–4876): Animates multi-joint Kyogre rising/diving at Rosecove Lighthouse.
  2. **Charmed Ekans Basket** (`Events.luau` `0647.luau` L11272–11290): Animates swaying segmented Ekans in Aredia City.
  3. **Victini Unsealing Cutscene** (`InanimateInteract` `0621.luau` L1057–1102): Animates `vicSeal` / Victini awakening in `chunk34`.

### 3.6 Ambient World Utility Scripts (`0409.luau` & `0437.luau`, `VERIFIED`)

- **`ServerStorage.MapChunks.chunk52.Union.Script` (`0409.luau`, 4 lines):** Active infinite `while true do wait() ... end` loop rotating its parent `Union` around the Y-axis by `+0.02` radians per tick (~0.6 rad/s at 30 Hz) in **Port Decca** (`chunk52`, `0105.luau` L1313–1324; `PARTIALLY VERIFIED` on exact visual mesh — likely a spinning sign/radar/emblem on a Port Decca building).
- **`ServerStorage.Models.BattleScenes.Gym1.Union.Script` (`0437.luau`, 4 lines):** Active infinite loop randomizing `script.Parent.Color = Color3.new(math.random(), math.random(), math.random())` every `2` seconds on a `Union` inside the **Gym 1 (Silvent City Electric Gym)** BattleScene (disco/neon stage light effect).

---

## 4. Embedded Minigames & Arcade

### 4.1 `RotomGBC` — Playable Gen 1 *Pokémon Yellow* Cutscene (`0440`–`0444`, `VERIFIED`)

**Scripts Audited (5):**
- `ServerStorage.RuntimeModules.RotomGBC` (`0440.luau`, 912 lines)
- `ServerStorage.RuntimeModules.RotomGBC.Gen1Font` (`0441.luau`, 48 lines)
- `ServerStorage.RuntimeModules.RotomGBC.Interaction` (`0442.luau`, 209 lines)
- `ServerStorage.RuntimeModules.RotomGBC.Interaction.DPad` (`0443.luau`, 137 lines)
- `ServerStorage.RuntimeModules.RotomGBC.TownCollision` (`0444.luau`, 24 lines)

**Trigger & Mobile Skip (`VERIFIED`):**
- Triggered as stage 6 (the final appliance) of the **Fortulose Manor (`chunk13`)** Haunted Mansion questline when clicking `GameBoy` in `HMBadBedroom` (`InanimateInteract.HauntedGameBoy` `0621.luau` L603–611 → `Events.onHauntedGameBoyClicked` `0647.luau` L6173–6218).
- **Critical Finding (`0647.luau` L6189–6200):** Wrapped inside **`if not Utilities.isTouchDevice() then`**! Mobile/tablet players completely bypass `RotomGBC` and go straight to the 3D Rotom leaping out of the Game Boy into the Lv. 25 wild battle (`Data.Chunks` `0105.luau` L540). This explains why `DPad` (`0443.luau`, a custom `tbradm` reskin of Roblox's built-in mobile D-pad using `rbxassetid://372181291`) is commented out in `Interaction` (`0442.luau` L4, L24, L45, L99–107) — rather than debugging touch support, mobile was bypassed entirely.

**Display, Typography & Audio Architecture (`VERIFIED`):**
- Renders a faithful `160×144` Game Boy Color virtual screen (`20×18` cells of `8×8` virtual pixels; aspect ratio `160/144 * 0.9` height, black bezel `RGB(24,24,24)`, off-white LCD `RGB(248,248,248)`, `0440.luau` L20–53).
- Preloads 7 spritesheets (`347174353` UI/battle sprites, `347174282`, `347416341/268/317/293` 4-quadrant Lavender Town map, `347416563` Red + Pikachu OW sprites, L5).
- Installs **`Gen1Font`** (`0441.luau`, sheet `rbxassetid://347419384`, 32×32 glyphs) supporting Gen 1 ligatures: `[n't]`, `[e']`, `['s]`, `[PK]`, `[MN]`, `[M]`, `[F]`, `[qty]`, `[right]`, `[down]`, `[:L]`, `[right_empty]`, `[End]`.
- Hides main Brick Bronze UI (`Utilities.backGui/gui/frontGui.Parent = nil`, L899–901; restored by `Utilities:layerGuis()` in `Events` L6199) and stacks Lavender Town music (`333249262`, L907).

**Overworld & "Unescapable Town" Mechanic (`0440.luau` L240–529, `0444.luau`):**
- `22×22` 16×16-pixel tile map of Lavender Town (`TownCollision` `0444.luau`, `0` = walkable, `1` = blocked). Player (Red) spawns at `(6, 11)` with Pikachu following 1 tile behind (`pikachuOffset = (1, 0)`), walking at `0.35s`/tile with synchronized 3-frame walk cycles and ZIndex layering (`L340–498`).
- **Unescapable Town Loop (`L368–470`, `L497`):** Walking toward the North, West, or South exits dynamically allocates tiled edge buffers (`extraMapBuffers.top/left/bottom`) and silently clamps coordinates to `X >= -4, Y ∈ [-2, 26]` (`L497`), creating a creepy infinite-corridor illusion around the town perimeter.
- **Trigger Tile:** Stepping on `(17, 11)` (the glitchy cave/Pokémon Tower entrance overlaid at `256/352, 144/352`, L275–283, L302, L499) launches the scripted battle (`battle()`, L795–885).

**Scripted Battle & Easter Eggs (`0440.luau` L535–885):**
- Pops Lavender Town music, stacks battle theme `358961364` (L796–797; comment L7 lists alternate `347258672`), flashes screen black 3×, slides silhouettes of **Wild Lv. 25 `ROTOM`** and Trainer Red in, and sends out **Lv. 42 `PIKACHU`** (`110/110` HP).
- **Controls (`Interaction` `0442.luau` L109–199):** Supports WASD / Arrow Keys / Gamepad D-Pad, Space / ButtonA / ButtonX confirm, plus direct mouse hover/click on the `20×18` cell grid (`getSelectionAt`, L87–97).
- **Battle Options:**
  - **`FIGHT`:** Displays 4 moves — `THUNDER` (`ELECTRIC`, **`8/10` PP**), `QUICK ATTACK` (`NORMAL`, `0/30` PP), `AGILITY` (`PSYCHIC`, `0/30` PP), `DOUBLE TEAM` (`NORMAL`, `0/15` PP) (L569–578). Selecting any `0`-PP move says `"No PP left for this move!"`. Selecting **`THUNDER`** says `"PIKACHU used THUNDER!"`, fades screen to black, pops music, destroys `gui`, and fires `FinishedSignal` (L592–617), returning to 3D Fortulose Manor for the real Rotom battle.
  - **`ITEM` (Helix Fossil Easter Egg, L628–646):** Bag contains a single item: **`HELIX FOSSIL`** (Twitch Plays Pokémon tribute). Selecting it triggers `"OAK: RED! This isn't the time to use that!"` (requires manual advance click via `_p.NPCChat.AdvanceSignal`).
  - **`RUN`:** Displays `"Can't escape!"` (L546–552).
  - **`[PK][MN]`:** Registered as an empty no-op `function() end` (L554).
- **Resource Leak (`VERIFIED`):** `onThunderClicked` (L592–617) never calls `interaction:disconnect()`, leaving 3 `UserInputService` listeners permanently connected (harmless since `currentContext == nil`).

### 4.2 `VoltorbFlip` — Unused, Broken Third-Party Prototype (`0458`–`0459`, `VERIFIED`)

**Scripts Audited (2):**
- `ServerStorage.Stuff.VoltorbFlip.GameScript` (`0458.luau`, 366 lines)
- `ServerStorage.Stuff.VoltorbFlip.GameScript.VoltorbFlip` (`0459.luau`, 174 lines)

- **Status & Provenance (`VERIFIED`):** **LEGACY / UNUSED / PROTOTYPE.** Written by **`Buildthomas (2013 + 2016)`** (header comments `0458.luau` L1–2, `0459.luau` L1–2) and parked inside `ServerStorage.Stuff.VoltorbFlip` (a standalone ScreenGui asset, never cloned or required by any game script). Contains zero references to `_p`, `_f`, `PlayerData`, `Network`, or game currency (uses local `totalScore` capped at `99999`, `0458.luau` L15, L308; hardcodes `VoltorbFlip.new(8, 150)` at L144, leaving `TODO: blowup animation` L275 and `TODO: point get animation` L283 unfinished).
- **Core Logic (`0459.luau`):** Generates a 5×5 board initialized to `1`s, places `voltorbAmount` (default `8`) `0`s randomly, then replaces remaining `1`s with `2` or `3` until `MaxScore >= scoreThreshold` (`150`), and computes per-row/column point sums and Voltorb counts. `flip(row, col)` multiplies `Score` by `1/2/3`, sets `Complete = true` when `Score == MaxScore`, or zeroes `Score` and returns `LOSE` on `0`.
- **Fatal Runtime Bug (`VERIFIED`):** `Backfaces` (`0458.luau` L22–25) stores **spritesheet tuple tables** (`{assetId, offset, size}`), NOT bare strings. Yet:
  - `flipTile` (`0458.luau` L241) checks `tile.Image == Backfaces[false]` (comparing a `string` against a `table` → **always `false`**!), so **left-clicking any tile is completely dead**!
  - Right-click marking (`0458.luau` L351) executes `setImage(v, Backfaces[v.Image == Backfaces[false]])`, which also always evaluates to `false`, so right-clicking cannot even mark tiles!

---

## 5. Special Events, ThirdParty & External Integrations

### 5.1 `Stuff.Exclude.ManaphyEvent` — Retired Seasonal Beach Event (`0455.luau`, 121 lines, `VERIFIED`)

- **Why It Is Inside `Stuff.Exclude` (`VERIFIED`):**
  1. Line 1 calls `local _f = require(script.Parent)` — proving it originally lived inside `ServerScriptService.ServerModules` (where `script.Parent` is `SFramework`) and was moved into `ServerStorage.Stuff.Exclude` to deactivate it.
  2. Lines 3–5 explicitly state: `-- NOTE: TO RUN THIS EVENT AGAIN: InanimateInteract.ManaphyEgg must be OVH'd / There may be other work; investigate/test`.
  3. Cross-reference confirms `InanimateInteract.ManaphyEgg` (`0621.luau` L673–695) is commented out (`-- OVH` = Server-Authority Overhaul): it previously instantiated `_p.Pokemon:new{name='Manaphy', egg=true}` directly on the client!
- **Exact Event Mechanics (`0455.luau` L7–119):**
  - Seeds RNG `os.time() - 1000` (L7). Synchronizes its loop to Rosecove Beach's (`chunk11`) ocean wave period: `waveDuration = 2*math.pi/0.85` ≈ **`7.392 seconds`** (`L16`, `L40–44`).
  - **Spawn Rate:** `EGG_CHANCE_PER_WAVE = 1100` (`L9`) → `1/1100` per 7.392s wave = **~1 egg every 2 hours 15.5 minutes** per server on average (comment at L9 still cites an older `1 in 600` = `1h 15m` value).
  - **Spawn Location:** Rosecove Beach shoreline at `X = -1199.79138, Y = 87.9947205`, random integer `Z ∈ [-2279, -2024]`, excluding `±2` studs around `Z = -2089` and `Z = -2068` (`avoid`, L12–14, L46–55).
  - **Wash-In / Claim / Wash-Out:** Clones `ServerStorage.Models.ManaphyEgg` into `workspace`, fires `ReplicatedStorage.Remote.PickUpManaphyEgg.PlaySound:FireAllClients(main)` (L78), tweens egg onto sand over `waveDuration/3` (~2.46s, L79–94), tags it `#InanimateInteract = 'ManaphyEgg'` (L98–102), and binds `_f.Network:bindFunction('GrabManaphyEgg', ...)` (L28–34) for atomic first-come-first-served pickup. If unclaimed after `EGG_MAX_STAY_DURATION = 600s` (10 minutes, L10, L103–118), it washes back into the sea and destroys itself.

### 5.2 `ThirdParty.RorianBraviary` — LIVE In-Game Catalog Shop & Security Audit (`0464`–`0467`, `VERIFIED`)

**Scripts Audited (4):**
- `ServerStorage.ThirdParty.RorianBraviary` (`0464.luau`, 40 lines)
- `ServerStorage.ThirdParty.RorianBraviary.RBModule` (`0465.luau`, 467 lines)
- `ServerStorage.ThirdParty.RorianBraviary.RBModule.RorianBraviary.Transmitter` (`0466.luau`, 34 lines)
- `ServerStorage.ThirdParty.RorianBraviary.RBModule.SRorianBraviary.Transmitter` (`0467.luau`, 33 lines)

- **Active Status (`VERIFIED`):** **LIVE IN PRODUCTION.** `SDriver` (`0085.luau` L118–122) loads `ServerStorage.ThirdParty.RorianBraviary` and binds `_f.Network:bindFunction('RorianBraviary', rb.handleClientRequest)`. Inside Anthian Shopping District's `RorianBraviary` boutique (`Events.onBeforeEnter_RorianBraviary`, `0647.luau` L8736–8812), talking to the clerk invokes `_p.Network:get('RorianBraviary', 'open')`, calling `main.On(player)` (`0464.luau` L31–36; `0465.luau` L453–465).
- **External HTTP & Remote Module Loading (`VERIFIED` / `PARTIALLY VERIFIED`):**
  - `Functions.URL` (`0465.luau` L11) points to a defunct third-party Roblox+ proxy: `http://roblox.plus:2052/proxy/catalog/json?&CreatorID=109698432&Keyword="RorianBraviary"&IncludeNotForSale=false&ResultsPerPage=42&PageNumber=` (commented alternate `CreatorID=41724890` at L12).
  - The HTTP fetch loop is **commented out** (`0465.luau` L54–61, L70–82). Instead, `Functions.Update()` unconditionally executes:
    ```lua
    local backup = require(512475604) --416837869
    local decoded = http:JSONDecode(backup)
    ```
    (`0465.luau` L63–64). Because `512475604` is an external Roblox asset ID (`PARTIALLY VERIFIED` — contents external to this place file), executing `require(512475604)` on the server executes arbitrary third-party Luau if owned/updated externally (or throws a runtime error if private/moderated under modern Roblox ModuleScript restrictions). `tbradm` explicitly noted this exact concern in `0464.luau` L10–29 (`"we can't be sure arbitrary code is not run before the string is returned"`).
- **Shop Features (`0465.luau` L176–446):**
  - Displays paginated clothing cards (default 42/page, thumbnails from legacy `http://www.roblox.com/Thumbs/Asset.ashx?format=png&width=420&height=420&assetId=`, L13), search by keyword, filter by `AssetTypeID` (34 legacy types, L16–49), detail view (`DisplayMore`, stripping `Tags;.+` from descriptions, L271), legacy `Tickets`/`Tix` price UI (pre-2016 Roblox, L279–284, L392–397), `MarketplaceService:PromptPurchase(player, CAssetId)` (`Robux`/`Tickets`/`Take`, L386–403), and live avatar try-on via `InsertService:LoadAsset(CAssetId)` swapping `Shirt`, `Pants`, and `Shirt Graphic` directly onto `player.Character` (`Wear`, L404–435).
- **Transmitter Scripts (`0466.luau` & `0467.luau`, `VERIFIED`):**
  - **`RorianBraviary.Transmitter` (`0466.luau`, 34L):** Stored disabled inside the template GUI; after cloning `Kanuki` into `player.PlayerGui` and waiting `1s`, the server enables it via `gui.Transmitter.Disabled = false` (`0465.luau` L448). Relays all UI clicks/textbox changes via `gui.Relay:InvokeServer(...)`.
  - **`SRorianBraviary.Transmitter` (`0467.luau`, 33L):** **UNUSED.** SurfaceGui variant (`SKanuki` commented out at `0465.luau` L2, L458–464). Identical to `0466.luau` except it omits line 12 (`gui.Catalog.Close` → `"Exit"`).
- **6 Critical Security / Concurrency / Performance Bugs in `RBModule` (`VERIFIED`):**
  1. **Remote Code Execution / Fragile Dependency:** Server-side `require(512475604)` (`0465.luau` L63).
  2. **Server-Wide Global State Pollution:** `ResultsPerPage = 42`, `Page = 1`, `KeyWord = ""`, `Category = 0` (`0465.luau` L137–140) are declared **without `local`**, corrupting pagination/search across all concurrent shoppers!
  3. **Ignored Invoking Player:** `relay.OnServerInvoke(plyr, func, ...)` (`0465.luau` L328) ignores `plyr` and acts on closure-captured `player` (mitigated only because `gui.Relay` lives inside `player.PlayerGui`, though exploiters with access to another player's GUI or if replicated could cross-invoke).
  4. **Unescaped Lua Pattern Injection (Server DoS):** `SortCatalog()` (`0465.luau` L152, L166) calls `:match(string.lower(KeyWord))` without escaping magic characters (`%`, `[`, `(`) — typing `[` into Search crashes the server `OnServerInvoke` handler, or catastrophic backtracking patterns freeze the server thread.
  5. **~30 Hz `InvokeServer` Network Flood:** Both `Transmitter` scripts (`0466.luau` L32–34; `0467.luau` L31–33) run `while wait() do relay:InvokeServer("SizeChange", gui.Catalog.Area.AbsoluteSize) end`, spamming synchronous `RemoteFunction` round-trips ~30 times/second per open shop!
  6. **Unchecked `ResultsPerPage` (`0465.luau` L337–340):** `tonumber(...)` accepts `0`, negative numbers, or `1e9` (triggering division-by-zero `nan`/`inf` or huge server clone loops creating thousands of UI cards inside `DisplayCatalog` L198–213).

### 5.3 SubContexts & Stray Lighting NPC (`0461`–`0463`, `0027`, `VERIFIED`)

- **`ServerStorage.SubContexts.Resort.WorldModel.Hatch.Control` (`0463.luau`, 54 lines, `VERIFIED`):** Active Trade Resort interactive hatch controller. Indexes all sibling BaseParts relative to `Hinge` (L3–10). On `HatchButtonClicked.OnServerEvent` (L54), updates `lastClickTime = tick()`, swings all hatch parts smoothly to **`+π/2` rad** (`90°`) around X at `3 rad/s`, holds open until `5s` after the most recent click (`now - lastClickTime > 5`, L36), and swings back to `0` rad at `3 rad/s` (cancellable via `thisThread` token if re-clicked mid-close, L40–52).
- **`ServerStorage.SubContexts.Colosseum.chunk.info.Interact` (`0461.luau`, 6 lines, `VERIFIED`):** Battle Colosseum welcome NPC dialogue (early-beta text noting `"We are currently testing PVP"`, planned rating system & tournaments, and current BP prizes).
- **`ServerStorage.SubContexts.Colosseum.chunk.shop_info.Interact` (`0462.luau`, 8 lines, `VERIFIED`):** Battle Colosseum BP Prize Desk helper NPC documenting PVP BP rules: **once-per-hour BP cooldown per specific opponent**, win-streak BP bonus, manual save reminder, and BP purchase option.
- **`Lighting.oof.naysayer.Interact` (`0027.luau`, 3 lines, `VERIFIED`):** Unused/parked NPC dialogue module stored inside `Lighting.oof`: `{'This place is too loud for an old fella like me.', 'It\'s so loud you can hear it across town!', 'Wait until my wife hears about this!'}` (likely cut/parked Anthian or Silvent ambient NPC).

---

## 6. Developer Test Harness, Legacy Utilities & Embedded `Todo` Docs

### 6.1 `ServerScriptService.Test.TestFunction` (`0034.luau`, 352 lines, `VERIFIED`)

- **Trigger (`Driver` `0610.luau` L20, L382–399):** Bound to the **`'t'`** hotkey ONLY when `player.Name` is in `debug` whitelist (`tbradm`, `lando64000`, `Player`, `Player1`). Note: `TestFunction` directly requires `game.ServerScriptService.SFramework` (L8), meaning it can only run in Studio PlaySolo (not live FE clients).
- **Currently Active Payload (`0034.luau` L15–17):** Plays a PVP VS splash animation for `{'tbradm', 'lando64000'}` using legacy `Avatar.ashx` thumbnails for UserIds **`1084073`** (`tbradm`) and **`1123551`** (`lando64000`).
- **Notable Commented-Out Debug/Admin Snippets (~30 blocks):**
  - **`db_btl` Battle Tester (`0034.luau` L51):** `_p.Network:post('db_btl')`. Cross-referencing `BattleEngine` (`0041.luau` L4951–4964) verifies this previously triggered a server-side dummy SpectateBoard battle spawner (`fakeBattle` using hardcoded player names `'tbradm'` and `'lando64000'`) — **now commented out in `BattleEngine` too**.
  - **Boss/Gym/Special Snippets:** `PBStamps:openSpinner()` (L21–31); Doubles battle w/ Dad (L33–38); `Fissy` VS animation & Trainer #147 (`658350333`, L53–60); `PVP:spectate()` (L62); Inkay→Malamar manual evolution (L65–71); 99× `umvbattery` grant (L77); `Gym5:setLevel(2)` (L94); **Rainbow Mew** (`forme='rainbow'`, `ot=13094490`, L96–101); Shiny 6×31 Mew & HA Ho-Oh (`ot=28243725`, L103–126); **Black Volcanion** (`forme='black'`, Lv100, `ot=8194465`, L288–295) + Groudon/Yveltal; Shiny Jirachi (`ot=4513510`, L272–283); Celebi (`ot=5730064`, L311–315); `Pokemon:deserialize('C6ECBtaLsRzNaOhf1RydmLCW48hcZNCmFo8Bw7ORRajHqgPrCEjA')` (L205); interactive 4-TextBox **Mega Evolution live sprite/color tester GUI (`TestGui`, L220–270)**; and a reupload-era 10-digit `AnimatedSprite` test (`5697613699`, L317–322).

### 6.2 `ServerScriptService.Test.TestPlayerData` (`0035.luau`, 422 lines, `VERIFIED`)

- **Trigger:** Required at the end of `PlaySoloAssistant` (`0036.luau` L273, L276) in Studio PlaySolo only.
- **Active Seeded Save State:**
  - **Party (6 Pokémon, L11–82):** Lv61 Swampert (Poké Ball `#29`, equipped stamp `{sheet=1, n=1, color=12, style=4}` = NavyBlue Bubble Spiral, Cheri Berry, paralyzed, `assist`), Lv40 **Crystal Onix** (`forme='crystal'`), Lv100 **Crystal Steelix** (`forme='crystal'`), Lv40 Aegislash (Rock Climb/Fly), Lv59 Hawlucha (Fly/Dig/Rock Smash), Togepi Egg (`eggCycles=1`).
  - **Commented-Out Special Party Builds:** Shiny **Hallow Gengar** (`forme='hallow'`, `gengariteh`, L50–61); `999`-IV Destiny Knot Ditto (L72–77); and a full 6-Pokémon **Lv60 `forme='dark'` Legendary Boss team** (`Dialga`, `Regigigas`, `Landorus`, `Groudon`, `Entei`, `Mewtwo` — L83–149, featuring signature moves like `roaroftime`, `shadowforce`, `precipiceblades`, `aeroblast`).
  - **Stamps:** Sets `stampSpins = 60` and auto-spins 50 times (`L155–156`).
  - **Bag Items (`L158–164`):** 46 item slots × 3 each (`rarecandy` listed 4 times = 12 total), including 4 Arceus plates, `umvbattery`, `sailfossil`, `oddkeystone`, `oldrod`, `expshare`, `megakeystone`, `basementkey`, `skytrainpass`, special balls (`dracoball`, `zapball`, `toxicball`, `pumpkinball`), `abilitycapsule`, `dawnstone`, `icestone`, `gracidea`, `pokeflute`.
  - **PC Storage (`42` Pokémon, L171–319):** Mudkip, **10× Shiny Hippowdon** (Lv40), Rhyhorn Egg, Porygon, Porygon-Z, all 5 Flabébé color eggs (default/o/y/w/b), all 4 Pumpkaboo size eggs (s/default/L/S), 4 Alolan Sandshrew/Sandslash (incl. 1 shiny), 3 Alolan Vulpix/Ninetales, 3 Gen 7 starter eggs + all 9 Gen 7 starters & evolutions (`Rowlet..Primarina`).
  - **Progression (`L321–375`):** `money = 2600`, `bp = 500`, 10 random TMs, 3 random HMs, Badges 1–6, `PBSIntro`, Daycare M-Ninetales + F-Alolan Ninetales with `manHasEgg = true`, `RJO..BJP` (all 4 King's Jewels), `TEinCastle`, `RNatureForces`.

### 6.3 `ServerScriptService.Test.PlaySoloAssistant` (`0036.luau`, 294 lines, `VERIFIED`)

- **Trigger (`Driver` `0610.luau` L215–221):** Auto-executed in Studio PlaySolo (`IsStudio() and not NetworkServer`).
- **Dev Overrides:** Sets `_f.DataPersistence.PlaySolo = true` (L49), enables `IntroToUMV`, `TestDriveUMV`, `daycareManHasEgg`, `GroudonScene`, `JakeStartFollow`, `MeetGerald`, `RJO..BJP`, `TEinCastle`, Badge 6, `OpenJDoor`, `hasHoverboard`, `currentHoverboard = 'Lavaboard'`, `rotomEventLevel = 0`, marks all trainers defeated (`defeatedTrainers = '////...'`, 186 slashes, L84), spoofs ownership of the **`StatViewer` GamePass** in `PlayerData.ownedGamePassCache` (L293), enables `RunningShoes` (L292), and binds a `game:BindToClose` memory-leak cleanup probe (L11–22).
- **Complete Teleport Shortcut Table (`0036.luau` L9, L86–272 — `47` `testPoint` branches, `47` active + `27` commented = `74` `Utilities.Teleport` calls):**
  - *Active default:* **`testPoint = 11`** (Rosecove Beach `chunk11`, `(-1192, 93.5, -2130)`).
  - *Skipped numbers:* `31` and `38` have no branches.

| `testPoint` | Target Chunk / Map | Active Teleport Coordinate (Lines) | Commented Alternates / Dev Notes |
|---:|---|---|---|
| `1` | `chunk1` | `(2.7, 53.686, -2.9)` (L88) | — |
| `2` | `chunk2` | `(-320, 70, -569)` Rock Climb (L92) | `(-78.7, 68.9, -647.5)` PokeCenter (L91) |
| `3` | `chunk3` | `(-1220, 95, -859)` Gym (L97) | `(-995,85,-1018)` Defaultio; `(-1174,85,-930)` stairs (L95–96) |
| `4` | `chunk4` | `(-802, 121, -1445)` smashable rock (L100) | `(-646,119,-1071)` Brimber gate; `(-1005,119,-1390)` (L101–102) |
| `5` | `chunk5` (+Badge 2) | `(-128, 191, -1293)` (L106) | — |
| `6` | `chunk6` | `(360, 128, -1300)` (L109) | inline `(270, 128, -1345)` |
| `7` | `chunk7` | `(-482, 50, -803)` deep caves (L113) | `(-788, 70.4, -799)` Groudon (L112) |
| `8` | `chunk8` | `(384, 108, 72)` (L116) | inline `(346,100.8,155)`, `(291,106.5,78)` |
| `9` | `chunk9` | `(256, 108.5, -1046)` Day Care (L120) | `(350,93,-883)` DomeLab; `(257,92.3,-935)` fishing lake (L119, L121) |
| `10` | `chunk10` | `(-716, 158, -1701)` hill (L124) | `(-1066,126,-1721)` well; `(-1316,94.4,-1602)` cabin (L125–126) |
| **`11`** *(Active)* | `chunk11` | `(-1192, 93.5, -2130)` (L130) | `(-1259,119.3,-2327)` + 4 inline; `(-981,118.6,-2128)` (L129, L131) |
| `12` | `chunk12` | `(-586, 62, -235)` (L134) | inline `(-614, 58.1, -423)` |
| `13` | `chunk13` | `(50.8, 81.7, -295)` Haunted Mansion (L137) | — |
| `14` | `chunk14` | `(-595.669, 15.2, 197.883)` (L140) | inline `(-865.212,48,53.745)`, `(-543,9.8,246)` |
| `15` | `chunk15` | `(696.26, 100, -186.182)` Mines (L143) | 3 commented incl. `(602.107,109.349,159.991)` honey tree (L144–146) |
| `16` | `chunk16` | `(605, 8, 368)` water at bottom (L150) | `(643.106, 117.199, 413.335)` (L149) |
| `17` | `chunk17` | `(-65.105, 406.769, 2495.167)` (L153) | — |
| `18` | `chunk18` | `(-1407.753, 129.43, -307.435)` (L156) | inline `(-1563.933, 131.01, -310.066)` |
| `19` | `chunk19` | `(-2636, 274, 2340)` dumpster (L160) | `(-2684.568, 261.002, 2674.909)` Anthian blimps (L159) |
| `20` | `chunk20` | `(-348, 62, 582)` hoverboard shop (L164) | `(-304,66,610)` PB shop / inline `(-507,69,666)` (L163) |
| `21` | `chunk21` | `(-3507, 268, 2249)` PokeCenter (L168) | `(-3261, 268, 2364)` 4th Gym (L167) |
| `22` | `chunk22` | `(-4236, 242, 2252)` power plant (L171) | `(-4183, 241, 2163)` sewers door (L172) |
| `23` | `chunk23` | `(-113, 73, 780)` (L175) | inline `(-131, 75, 952)` |
| `24` | `chunk24` | `(815, 56, -623)` Aredia gate (L179) | `(1196,56,-748)`; `(960,83,-803)` Catacombs (L178, L180) |
| `25` | `chunk25` | `(-235, 40, 1219)` snake charmer (L184) | `(-474, 46, 1416)` PokeCenter (L183) |
| `26` | `chunk26` | `(-388, 38, -1556)` (L187) | — |
| `27` | `chunk27` | `(-424, 129, -1979)` Old Castle (L190) | `(-752, 140, -1971)` Aredia gate (L191) |
| `28`–`30` | `chunk28`..`30` | `(-990,36,298)`; `(-853,37,413)`; `(-912,25,570)` (L194–200) | Castle wings/rooms |
| `32`–`35` | `chunk32`..`35` | `(-794,46,852)`; `(-734,75,981)`; `(-981,83,1082)`; `(-897,8,1166)` (L204–214) | `chunk33` alt `(-923,63,982)` front of room (L207); `chunk34` Victini |
| `36`–`37` | `chunk36`..`37` | `(776,167,2930)` Rt 13 cave; `(-575,17,1447)` (L218, L221) | `chunk36` alt `(981,127,2266)` (L217) |
| `39`–`44` | `chunk39`..`44` | `(1085,-16,1123)` Stamp Shop; `(831,23,790)`; `(564,28,1031)`; `(1552,-23,1059)`; `(659,97,1345)`; `(1126,37,1533)` (L226–241) | `chunk39` alt `(1151,-10,1066)` (L225); `chunk41` Diancie |
| `-5` | `gym5` | `(-130, 83, 350)` 180° Y (L246) | Aredia Ground Gym |
| `-6` | `gym6` | `(982, 51, 503)` (L249) | Fluoruma Grass Gym |
| **`-10`** | **`ServerStorage.MapChunks.HoverTest`** | `(-18, 5, 107)` (L252–253) | **HIDDEN DEV TEST MAP** reparented directly to `workspace`! |
| `-1` | `mining` | `(196, 7, 614)` (L255–264) | Also applies underwater fog (`FogEnd=100`) & blue ambient |
| `-2` | `colosseum` *(commented load)* | `(9.248, 3, -145.876)` + fixed cam CFrame (L265–271) | Overrides `Utilities.Teleport = function() end` (L270) |

### 6.4 Legacy / Studio Utility Scripts in `ServerStorage.Stuff` (`VERIFIED`)

| Script | Lines | Classification | Technical Breakdown |
|---|---:|---|---|
| `Stuff.Lava v2.Script` (`0454.luau`) | 55 | **UNUSED / THIRD-PARTY** | `@CloneTrooper1019, 2015` animated lava brick: kills touching Humanoids (`TakeDamage(100)`, L20) and cycles all child `Texture`s through `rbxasset://textures/water/normal_01.dds`..`normal_25.dds` at 25 FPS on `Stepped` (L45–54). Gym 2 instead uses `AnimatedSprite` + custom respawn (`0647.luau` L2814–2896). |
| `Stuff.ModelProtection` (`0456.luau`) | 17 | **ABANDONED STUB** | Allocates two weak-key tables (`protected`, `exception`, `__mode = 'k'`, L4–7) with completely empty `Protect(model)` and `GetClone(model)` stubs (L9–15). |
| `Stuff.DataManagerPluginAccess` (`0457.luau`) | 408 | **STUDIO / LEGACY FORK** | Direct-access fork of `Plugins.DataManager` (`0613.luau`, 507L) for Studio plugins / PlaySolo: swaps `network:get('DataRequest', ...)` for direct `require(ServerModules.DataService).fulfillRequest(player, ...)` (L4, L404). Diverged from live `0613.luau`: lacks `withData` on `loadChunk` (L96), has empty `cleanCache()` stub (L339–341 vs full cache eviction in `0613.luau` L400–428), and uses deprecated `ContentProvider:Preload` (L399 vs `PreloadAsync` in `0613.luau` L496). Shares reupload loading icon `5695232230` (L26). |
| `Stuff.icosahedron` (`0460.luau`) | 33 | **STUDIO BUILD HELPER** | Asserts exactly 12 sibling `BasePart`s (L29) and arranges them onto the 12 vertices of a golden-ratio icosahedron ($\phi = (1+\sqrt{5})/2$, `r = 1.5`) centered at `(140, 35, 830)` facing inward with random roll (L1–32). |

### 6.5 Embedded `ServerStorage.Todo` Documentation (`0468`–`0470`, `VERIFIED`)

- **`Todo.Menu Bugs` (`0468.luau`, 22 lines):** Verbatim bug report PM from `AntiBoomz0r` describing two menu-concurrency exploits: (1) interacting with PC/NPC/Trade *through* an open menu (e.g., Trainer Card) then closing the menu restores the side menu mid-battle/trade; (2) clicking Save + another menu button simultaneously (or using a Roblox maximized-window offscreen cursor bug) then clicking "No" on Save lets the player walk into wild battles with menus open.
- **`Todo.Credits` (`0469.luau`, 56 lines):** Original *Pokémon Brick Bronze* credits listing lead scripter `tbradm`, dev manager/story `lando64000`, builders (`lando64000`, `zombie7737`, `Our_Hero`), modelers (`MySixthSense`, `chrissuper`, `AniDave`, `spec7`, `Shipool's team`), animator `DragonsBoat`, **"security improvement persuasion"** white-hat reporters (`NeverMeltingIce`, `Phyclops`, `OldGoldie`, `12103net`, `Scapters`), graphics (`DVDKO`, `HacesRBLX`, `pumpedROBLOXIAN`, `Our_Hero`), testers (`briest`, `0AU`, `hoboj03`), special thanks (`Lilly_S`, `TigerCaptain`, `EgoMoose`, `AntiBoomz0r`, `jackintheblox`, `bob/modnobledragon`), and dedication `"dedicated to Srybon"`.
- **`Todo.UpdateLog` (`0470.luau`, 26 lines):** Returns public changelog string covering **June 18–28, 2016** (in-battle Idle/Throw/Walk animations, Fly charging fix, Cragonos Mines/Cliffs opening, Colosseum BGM, evolution cancel/Net Ball/music loop fixes), interleaved with **4 hidden commented internal log notes**:
  - L9: `-- added fake alt formes: Dark Palkia, Red Umbreon, Blue Victini, Dark Ice Ho-Oh` *(anti-leak / honeypot decoy alt formes!)*
  - L24: `-- os.time() based on pc internal clock`
  - L25: `-- "Go! Arceus-fire"`
  - L26: `-- Illegal Pokemon travel to Trade Resort if in PC`

---

## 7. Complete Per-Script Summary Table (All 38 D5 Scripts) & Classification Matrix

**Classification Key:** `ACTIVE` (live production gameplay) · `CONDITIONAL` (gated by Studio/debug/device/subcontext) · `HIDDEN` (secret/unlisted/Easter egg/dev-only map) · `LEGACY/RETIRED` (previously live, now excluded/replaced) · `UNUSED/PROTOTYPE` (dead/broken/stub never wired into live play).

| # | Script File | Full Path | Lines | Status / Class | Verification | Concise Functional Summary & Key Findings |
|---:|---|---|---:|---|---|---|
| 1 | `0027.luau` | `Lighting.oof.naysayer.Interact` | 3 | `UNUSED` | `VERIFIED` | Parked NPC dialogue (`"This place is too loud..."`) stranded inside `Lighting.oof`. |
| 2 | `0034.luau` | `ServerScriptService.Test.TestFunction` | 352 | `CONDITIONAL` / `HIDDEN` | `VERIFIED` | `'t'` debug hotkey (`tbradm`/`lando64000`/`Player`/`Player1`, PlaySolo only); active VS anim + ~30 commented tests incl. `db_btl`, Rainbow Mew, Black Volcanion, Mega tester GUI, reupload sprite `5697613699`. |
| 3 | `0035.luau` | `ServerScriptService.Test.TestPlayerData` | 422 | `CONDITIONAL` / `HIDDEN` | `VERIFIED` | Studio PlaySolo save seeder: 6 party (Crystal Onix/Steelix, stamped Swampert), 42 PC Pokémon, 46×3 items, 60→50 stamp spins, badges 1–6, commented Lv60 Dark Legendary boss team. |
| 4 | `0036.luau` | `ServerScriptService.Test.PlaySoloAssistant` | 294 | `CONDITIONAL` / `HIDDEN` | `VERIFIED` | Studio PlaySolo bootstrapper: unlocks story/badges/Lavaboard/`StatViewer`, 47 `testPoint` branches (74 `Teleport` calls, active `11`), reveals hidden `HoverTest` map (`-10`). |
| 5 | `0058.luau` | `ServerScriptService.ServerModules.MiningService` | 316 | `ACTIVE` | `VERIFIED` | Server UMV `14×10` grid generator (`Chance^1.2`, `MAX_MINES_PER_SESSION=17`), iron splash-block & BitBuffer 50-hit replay validator + autosave. |
| 6 | `0059.luau` | `ServerScriptService.ServerModules.MiningService.Items` | 494 | `ACTIVE` | `VERIFIED` | Complete UMV data: 54 loot items (4 shards, 17 plates w/ rare `dracoplate=1`, 11 fossils, 21 stones/items, 1 Fossilized Egg), 7 iron shapes, 4 egg species (85% Togepi, 5% each Lake Trio). |
| 7 | `0409.luau` | `ServerStorage.MapChunks.chunk52.Union.Script` | 4 | `ACTIVE` | `VERIFIED` | Rotates a Port Decca (`chunk52`) `Union` by `+0.02` rad/tick around Y-axis. |
| 8 | `0437.luau` | `ServerStorage.Models.BattleScenes.Gym1.Union.Script` | 4 | `ACTIVE` | `VERIFIED` | Randomizes a Gym 1 BattleScene `Union` color every `2s`. |
| 9 | `0438.luau` | `ServerStorage.RuntimeModules.AnchoredRig` | 149 | `ACTIVE` | `VERIFIED` | Hierarchical anchored-Model FK cutscene animator; used by Kyogre, Charmed Ekans, and Victini (`vicSeal`). |
| 10 | `0439.luau` | `ServerStorage.RuntimeModules.Gym3Puzzle` | 514 | `ACTIVE` | `VERIFIED` | Rosecove Water Gym 3-level sliding-pipe puzzle: overhead camera (`FOV 30`), `bcast` AABB drag, raycast water flow, `+11`-stud flooding & `AutoComplete`. |
| 11 | `0440.luau` | `ServerStorage.RuntimeModules.RotomGBC` | 912 | `CONDITIONAL` *(Desktop only)* | `VERIFIED` | Playable 160×144 Gen 1 *Pokémon Yellow* Lavender Town + Lv25 Rotom battle (Helix Fossil Easter egg, unescapable town loop); skipped on touch devices (`0647.luau` L6189); leaks UIS listeners. |
| 12 | `0441.luau` | `ServerStorage.RuntimeModules.RotomGBC.Gen1Font` | 48 | `CONDITIONAL` *(Desktop only)* | `VERIFIED` | Bitmap font table (`rbxassetid://347419384`) with 32×32 Gen 1 glyphs and 13 special token ligatures. |
| 13 | `0442.luau` | `ServerStorage.RuntimeModules.RotomGBC.Interaction` | 209 | `CONDITIONAL` *(Desktop only)* | `VERIFIED` | Keyboard/gamepad/mouse 20×18 cell menu & overworld input controller for `RotomGBC`; `DPad` calls commented out. |
| 14 | `0443.luau` | `ServerStorage.RuntimeModules.RotomGBC.Interaction.DPad` | 137 | `UNUSED` / `LEGACY` | `VERIFIED` | Dead mobile touch D-pad (`372181291`, modded by `tbradm`), orphaned when mobile players were routed past `RotomGBC`. |
| 15 | `0444.luau` | `ServerStorage.RuntimeModules.RotomGBC.TownCollision` | 24 | `CONDITIONAL` *(Desktop only)* | `VERIFIED` | 22×22 binary tile walkability matrix for Lavender Town (`0`=open, `1`=blocked). |
| 16 | `0445.luau` | `ServerStorage.RuntimeModules.Mining` | 933 | `ACTIVE` | `VERIFIED` | Client UMV engine: 5 `MinePoint`s (bugged `10/Width` weighting & `Resurface` `pairs`+`table.remove` leak), Drill/Dynamite UI, battery drain, `BuyBatteries` (payout mismatch vs server). |
| 17 | `0446.luau` | `ServerStorage.RuntimeModules.Gym5` | 201 | `ACTIVE` | `VERIFIED` | Aredia Ground Gym 2-tier Shovel/Pickaxe excavation (`22`-stud range, `0.5×` speed, shrink tween) + `Y<80` `"Return to Surface"` recall. |
| 18 | `0447.luau` | `ServerStorage.RuntimeModules.PuzzleJ` | 114 | `ACTIVE` | `VERIFIED` | Desert Castle Ruins (`chunk32`) Purple King's Jewel (`PJO`) pillar-matching puzzle (4-color height cycle, orthogonal ray match, Victini quest); leaks 3 globals & unguarded `restart()`. |
| 19 | `0448.luau` | `ServerStorage.RuntimeModules.Gym6` | 735 | `ACTIVE` | `VERIFIED` | Fluoruma Grass Gym: carryable `Materials` bridge-builder (`<9` studs), parabolic fruit thrower (`MAX_THROW_VELOCITY=75`), 7-rope counterweight drawbridge unlocking at 5 fruits. |
| 20 | `0449.luau` | `ServerStorage.RuntimeModules.PBStamps` | 921 | `ACTIVE` | `VERIFIED` | Dual-context Poké Ball Stamp spinner (`SPIN_SPEED=2.3`, `uPBSpins`, 4/5 styles) & live battle-preview equipper (1 vs 3 slots); modded spin payouts & `ed.name` bug. |
| 21 | `0450.luau` | `ServerStorage.RuntimeModules.PBStamps.StampData` | 461 | `ACTIVE` | `VERIFIED` | 20 colors, 2 sheets (`677876100`, `677876170`), 33 particle slots (31 active, **2 disabled**: `Sand`, `Cosmic`), 208 `(particle, color)` variants / 832 total stamps. |
| 22 | `0454.luau` | `ServerStorage.Stuff.Lava v2.Script` | 55 | `UNUSED` / `LEGACY` | `VERIFIED` | Unused `@CloneTrooper1019, 2015` lethal lava brick cycling 25 legacy `.dds` water normal maps. |
| 23 | `0455.luau` | `ServerStorage.Stuff.Exclude.ManaphyEvent` | 121 | `LEGACY` / `RETIRED` | `VERIFIED` | Retired Rosecove Beach Manaphy Egg wave event (`1/1100` per 7.39s wave, 10m stay); moved to `Stuff.Exclude` because client `ManaphyEgg` needed OVH rewrite. |
| 24 | `0456.luau` | `ServerStorage.Stuff.ModelProtection` | 17 | `UNUSED` / `PROTOTYPE` | `VERIFIED` | Abandoned stub with weak-key tables and empty `Protect`/`GetClone` functions. |
| 25 | `0457.luau` | `ServerStorage.Stuff.DataManagerPluginAccess` | 408 | `LEGACY` / `CONDITIONAL` | `VERIFIED` | Older Studio-plugin fork of `Plugins.DataManager` calling `DataService.fulfillRequest` directly; empty `cleanCache()`, deprecated `Preload`. |
| 26 | `0458.luau` | `ServerStorage.Stuff.VoltorbFlip.GameScript` | 366 | `UNUSED` / `PROTOTYPE` | `VERIFIED` | Unintegrated Buildthomas (2016) Voltorb Flip UI demo; **fatally broken** by `tile.Image == Backfaces[false]` (string vs table, L241/L351). |
| 27 | `0459.luau` | `ServerStorage.Stuff.VoltorbFlip.GameScript.VoltorbFlip` | 174 | `UNUSED` / `PROTOTYPE` | `VERIFIED` | Standalone Buildthomas (2013/2016) 5×5 Voltorb Flip board generator & flip state machine. |
| 28 | `0460.luau` | `ServerStorage.Stuff.icosahedron` | 33 | `UNUSED` / `HIDDEN` | `VERIFIED` | Studio geometry helper positioning 12 BaseParts on golden-ratio icosahedron vertices around `(140, 35, 830)`. |
| 29 | `0461.luau` | `ServerStorage.SubContexts.Colosseum.chunk.info.Interact` | 6 | `CONDITIONAL` *(Colosseum)* | `VERIFIED` | Battle Colosseum welcome NPC dialogue (early PVP beta messaging). |
| 30 | `0462.luau` | `ServerStorage.SubContexts.Colosseum.chunk.shop_info.Interact` | 8 | `CONDITIONAL` *(Colosseum)* | `VERIFIED` | Battle Colosseum BP Prize Desk info NPC (1h opponent cooldown, win streak, BP buying). |
| 31 | `0463.luau` | `ServerStorage.SubContexts.Resort.WorldModel.Hatch.Control` | 54 | `CONDITIONAL` *(Trade Resort)* | `VERIFIED` | Server hatch actuator swinging `+90°` at `3 rad/s` on `HatchButtonClicked`, holding open `5s` after last click. |
| 32 | `0464.luau` | `ServerStorage.ThirdParty.RorianBraviary` | 40 | `ACTIVE` *(Security Risk)* | `VERIFIED` | Live remote entry point (`RorianBraviary:open` in `SDriver` L118–122); comments document tbradm's RCE concern over remote database `require()`. |
| 33 | `0465.luau` | `ServerStorage.ThirdParty.RorianBraviary.RBModule` | 467 | `ACTIVE` *(Security Risk)* | `VERIFIED` | In-game clothing shop executing live server `require(512475604)` (commented `roblox.plus:2052` HTTP); has global state leaks, pattern injection, unchecked `PerPage`, `LoadAsset` wear, unused `SKanuki`. |
| 34 | `0466.luau` | `ServerStorage.ThirdParty.RorianBraviary.RBModule.RorianBraviary.Transmitter` | 34 | `ACTIVE` *(Enabled by Server)* | `VERIFIED` | Client UI bridge enabled via `Disabled = false` (`0465.luau` L448); spams `InvokeServer("SizeChange")` at ~30 Hz (L32–34). |
| 35 | `0467.luau` | `ServerStorage.ThirdParty.RorianBraviary.RBModule.SRorianBraviary.Transmitter` | 33 | `UNUSED` / `LEGACY` | `VERIFIED` | Disabled SurfaceGui variant of `Transmitter` (lacks `Exit` binding); orphaned by commented `SKanuki`. |
| 36 | `0468.luau` | `ServerStorage.Todo.Menu Bugs` | 22 | `HIDDEN` *(Dev Doc)* | `VERIFIED` | Verbatim `AntiBoomz0r` PM documenting 2 menu-concurrency exploits. |
| 37 | `0469.luau` | `ServerStorage.Todo.Credits` | 56 | `HIDDEN` *(Dev Doc)* | `VERIFIED` | Original *Pokémon Brick Bronze* credits, security-reporter hall of fame, and `Srybon` dedication. |
| 38 | `0470.luau` | `ServerStorage.Todo.UpdateLog` | 26 | `HIDDEN` *(Dev Doc)* | `VERIFIED` | June 18–28, 2016 changelog + 4 commented internal notes revealing fake decoy alt formes (`Dark Palkia`, `Red Umbreon`, `Blue Victini`, `Dark Ice Ho-Oh`). |
