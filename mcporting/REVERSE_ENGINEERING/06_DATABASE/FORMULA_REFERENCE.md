# COMPLETE FORMULA & CALCULATION REFERENCE (PHASE 5)

> **Verification Status:** `VERIFIED` — Every formula below was extracted verbatim from source code with exact rounding, bounds, edge cases, and observed source bugs. Zero formulas were invented from external Pokémon wikis where code differed.

---

## 1. Pokémon Stat Calculation (`ServerPokemon:calculateStats`, `SCR_0060`; `BattlePokemon`, `SCR_0044`) [`VERIFIED`]
- **Inputs:** Base stat $B$, Individual Value $IV \in [0, 31]$, Effort Value $EV \in [0, 252]$ ($\sum EV \le 510$), Level $L \in [1, 80]$ (`_f.levelCap = 80`), Nature multiplier $N \in \{0.9, 1.0, 1.1\}$.
- **HP Formula:**
  - Special case (Shedinja, $B_{HP} = 1$): $\text{HP} = 1$.
  - Standard:
    $$\text{HP} = \left\lfloor \frac{\left(2 B_{HP} + IV_{HP} + \lfloor EV_{HP} / 4 \rfloor + 100\right) \cdot L}{100} + 10 \right\rfloor$$
- **Non-HP Stats (Atk, Def, SpA, SpD, Spe):**
  $$\text{Stat} = \left\lfloor \left(\left\lfloor \frac{\left(2 B + IV + \lfloor EV / 4 \rfloor\right) \cdot L}{100} \right\rfloor + 5\right) \cdot N \right\rfloor$$
- **Custom Override:** If `pokemon.cheatSpeed` is set (BitBuffer v5, e.g., `999` on `GiveAurSArceus`), Speed is overridden directly by `cheatSpeed`.
- **In-Battle Stat Stages ($s \in [-6, +6]$):**
  - Regular stats: $\text{mult} = \frac{2+s}{2}$ if $s \ge 0$, else $\frac{2}{2-s}$.
  - Accuracy / Evasion (`Extension:tryMoveHit`): Stage multipliers `{4/3, 5/3, 2, 7/3, 8/3, 3}` (reciprocal for negative stages).

---

## 2. Battle Damage Formula (`BattleEngine:getDamage`, `SCR_0041:L2352-2534`) [`VERIFIED`]
Uses Gen 5/6 **4096-fixed-point half-down modifier** (`BattleEngine:modify(value, num, denom)`):
$$\text{modify}(v, n, d) = \left\lfloor \frac{v \cdot \lfloor n \cdot 4096 / d \rfloor + 2047}{4096} \right\rfloor$$

### Exact Calculation Pipeline Order
1. **Base Damage:**
   $$D_0 = \left\lfloor \frac{\left\lfloor \left\lfloor \frac{2L}{5} + 2 \right\rfloor \cdot \text{BP} \cdot A / D \right\rfloor}{50} \right\rfloor + 2$$
2. **Spread Move Penalty (Doubles/2v2 hitting `>1` target):** $D \leftarrow \text{modify}(D, 3, 4)$ ($0.75\times$).
3. **Weather Modifier:** Sun/Rain $1.5\times$ or $0.5\times$ via `WeatherModifyDamage` hook.
4. **Critical Hit (Gen 6):**
   - Probability table by crit stage $c \in \{0, 1, 2, 3+\}$: $\{1/16, 1/8, 1/2, 1\}$.
   - Multiplier: $\lfloor D \cdot 1.5 \rfloor$ (ignores attacker negative Atk/SpA stages and defender positive Def/SpD stages & screens).
5. **Random Roll (`85%..100%`):**
   $$D \leftarrow \left\lfloor \frac{D \cdot (100 - \text{random}(0, 15))}{100} \right\rfloor$$
6. **STAB (Same-Type Attack Bonus):** `Adaptability` $\to 2\times$, standard STAB $\to \text{modify}(D, 3, 2)$ ($1.5\times$).
7. **Type Effectiveness ($m \in \{-2, -1, 0, +1, +2\}$):**
   - Super-effective ($m > 0$): $D \leftarrow D \cdot 2^m$.
   - Not very effective ($m < 0$): iterative $\lfloor D / 2 \rfloor$ applied $|m|$ times.
   - Immune: returns `0` immediately.
8. **Burn Penalty (Physical moves only):** Halved ($\lfloor D / 2 \rfloor$) unless attacker has `Guts` or move is `Facade`.
9. **`ModifyDamage` Event Hooks** (Abilities, Items such as Life Orb/Expert Belt, Screens, Helping Hand).
10. **Minimum Damage Clamp:** If $\text{BP} > 0$ and $D < 1$, $D = 1$.

