# ANIMATION STANDARD — BLOCK 01 Pokémon Asset System (V005 Baseline)

**Status:** Stage C Production Blueprint (Derived from Owner-Approved Stage B `V005`)  
**Effective Date:** `2026-12-16`  
**Engine Reference:** `SHARED_TOOLS/BLENDER/pokemon_v2_engine.py` (`sanitize_rigid_animations`)

---

## 1. Format & Keyframe Structure
- **Bedrock Format Version:** `"1.8.0"` across all `.animation.json` files.
- **Keyframe Encoding:** Explicit timestamped 3-vector keyframes (`"0.000": [x, y, z]`) across `rotation`, `position`, and `scale` channels (`253` total animations, `1,024` bone-channel tracks across the 20 approved `V005` species).
- **Zero Orphan Bone References:** Every animated bone name MUST exist in the species' `.geo.json` (`0` missing bone references across all `253` approved animations).

## 2. Mandatory Animation Set (`12–14` Clips per Species)
| Clip | Loop | Typical Duration | Scope |
| :--- | :---: | :---: | :--- |
| `idle` | `true` | `2.0s` | All species (20/20) |
| `walk` | `true` | `0.90–1.20s` | All species (20/20) |
| `run` | `true` | `0.55–0.75s` | All species (20/20) |
| `jump` | `false` | `0.75–0.90s` | All species (20/20) |
| `attack` | `false` | `0.75–0.90s` | All species (20/20) |
| `special_attack` | `false` | `1.00–1.30s` | All species (20/20) |
| `damage` | `false` | `0.55–0.60s` | All species (20/20) |
| `faint` | `false` | `1.00–1.20s` | All species (20/20) |
| `sleep` | `true` | `2.40–3.00s` | All species (20/20) |
| `summon` | `false` | `0.65–0.80s` | All species (20/20) |
| `return` | `false` | `0.45–0.65s` | All species (20/20) |
| `victory` | `false` | `1.20–1.40s` | All species (20/20) |
| `evolution` | `false` | `1.40–1.50s` | Evolvable base/mid stages (`charmander`, `charmeleon`, `eevee`, `meowth*`) |
| `mega_evolution` | `false` | `1.50s` | Mega-capable forms (`charizard`, `charizard-mega-x`, `charizard-mega-y`) |
| `fly` | `true` | `1.00s` | Winged fliers (`charizard*`) |
| `swim` | `true` | `1.10s` | Aquatic swimmers (`vaporeon`) |

## 3. Bedrock Axis & Rigid-Rig Sanitization (`sanitize_rigid_animations`)
- **Tail Yaw Fix:** Bedrock Euler `[X, Y, Z]` is `[pitch, yaw, roll]` (Y-up), unlike Blender Z-up. `sanitize_rigid_animations` MUST swap non-zero `Z` wag tracks on `tail*` bones to `Y` (`[rx, rz, 0.0]`) so tails wag horizontally instead of twisting (`tail_z_keys == 0` verified across all 20 species).
- **Collapsed Sub-Bone Pruning:** Drop tracks targeting empty collapsed sub-bones (`tail_2`, `tail_3`, `wing_outer_l/r`) so child attachments stay locked to their parent solid.
- **Two-State Toggle Keys:** On species with mutually exclusive state bones (`claws_idle_l/r` vs `blade_attack_l/r`), EVERY animation clip MUST explicitly key `[1,1,1]` / `[0,0,0]` scale so states never overlap. Preview renders evaluate frame 1 of `idle` (not unkeyed rest pose).

## 4. Animation Controller Wiring Requirement (Stage C / Integration)
- Stage B prototype `.entity.json` files currently declare only `4` clips (`idle`, `walk`, `run`, `attack`) and play only `idle`.
- For Minecraft Bedrock runtime integration, create a shared or archetype-based **Animation Controller** (`animation_controllers/roria_pokemon.animation_controllers.json`) driven by entity properties / Molang queries (`query.is_moving`, `query.is_in_water`, `query.property('roria_rpg:anim_state')`) to wire all `12–14` clips cleanly.
