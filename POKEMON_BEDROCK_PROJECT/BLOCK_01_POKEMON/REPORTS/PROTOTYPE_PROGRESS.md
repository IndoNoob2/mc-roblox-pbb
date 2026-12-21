# Stage B Prototype Progress — Complete (20 Varieties + 20 Shinies)

**Updated At**: `2026-12-14`  
**Status**: **`STAGE_B_COMPLETE_AWAITING_USER_APPROVAL`**  
**Overall Stage B QA**: **`181/181 PASS`** (`20/20` models, `0` cubes, `0` floating islands, `0` `.blend` leaks)  
**Test Bedrock Package**: `BLOCK_01_POKEMON/CONVERTED_ASSETS/pokemon_block01_prototypes_rp.mcpack` (**6.53 MB** compressed, 147 files, `PASS`)

---

## 1. POKÉMON 01 — Charizard Evolution Family (`5` Varieties + `5` Shinies)
| Variety | Milestone / Ver | Tris | Bones | Anims | MER PBR | VRAM | BVH Attached | QA |
| :--- | :---: | ---: | ---: | ---: | :---: | ---: | :---: | :---: |
| `charmander` (#0004) | B2 `V001` | 3,650 | 17 | 13 | Yes (Flame) | ~2.66 MB | 8/8 (0 float) | **PASS** |
| `charmeleon` (#0005) | B2 `V001` | 4,470 | 17 | 13 | Yes (Flame) | ~2.66 MB | 14/14 (0 float) | **PASS** |
| `charizard` (#0006) | B1 `V003` | 4,008 | 22 | 14 | Yes (Flame) | ~2.66 MB | 23/23 (0 float) | **PASS** |
| `charizard-mega-x` | B1 `V003` | 4,734 | 22 | 14 | Yes (Blue Flame) | ~2.66 MB | 35/35 (0 float) | **PASS** |
| `charizard-mega-y` | B1 `V003` | 3,974 | 22 | 14 | Yes (Flame) | ~2.66 MB | 23/23 (0 float) | **PASS** |

*Note: `charizard-gmax` is documented in the database (`forms.json`) as a Gigantamax form; standard, Mega X, Mega Y, and evolution stages are covered per Stage B prototype scope.*

## 2. POKÉMON 02 — Eevee Branching Evolution Family (`9` Varieties + `9` Shinies)
| Variety | Milestone / Ver | Tris | Bones | Anims | MER PBR | VRAM | BVH Attached | QA |
| :--- | :---: | ---: | ---: | ---: | :---: | ---: | :---: | :---: |
| `eevee` (#0133) | B1 `V003` | 3,400 | 18 | 13 | Base only | ~1.33 MB | 2/2 (0 float) | **PASS** |
| `vaporeon` (#0134) | B2 `V001` | 4,060 | 19 | 13 (incl. `swim`) | Base only | ~1.33 MB | 14/14 (0 float) | **PASS** |
| `jolteon` (#0135) | B2 `V001` | 3,540 | 18 | 12 | Base only | ~1.33 MB | 2/2 (0 float) | **PASS** |
| `flareon` (#0136) | B2 `V001` | 3,598 | 18 | 12 | Base only | ~1.33 MB | 2/2 (0 float) | **PASS** |
| `espeon` (#0196) | B2 `V001` | 3,096 | 17 | 12 | Yes (Gem) | ~2.66 MB | 2/2 (0 float) | **PASS** |
| `umbreon` (#0197) | B2 `V001` | 2,700 | 17 | 12 | Yes (Glow Rings) | ~2.66 MB | 1/1 (0 float) | **PASS** |
| `leafeon` (#0470) | B2 `V001` | 3,180 | 17 | 12 | Base only | ~1.33 MB | 7/7 (0 float) | **PASS** |
| `glaceon` (#0471) | B2 `V001` | 3,400 | 17 | 12 | Base only | ~1.33 MB | 2/2 (0 float) | **PASS** |
| `sylveon` (#0700) | B2 `V001` | 3,800 | 19 | 12 (ribbon sway) | Base only | ~1.33 MB | 3/3 (0 float) | **PASS** |

## 3. POKÉMON 03 — Meowth Regional Evolution Family (`6` Varieties + `6` Shinies)
| Variety | Milestone / Ver | Tris | Bones | Anims | MER PBR | VRAM | BVH Attached | QA |
| :--- | :---: | ---: | ---: | ---: | :---: | ---: | :---: | :---: |
| `meowth` (#0052) | B1 `V003` | 3,084 | 16 | 13 | Yes (Gold Coin) | ~2.66 MB | 8/8 (0 float) | **PASS** |
| `meowth-alola` | B1 `V003` | 3,084 | 16 | 13 | Yes (Gold Coin) | ~2.66 MB | 8/8 (0 float) | **PASS** |
| `meowth-galar` | B1 `V003` | 3,084 | 16 | 13 | Yes (Iron Coin) | ~2.66 MB | 8/8 (0 float) | **PASS** |
| `persian` (#0053) | B2 `V001` | 3,876 | 17 | 12 | Yes (Red Gem) | ~2.66 MB | 8/8 (0 float) | **PASS** |
| `persian-alola` | B2 `V001` | 3,876 | 17 | 12 | Yes (Blue Gem) | ~2.66 MB | 8/8 (0 float) | **PASS** |
| `perrserker` (#0863) | B2 `V001` | 3,906 | 16 | 12 | Yes (Iron Helm/Claws) | ~2.66 MB | 4/4 (0 float) | **PASS** |

---

## 4. Measured Storage & Performance Benchmarks (Actual Drive D Data)
- **Average Triangles per Variety**: **`3,623` tris** (squarely inside `2,000–8,000` Balanced target; `0` Minecraft cubes).
- **Average Master `.blend` Size**: **`~235 KB`** per variety (`8.88 MB` across all 41 historical + active `.blend` files).
- **Average Packaged Bedrock Runtime Size**: **`~334 KB` compressed** per variety (`6.53 MB` total for all 20 varieties + 20 Shinies in `pokemon_block01_prototypes_rp.mcpack`).
- **Extrapolated 1,351-Variety Runtime `.mcpack` Size**: **`~451 MB`** compressed (well below initial estimates!).
- **Total Project Footprint on Drive D**: **`91.13 MB`** (`~185.3 GB` free remaining).
