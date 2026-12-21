# Prototype Selection Proposal — Phase A5

**Generated At**: `2026-12-14T20:22:00+08:00`  
**Status**: `PROPOSED_PENDING_USER_APPROVAL`  
**Approval Gate**: Stage A -> Stage B

---

## 1. Proposed Three-Pokémon Prototype Set

All three candidates are verified in `DATABASE/pokemon.json`, `DATABASE/species.json`, `DATABASE/evolution.json`, and `REFERENCES/REFERENCE_INDEX.json` (100% 2D reference coverage collected).

### POKÉMON 01 — CHARIZARD (`#0006`, Evolution Chain `#2`)
- **Why Selected**: Stress-tests **flying anatomy**, large articulated wings, multi-segment neck/tail rigging, **emissive flame materials**, **dual Mega Evolutions**, and a **3-stage linear evolution chain**.
- **Verified Database Relationships**:
  - Evolution chain: `charmander` (`#0004`, Lv. 16) -> `charmeleon` (`#0005`, Lv. 36) -> `charizard` (`#0006`).
  - Core forms: `charizard` (standard), `charizard-mega-x` (Mega Evolution — Fire/Dragon, black/cyan palette, blue mouth flames, shoulder spikes), `charizard-mega-y` (Mega Evolution — Fire/Flying, streamlined horns, torn wing edges, forearm fins).
  - Note on Gigantamax: `charizard-gmax` exists in PokéAPI (`gigantamax` category) and references are cached; excluded from core prototype scope unless explicitly requested by user.
  - Shiny variants: Verified available for all stages and both Megas.

### POKÉMON 02 — EEVEE (`#0133`, Evolution Chain `#67`)
- **Why Selected**: Stress-tests **quadruped anatomy**, soft fur/collar silhouette modeling, expressive ears/tail, **gender difference** (female Eevee heart-shaped tail pattern), and the most demanding **8-way branching evolution tree** in the franchise.
- **Verified Database Relationships**:
  - Evolution chain: `eevee` (`#0133`) ->
    - `vaporeon` (`#0134`, Water Stone — aquatic fin/tail anatomy + swim animation)
    - `jolteon` (`#0135`, Thunder Stone — spiky fur silhouette)
    - `flareon` (`#0136`, Fire Stone — voluminous flame-fluff collar & tail)
    - `espeon` (`#0196`, Friendship + Day — sleek feline proportions, forked tail, forehead gem)
    - `umbreon` (`#0197`, Friendship + Night — emissive glowing ring markings)
    - `leafeon` (`#0470`, Leaf Stone / Moss Rock — organic leaf appendages)
    - `glaceon` (`#0471`, Ice Stone / Ice Rock — faceted icy hair/ear shapes)
    - `sylveon` (`#0700`, Fairy move + Friendship/Affection — ribbon/feeler bones)
  - Note on non-core varieties: `eevee-starter` and `eevee-gmax` exist in PokéAPI; `eevee-starter` is excluded as a Let's Go partner duplicate and `eevee-gmax` is optional.
  - Shiny variants: Verified available for Eevee and all 8 Eeveelutions.

### POKÉMON 03 — MEOWTH (`#0052`, Evolution Chain `#22`)
- **Why Selected**: Stress-tests **regional forms**, **form-specific branching evolutions**, **biped-to-quadruped evolution transition**, **metallic material channels** (forehead koban coin & Perrserker steel claws), and sharply distinct silhouettes within one species ID.
- **Verified Database Relationships**:
  - Kanto line: `meowth` (`#0052`, standard biped) -> `persian` (`#0053`, Lv. 28, sleek quadruped).
  - Alola line: `meowth-alola` (regional Dark-type biped) -> `persian-alola` (Friendship 160, round-headed quadruped).
  - Galar line: `meowth-galar` (regional Steel-type stocky bearded biped) -> `perrserker` (`#0863`, Lv. 28, Viking-horned steel biped).
  - Note on Gigantamax: `meowth-gmax` exists in PokéAPI and references are cached; optional unless requested.
  - Shiny variants: Verified available for all 6 core varieties.

---

## 2. Scope Option to Confirm at Stage A Gate

Because the 3 evolution chains span **20 core varieties** (6 Charizard-family? Actually 5 core: Charmander, Charmeleon, Charizard, Mega X, Mega Y; 9 Eevee-family: Eevee + 8 Eeveelutions; 6 Meowth-family: Kanto/Alolan/Galarian Meowth + Kanto/Alolan Persian + Perrserker), please confirm your preferred Stage B execution pacing:

- **Option A — Full Prototype Families (Recommended, Staged Sub-Milestones)**:
  - **Sub-milestone B1 (Core Hero Trio + Forms — 6 models)**: `charizard`, `charizard-mega-x`, `charizard-mega-y`, `eevee`, `meowth`, `meowth-alola`, `meowth-galar` (7 forms + shinies) — reviewed & approved first so you validate the visual bar early!
  - **Sub-milestone B2 (Evolution Packages — 13 models)**: `charmander`, `charmeleon`, `persian`, `persian-alola`, `perrserker`, and all 8 Eeveelutions (`vaporeon`..`sylveon`) + shinies, built directly on the B1-validated visual standard.
- **Option B — Full 20-Model Prototype Package All Together**: Deliver all 20 varieties across the 3 families before the Stage B gate.
- **Option C — Custom Selection**: Replace any of the 3 proposed Pokémon before Stage B starts.