---

## 3. Accuracy, Multi-Hit & OHKO (`BattleEngine.Extension:tryMoveHit`, `SCR_0042:L326-453`) [`VERIFIED`]
- **Hit Roll:** Computes stage-adjusted `accuracy`; **misses if `math.random(99) >= accuracy`** (note Lua 1..99 quirk: `accuracy = 100` always hits; `accuracy = 99` hits 98/99 times).
- **OHKO Moves:** $\text{Accuracy} = 30 + (L_{\text{attacker}} - L_{\text{defender}})$ (fails if $L_{\text{attacker}} < L_{\text{defender}}$).
- **Multi-Hit `[2, 5]`:** Uniform random draw from `{2, 2, 3, 3, 4, 5}` (33.3% / 33.3% / 16.7% / 16.7%).
- **Wild Escape (`BattleEngine:tryRun`, `SCR_0041:L3879-3895`):** Standard escape formula is **commented out** — `tryRun` unconditionally returns `true` (`100%` escape unless trapped).

---

## 4. Capture & Critical Capture Formula (`BattleEngine:tryCapture`, `SCR_0041:L4236-4416`) [`VERIFIED`]
Fixed-point rounding helper: $r(n) = \lfloor n \cdot 4096 \rfloor / 4096$.
- **Inputs:** Max HP $H_{\max}$, Current HP $H$, Species catch rate $R$ (`PokedexMisc.capture_rate`), Ball multiplier $B$, Status bonus $S$ (`2.5` for Sleep/Freeze, `1.5` for Paralysis/Burn/Poison, `1.0` otherwise), Ro-Power / O-Power catch modifier $O$.
- **Catch Value $a$:**
  $$a = r\left(r\left(r\left(r\left(\frac{(3 H_{\max} - 2 H) \cdot \min(255, \lfloor R \rfloor) \cdot B}{3 H_{\max}}\right)\right) \cdot S\right) \cdot O\right)$$
- **Master Ball:** Bypasses roll (`100%` catch). **18 Custom PBB Type Balls:** $B = 3.5\times$ when matching target type. **Dive Ball:** Unimplemented (`B = 1.0`).
- **Critical Capture Check:**
  - Multiplier $m$ based on owned Pokédex count (`0` if $\le 30$, scaling up to `2.5` at `>600`).
  - $c = \lfloor a \cdot m / 6 \rfloor$; critical capture occurs iff $\lfloor \text{random}() \cdot 256 \rfloor < c$ (only 1 shake check instead of 4).
- **Shake Probability Threshold $b$:**
  - If $a \ge 255$: guaranteed capture.
  - Otherwise:
    $$b = \left\lfloor \frac{65536}{r\left(r(255 / a)^{0.1875}\right)} \right\rfloor$$
  - Each shake succeeds iff $\text{random}(0, 65535) < b$ (4 checks normal, 1 check critical).

---

## 5. Shiny Probability & Chain Fishing (`ServerPokemon:new`, `SCR_0060:L132-149`; `Plugins.Fishing`) [`VERIFIED`]
- **Base Denominator (`sc`):**
  - Standard wild encounter: `4096`
  - Chain Fishing (`fishingStreak` $k \ge 1$):
    $$sc = \left\lfloor 4096 \cdot \max\left(0.025,\ \cos\left(\frac{\min(k, 100)}{100} \cdot \frac{\pi}{2}\right)\right) \right\rfloor \quad (\text{floors at } 102 \text{ at } k \ge 99)$$
  - Breeding, Fossils, Honey Tree, Purchased Starters, Story Absol, `/skip` Mudkip: `20000` (stricter than mainline!)
  - Ash-Greninja DevProduct: `10000`
- **Modifiers:**
  - `ShinyCharm` GamePass: $sc \leftarrow \lfloor sc / 2 \rfloor$.
  - Ro-Power Group 5 (`level >= 1`): $sc \leftarrow \lfloor sc / 16 \rfloor$.
  - **Masuda Method:** `NOT FOUND` (not implemented).
- **Roll:** Shiny iff `(PlayerData:random(sc) - 1) == (userId % sc)`.

---

## 6. Experience, EV Yield, Breeding & Egg Hatching [`VERIFIED`]
- **Battle EXP Gain (`BattleEngine:awardQueuedExp`, `SCR_0041`):** Gen 6 non-split formula (capped at `_f.levelCap = 80`):
  $$\text{EXP} = \left\lfloor \frac{a \cdot t \cdot b \cdot e \cdot L \cdot p}{7 \cdot s} \right\rfloor$$
  where $a = 1.5$ (Trainer) / $1.0$ (Wild), $t = 1.5$ (Traded OT $\neq$ player) / $1.0$, $b =$ species base EXP (`Data.Experience`), $e = 1.5$ (Lucky Egg) / $1.0$, $L =$ fainted foe level, $p =$ Ro-Power Group 1 multiplier, $s = 1$ (active participant) or $s = 2$ (benched with Exp. Share ON).
