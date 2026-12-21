# 07 — Owner Runtime Test Result Template (Stage 7J)

Copy this template, fill in what you observed in Minecraft Bedrock 1.26.60, and send it back to Hermes. You can leave any untested item as `NOT TESTED`.

---

## Test Environment
- Date tested:
- Minecraft Bedrock version: (e.g. 1.26.60)
- Platform / GPU: (e.g. Windows 11, GPU model)
- Graphics mode: (e.g. Standard / Vibrant Visuals / Deferred Technical Preview / RTX)
- Content Log errors/warnings on world load: (None / paste or attach screenshot)

---

## 1. Pack Loading & Fallback Entity
- T-LOAD-RP (Resource Pack v1.0.0 loads cleanly): PASS / FAIL / BLOCKED / NOT TESTED
  Notes:
- T-LOAD-BP (Behavior Pack v1.0.0 loads cleanly): PASS / FAIL / BLOCKED / NOT TESTED
  Notes:
- T-FALLBACK (`roria_rpg:creature` spawns and renders normally): PASS / FAIL / BLOCKED / NOT TESTED
  Notes:

---

## 2. Per-Pokémon Visual, Shiny, Animation & Collision Results

### Charizard Mega X (`roria_rpg:charizard_mega_x`)
- T-GEO-01 (Model visible, proportions, UVs, no holes/floating parts): PASS / FAIL / BLOCKED / NOT TESTED
  Notes / Screenshot:
- T-PBR-01 (Shading / MER / flame appearance): PASS / FAIL / BLOCKED / NOT TESTED
  Notes:
- T-SHINY-01 (Normal -> Shiny -> Normal transition): PASS / FAIL / BLOCKED / NOT TESTED
  Notes / Screenshot:
- T-ANIM-01 (Idle / Walk / Run / Attack returns to idle / Special Attack returns to idle): PASS / FAIL / BLOCKED / NOT TESTED
  Notes:
- T-COL-01 (Collision size & feet on ground): PASS / FAIL / BLOCKED / NOT TESTED
  Notes:

### Eevee (`roria_rpg:eevee`)
- T-GEO-02 (Model visible, proportions, UVs, no holes/floating parts): PASS / FAIL / BLOCKED / NOT TESTED
  Notes / Screenshot:
- T-SHINY-02 (Normal -> Shiny -> Normal transition): PASS / FAIL / BLOCKED / NOT TESTED
  Notes / Screenshot:
- T-ANIM-02 (Idle / Walk / Run / Attack returns to idle / Special Attack returns to idle): PASS / FAIL / BLOCKED / NOT TESTED
  Notes:
- T-COL-02 (Collision size & feet on ground): PASS / FAIL / BLOCKED / NOT TESTED
  Notes:

### Umbreon (`roria_rpg:umbreon`)
- T-GEO-03 (Model visible, proportions, UVs, no holes/floating parts): PASS / FAIL / BLOCKED / NOT TESTED
  Notes / Screenshot:
- T-PBR-03 (Shading / MER / yellow & blue ring appearance): PASS / FAIL / BLOCKED / NOT TESTED
  Notes:
- T-SHINY-03 (Normal -> Shiny -> Normal transition): PASS / FAIL / BLOCKED / NOT TESTED
  Notes / Screenshot:
- T-ANIM-03 (Idle / Walk / Run / Attack returns to idle / Special Attack returns to idle): PASS / FAIL / BLOCKED / NOT TESTED
  Notes:
- T-COL-03 (Collision size & feet on ground): PASS / FAIL / BLOCKED / NOT TESTED
  Notes:

### Perrserker (`roria_rpg:perrserker`)
- T-GEO-04 (Model visible, proportions, UVs, idle claws vs attack blades clean): PASS / FAIL / BLOCKED / NOT TESTED
  Notes / Screenshot:
- T-PBR-04 (Shading / MER / metallic helmet & claws appearance): PASS / FAIL / BLOCKED / NOT TESTED
  Notes:
- T-SHINY-04 (Normal -> Shiny -> Normal transition): PASS / FAIL / BLOCKED / NOT TESTED
  Notes / Screenshot:
- T-ANIM-04 (Idle / Walk / Run / Attack blade swap & return / Special Attack return): PASS / FAIL / BLOCKED / NOT TESTED
  Notes:
- T-COL-04 (Collision size & feet on ground): PASS / FAIL / BLOCKED / NOT TESTED
  Notes:

---

## 3. Performance Tests
- T-PERF-A (1 entity): PASS / FAIL / BLOCKED / NOT TESTED | Observed FPS / feel:
- T-PERF-B (10 entities): PASS / FAIL / BLOCKED / NOT TESTED | Observed FPS / feel:
- T-PERF-C (20 entities): PASS / FAIL / BLOCKED / NOT TESTED | Observed FPS / feel:
- T-PERF-D (30 entities): PASS / FAIL / BLOCKED / NOT TESTED | Observed FPS / feel:
- Cleanup (`/kill @e[family=roria_pilot]`): PASS / FAIL / NOT TESTED

---

## 4. Issues Found / Additional Notes
(List any visual glitches, animation bugs, Content Log messages, or screenshots/video paths here.)
1.
2.
3.
