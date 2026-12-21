# Pokémon Database Report — Phase A2

**Generated At**: `2026-12-14T20:22:06+08:00`  
**Primary Source**: PokéAPI (`https://graphql.pokeapi.co/v1beta2`)  
**Raw Cache**: `D:\POKEMON_BEDROCK_PROJECT\CACHE\pokeapi\`

## 1. Database Inventory
| File | Records | Size (KB) |
| :--- | ---: | ---: |
| `DATABASE/species.json` | 1,025 | 675.2 |
| `DATABASE/pokemon.json` | 1,351 | 3,099.2 |
| `DATABASE/forms.json` | 1,579 | 2,645.5 |
| `DATABASE/evolution.json` | 540 | 308.9 |
| `DATABASE/database_index.json` | 1 | 1.8 |

## 2. Dataset Coverage Summary
- **National Pokédex Species**: `1,025`
- **Total Pokémon Varieties/Entries**: `1,351`
- **Total Form Records**: `1,579`
- **Evolution Chains**: `540` (`484` evolution transitions, `19` branching chains)
- **Species with Gender Differences**: `102`
- **Pokémon Entries with Shiny Reference Available**: `1,347` / `1,351`
- **Mega Evolution Entries**: `97`
- **Regional Form Entries**: `60`
- **Gigantamax Entries**: `34`

### Species by Generation
| Generation | Species Count |
| :--- | ---: |
| `generation-i` | 151 |
| `generation-ii` | 100 |
| `generation-iii` | 135 |
| `generation-iv` | 107 |
| `generation-v` | 156 |
| `generation-vi` | 72 |
| `generation-vii` | 88 |
| `generation-viii` | 96 |
| `generation-ix` | 120 |

### Form Categories (`forms.json`)
| Category | Form Records |
| :--- | ---: |
| `alternate_form` | 236 |
| `gigantamax` | 34 |
| `mega_evolution` | 97 |
| `primal` | 2 |
| `regional_form` | 60 |
| `standard` | 1,139 |
| `totem` | 11 |

## 3. Proposed Prototype Families Verified in Database
Found `3` evolution chains covering `15` species and `24` Pokémon variety entries:

### Evolution Chain #2 (`charmander, charmeleon, charizard`)
- **Branching**: `False`
  - `charmander` -> `charmeleon` (trigger=level-up; min_level=16)
  - `charmeleon` -> `charizard` (trigger=level-up; min_level=36)
- **Varieties in API**: `charmander` (standard, shiny=yes), `charmeleon` (standard, shiny=yes), `charizard` (standard, shiny=yes), `charizard-mega-x` (mega_evolution, shiny=yes), `charizard-mega-y` (mega_evolution, shiny=yes), `charizard-gmax` (gigantamax, shiny=yes)

### Evolution Chain #22 (`meowth, persian, perrserker`)
- **Branching**: `True`
  - `meowth` -> `persian` (trigger=level-up; min_level=28, trigger=level-up; min_happiness=160; required_pokemon_form=meowth-alola; evolved_pokemon_form=persian-alola)
  - `meowth` -> `perrserker` (trigger=level-up; min_level=28; required_pokemon_form=meowth-galar)
- **Varieties in API**: `meowth` (standard, shiny=yes), `persian` (standard, shiny=yes), `perrserker` (standard, shiny=yes), `meowth-alola` (regional_form, shiny=yes), `persian-alola` (regional_form, shiny=yes), `meowth-galar` (regional_form, shiny=yes), `meowth-gmax` (gigantamax, shiny=yes)

### Evolution Chain #67 (`eevee, vaporeon, jolteon, flareon, espeon, umbreon, leafeon, glaceon, sylveon`)
- **Branching**: `True`
  - `eevee` -> `vaporeon` (trigger=use-item; item=water-stone; required_pokemon_form=eevee)
  - `eevee` -> `jolteon` (trigger=use-item; item=thunder-stone; required_pokemon_form=eevee)
  - `eevee` -> `flareon` (trigger=use-item; item=fire-stone; required_pokemon_form=eevee)
  - `eevee` -> `espeon` (trigger=level-up; min_happiness=160; time_of_day=day; required_pokemon_form=eevee)
  - `eevee` -> `umbreon` (trigger=level-up; min_happiness=160; time_of_day=night; required_pokemon_form=eevee)
  - `eevee` -> `leafeon` (trigger=level-up; location=eterna-forest; required_pokemon_form=eevee, trigger=level-up; location=pinwheel-forest; required_pokemon_form=eevee, trigger=level-up; location=kalos-route-20; required_pokemon_form=eevee, trigger=use-item; item=leaf-stone; required_pokemon_form=eevee, trigger=level-up; location=petalburg-woods; required_pokemon_form=eevee, trigger=level-up; location=lush-jungle; required_pokemon_form=eevee, trigger=use-item; item=leaf-stone; required_pokemon_form=eevee, trigger=level-up; location=eterna-forest; required_pokemon_form=eevee)
  - `eevee` -> `glaceon` (trigger=level-up; location=sinnoh-route-217; required_pokemon_form=eevee, trigger=level-up; location=twist-mountain; required_pokemon_form=eevee, trigger=level-up; location=frost-cavern; required_pokemon_form=eevee, trigger=use-item; item=ice-stone; required_pokemon_form=eevee, trigger=level-up; location=shoal-cave; required_pokemon_form=eevee, trigger=level-up; location=mount-lanakila; required_pokemon_form=eevee, trigger=use-item; item=ice-stone; required_pokemon_form=eevee, trigger=level-up; location=sinnoh-route-217; required_pokemon_form=eevee)
  - `eevee` -> `sylveon` (trigger=level-up; min_affection=2; known_move_type=fairy; required_pokemon_form=eevee, trigger=level-up; min_happiness=160; known_move_type=fairy; required_pokemon_form=eevee)
- **Varieties in API**: `eevee` (standard, shiny=yes), `vaporeon` (standard, shiny=yes), `jolteon` (standard, shiny=yes), `flareon` (standard, shiny=yes), `espeon` (standard, shiny=yes), `umbreon` (standard, shiny=yes), `leafeon` (standard, shiny=yes), `glaceon` (standard, shiny=yes), `sylveon` (standard, shiny=yes), `eevee-starter` (alternate_form, shiny=yes), `eevee-gmax` (gigantamax, shiny=yes)

## 4. Unavailable Data & Honest API Limitations
- PokéAPI does **not** supply 3D geometry, topology, UV maps, rigs, animations, or PBR textures.
- PokéAPI does **not** supply orthographic side-view turnaround sheets; side/3D proportions must be derived during Blender modeling from official artwork + Home 3D renders + anatomical analysis.
- Entries lacking `official_artwork_shiny` or `back_default` are recorded honestly as `null` rather than fabricated.
- Certain regional/event-specific evolution conditions are stored verbatim as returned by PokéAPI.
