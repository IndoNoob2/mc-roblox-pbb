# 06 — Owner Runtime Testing Guide (Stage 7)

Target Version: Minecraft Bedrock Edition 1.26.60
Add-on Version: `1.0.0` (Pilot Integration — 4 Pokémon + Fallback Entity)
Add-on Source Folder: `D:\ATLAS\mcporting\bedrock_addon`

This guide is written for manual live testing inside Minecraft Bedrock. You do not need to edit any JSON files or run scripts. If anything fails, record what you see and take a screenshot or short clip.

---

## A. Installation and Pack Loading (Safe — Does Not Touch Existing Worlds)

### Step 1: Locate your Minecraft Bedrock `com.mojang` folder
Open File Explorer and check which of these two locations exists on your PC (newer Windows 11 Bedrock builds use the first; classic UWP installs use the second):

1. Newer GDK / Windows 11 Bedrock:
   `%AppData%\Minecraft Bedrock\Users\Shared\games\com.mojang\`
2. Classic UWP Bedrock:
   `%LocalAppData%\Packages\Microsoft.MinecraftUWP_8wekyb3d8bbwe\LocalState\games\com.mojang\`

(Tip: paste the path into the File Explorer address bar and press Enter.)

### Step 2: Copy the two pilot packs into the development folders
Do NOT overwrite any existing packs with different names.

1. Copy the folder:
   `D:\ATLAS\mcporting\bedrock_addon\behavior_pack`
   into `com.mojang\development_behavior_packs\`
   and rename the copied folder to `roria_rpg_pilot_bp`.
2. Copy the folder:
   `D:\ATLAS\mcporting\bedrock_addon\resource_pack`
   into `com.mojang\development_resource_packs\`
   and rename the copied folder to `roria_rpg_pilot_rp`.

### Step 3: Enable Content Logs (so you can see any load errors)
1. Launch Minecraft Bedrock 1.26.60.
2. Go to **Settings -> Creator**.
3. Turn ON **Enable Content Log File** and **Enable Content Log GUI**.

### Step 4: Create a dedicated testing world
Do NOT load this pilot into your personal survival world.

1. Click **Play -> Create New -> Create New World**.
2. Name it: `Roria Pilot Test`
3. Under **General**:
   - Game Mode: **Creative**
   - Difficulty: **Peaceful**
4. Under **Advanced**:
   - Flat World: **ON**
5. Under **Cheats**:
   - Cheats: **ON**
   - Always Day: **ON** (optional, makes visual inspection easier)
   - Do Daylight Cycle: **OFF** (optional)
6. Under **Resource Packs -> Available**:
   - Find **Roria RPG (Resource Pack)** (version `1.0.0`) and click **Activate**.
   - Check the **Active** tab to confirm it shows version `1.0.0`.
7. Under **Behavior Packs -> Available**:
   - Find **Roria RPG (Behavior Pack)** (version `1.0.0`) and click **Activate**.
   - Check the **Active** tab to confirm it shows version `1.0.0`.
8. Do NOT turn on any Experimental toggles (this pilot uses stable APIs only).
9. Click **Create**.

### Step 5: Check for load errors
- Watch the top-left Content Log overlay when the world loads.
- Record any yellow warnings or red errors (take a screenshot if any appear).
- Press `T` or `/` to open chat and confirm commands work.

---

## B. Entity Spawning

Open chat (press `/` on keyboard) and type each command one at a time. Stand on open flat ground so entities spawn 3 blocks in front of you.

1. Charizard Mega X:
   `/summon roria_rpg:charizard_mega_x ~ ~ ~3`
2. Eevee:
   `/summon roria_rpg:eevee ~ ~ ~3`
3. Umbreon:
   `/summon roria_rpg:umbreon ~ ~ ~3`
4. Perrserker:
   `/summon roria_rpg:perrserker ~ ~ ~3`
5. Fallback Entity (must still work):
   `/summon roria_rpg:creature ~ ~ ~3`

To safely clear one entity before spawning the next:
`/kill @e[type=roria_rpg:charizard_mega_x]`
(Replace the entity ID, or clear all pilot entities with `/kill @e[family=roria_pilot]`.)

---

## C. Geometry and Visual Inspection (Per Pokémon)

Spawn one Pokémon at a time and walk all the way around it (front, left, right, back, top).

Check every item:
- **Model visibility**: Is the 3D model visible at all? (Note: all 4 models use `poly_mesh` 3-vertex triangles, which is unverified in Bedrock 1.26.60 until you check.)
- **Proportions & scale**: Does the size look reasonable next to the player?
- **Texture mapping & UVs**: Are eyes, mouth, markings, rings, and paws in the right places without stretching or scrambled colors?
- **Surface shading / PBR**:
  - Charizard Mega X: check black/blue body and blue flames (has MER + texture_set).
  - Umbreon: check dark body and yellow rings (has MER + texture_set, 1024x1024).
  - Perrserker: check metallic helmet/claws and dark fur (has MER + texture_set).
  - Eevee: check clean matte brown fur and cream ruff (no MER by design).
- **Missing faces / holes**: Look closely at wings, neck, under-chin, tail base, and legs for see-through holes.
- **Floating or misplaced parts**: Check ears, tail flame, wings, Perrserker claws/blades (in idle, only small idle claws should show — NOT both idle claws and long attack blades overlapping).

What **PASS** looks like: Solid 3D creature, clean textures, eyes/markings properly placed, no missing faces, no floating detached pieces.
What **FAIL** looks like: Invisible entity (only shadow visible), purple/black checkerboard texture, inside-out/missing faces, scrambled UVs, or detached floating limbs.

---

## D. Normal and Shiny Texture Tests

Spawn one Pokémon at a time (starts in Normal form).

1. Confirm Normal texture appears.
2. Turn Shiny **ON**:
   `/event entity @e[type=roria_rpg:eevee,c=1] roria_rpg:set_shiny_on`
   (Replace `roria_rpg:eevee` with `roria_rpg:charizard_mega_x`, `roria_rpg:umbreon`, or `roria_rpg:perrserker`.)
3. Verify Shiny colors appear immediately:
   - Charizard Mega X Shiny: greenish-teal body accents / shiny palette.
   - Eevee Shiny: pale silver/white coat.
   - Umbreon Shiny: blue rings instead of yellow rings.
   - Perrserker Shiny: golden/warm metallic shiny palette.
4. Turn Shiny **OFF** (return to Normal):
   `/event entity @e[type=roria_rpg:eevee,c=1] roria_rpg:set_shiny_off`
5. Verify it returns cleanly to the Normal texture with no flicker, missing texture, or broken shading.

---

## E. Animation Tests (Per Pokémon)

All 4 pilot Pokémon expose 5 animation states for testing: `idle`, `walk`, `run`, `attack`, `special_attack`.

Run each command on the currently spawned Pokémon (replace `<id>` with `charizard_mega_x`, `eevee`, `umbreon`, or `perrserker`):

1. **Idle (forced)**:
   `/event entity @e[type=roria_rpg:<id>,c=1] roria_rpg:anim_idle`
   Expected: Gentle breathing/idle loop. (Perrserker: idle claws visible, attack blades hidden.)
2. **Walk (forced)**:
   `/event entity @e[type=roria_rpg:<id>,c=1] roria_rpg:anim_walk`
   Expected: Smooth looping walk cycle.
3. **Run (forced)**:
   `/event entity @e[type=roria_rpg:<id>,c=1] roria_rpg:anim_run`
   Expected: Faster looping run cycle.
4. **Attack (one-shot)**:
   `/event entity @e[type=roria_rpg:<id>,c=1] roria_rpg:anim_attack`
   Expected: Plays attack animation ONCE, then automatically returns to idle/auto without getting stuck or looping forever. (Perrserker: long attack blades should appear during attack and retract back to idle claws afterward.)
5. **Special Attack (one-shot)**:
   `/event entity @e[type=roria_rpg:<id>,c=1] roria_rpg:anim_special_attack`
   Expected: Plays special attack animation ONCE, then automatically returns to idle/auto.
6. **Auto locomotion**:
   `/event entity @e[type=roria_rpg:<id>,c=1] roria_rpg:anim_auto`
   Expected: Idles when standing still; plays walk animation when the entity naturally strolls.

**Intentionally NOT exposed in this pilot** (do not test these yet):
`fly`, `jump`, `damage`, `faint`, `victory`, `summon`, `return`, `mega_evolution`, `evolution`, `sleep`.

---

## F. Collision and Interaction Tests

For each of the 4 pilot Pokémon:
1. Walk directly into the Pokémon from front, side, and back.
   - Expected: You gently collide with it near its visual body (Charizard Mega X `1.6x2.2`, Eevee `0.7x0.9`, Umbreon `0.8x1.1`, Perrserker `0.9x1.2`).
2. Look at where the Pokémon's feet meet the ground.
   - Expected: Feet rest on the ground — not floating high above the grass and not sunk deep into the floor.
3. Try walking closely around the entity.
   - Expected: Hitbox is neither absurdly huge (blocking you far away) nor missing (walking straight through its center without pushback).

---

## G. Performance Tests (Incremental — Stop Early If Severe Lag Occurs)

Clear existing test entities first:
`/kill @e[family=roria_pilot]`

To check FPS/stutter: use your normal Windows/GPU overlay (e.g., Xbox Game Bar `Win+G` FPS counter or NVIDIA/AMD overlay) or visually note smoothness, frame drops, hitching, or freezes.

Run scenarios in order. **STOP immediately if an earlier scenario causes severe stuttering, freezes, or a crash — do NOT push to 30 if 10 or 20 already lags badly.**

| Scenario | Entity Count | How to Spawn |
|---|---|---|
| A | 1 | Spawn 1 `roria_rpg:charizard_mega_x` |
| B | 10 | Run `/summon` 10 times (mix of all 4 species, e.g. 3 Charizard Mega X, 3 Eevee, 2 Umbreon, 2 Perrserker) |
| C | 20 | Add 10 more (total 20 active) |
| D | 30 | Add 10 more (total 30 active) |

Cleanup after testing:
`/kill @e[family=roria_pilot]`
`/kill @e[type=roria_rpg:creature]`

---

## H. Evidence Collection Checklist

For each test category below, capture at least:
- **T-LOAD**: Screenshot of active pack list (`1.0.0`) + Content Log (if any messages appear).
- **T-GEO-01..04**: Front + back screenshot of each of the 4 Pokémon (Normal).
- **T-SHINY-01..04**: Screenshot of each of the 4 Pokémon in Shiny state.
- **T-ANIM-01..04**: Short 5–10s video or note confirming Idle, Walk, Run, Attack (returns to idle), Special Attack (returns to idle).
- **T-COL-01..04**: Ground-level screenshot showing feet contact and scale next to player.
- **T-FALLBACK**: Screenshot of `roria_rpg:creature` still spawning and rendering.
- **T-PERF-A..D**: Observed FPS / smoothness notes for each scenario reached.

---

## I. Troubleshooting (What Evidence to Collect — Do Not Edit Files Manually)

| Problem | What to Check & Collect |
|---|---|
| Resource Pack or Behavior Pack not listed | Confirm copied folders are directly inside `development_resource_packs` / `development_behavior_packs` and contain `manifest.json` directly inside them (not double-nested). Screenshot folder path. |
| Entity not recognized in `/summon` | Confirm Behavior Pack is active on the world and Cheats are ON. Screenshot Content Log errors. |
| Invisible entity (only shadow visible) | Likely `poly_mesh` 3-vertex triangle rendering issue in Bedrock 1.26.60. Take screenshot of shadow + Content Log errors. |
| Purple/black checkerboard texture | Texture reference or `.texture_set.json` load failure. Screenshot entity + Content Log. |
| Shiny command does not change texture | Check command output in chat (`Event ... triggered` vs error). Screenshot chat output + entity. |
| Animation not playing or stuck | Run `roria_rpg:anim_idle` to see if it unlocks; record which clip froze and screenshot Content Log. |
| Collision mismatch / floating / sinking | Take a side-view screenshot at ground level with entity standing on flat blocks. |
| Runtime error or crash | Screenshot Content Log GUI and locate `%LocalAppData%\...\logs\ContentLog__*.txt` (or `%AppData%\Minecraft Bedrock\...\logs\`). |