- **EV Yield:**
  $$\Delta EV = \left(\text{baseEV} + \text{powerItem}_{(+4)}\right) \cdot \text{macho}_{(2)} \cdot \text{pokerus}_{(2)} \cdot \left(1 + \text{ROPower}_4\right)$$
  Clamped to `252` per stat and `510` total; Shedinja HP EV blocked.
- **Breeding Cycle (`PlayerDataService:getBreedChance`, `SCR_0061:L2342-2377`):**
  - Normal / `OvalCharm`: Same species + Diff OT = `70% / 88%`; Same species + Same OT OR Diff species + Diff OT = `50% / 80%`; Diff species + Same OT = `20% / 40%`.
  - IV Inheritance: `3` random parental IVs (`5` with `Destiny Knot`); Power item guarantees matching stat; `Everstone` passes nature; HA `1/512` (`1/256` with `AbilityCharm`, roll `== 69`); `OvalCharm` sets `eggCycles = ceil(eggCycles * 0.85)`.
- **Egg Hatching & Daycare (`completedEggCycle`, `SCR_0061:L853-891`):**
  - 1 cycle = `512` grass steps (`1,024` studs). Server enforces minimum elapsed seconds: `30s` (foot) / `20s` (Basic Hoverboard) / `15s` (Deluxe Hoverboard).
  - Cycle decrement: `reduceBy = (FlameBody or MagmaArmor ? 2 : 1) * (1 + ROPower_2)`.
  - Day Care XP per cycle: `+256` EXP per deposited Pokémon; withdrawal fee: `$100 + $100 × levelsGained`.

---

## 7. Economy, Prize Money, Blackout, ELO, Mining & World Time [`VERIFIED`]
- **Trainer Prize Money:** $\text{Reward} = \text{BasePayout} \cdot \text{MaxFoeLevel} \cdot (1 + \text{ROPower}_3) \cdot (\text{AmuletCoin/LuckIncense} ? 2 : 1)$.
- **Blackout Penalty:** $\text{Loss} = \min(\text{Base}[\text{badges}] \cdot \text{MaxPartyLevel},\ \text{money})$.
- **PvP ELO Rating (`ServerModules.Elo`, `SCR_0053`, `StandardPVPd`):**
  - Initial $R_0 = 800$, Floor $= 100$, No ceiling, `allowIncreaseOnLose = false`.
  - Expected score: $Q_A = 10^{R_A / 400}$, $E_A = \frac{Q_A}{Q_A + Q_B}$.
  - K-factor: $K = 32$ ($R < 2100$), $24$ ($2100 \le R < 2400$), $16$ ($R \ge 2400$).
  - Update: $R'_A = \max(100,\ R_A + K \cdot (S_A - E_A))$.
  - Display Rank: $\text{DisplayRank} = \lfloor (R - 800) \cdot 4 + 0.5 \rfloor$.
  - BP Award (1v1 only, 1h pairwise cooldown via `PVPHourBattleHistoryV3`): $\text{BP} = \text{clamp}(\text{winStreak}, 1, 5)$.
- **Overworld Encounters (`Plugins.WalkEvents`):** Step unit = `2` studs; `8`-step (`16`-stud) post-encounter grace; default grass encounter probability = `12%`/step; Fishing bite chance = `80%` (`100%` with `Suction Cups`); `Synchronize` = `50%` nature copy.
- **Mining Loot Weights (`MiningService`, `SCR_0058`/`0059`):** Each of 54 items weighted by $\text{Chance}^{1.2}$ (total weight sum `450.3607`); `14×10` grid, `50`-hit collapse limit, Drill = `1` hit, Dynamite = `2` hits, max `17` mines/session.
- **World Time Cycle (`ServerModules.Misc`, `SCR_0054:L430-449` & `SDriver:L47-50`):**
  - `simulatedSecondsPerSecond = 30` (1 in-game 24h day = **48 real minutes**), updated every 10s unless `_f.OwnerAdminTimeOverride` is set.
  - Day window: strictly `06:30 < t < 17:50` (~22.6 real min); Night window: `17:50 .. 06:30` (~25.4 real min).
  - Calendar (`Date`): Fixed CDT (`os.time() - 5*3600`), epoch `2015-10-24 00:00:00`.
