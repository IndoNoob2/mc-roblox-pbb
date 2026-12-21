# ASSET MANIFEST & REPLACEMENT PLAN (MILESTONE 0)

> **Purpose:** Replace all `5,172` external Roblox asset IDs identified in [ASSET_INVENTORY.md](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/09_ASSETS/ASSET_INVENTORY.md) with 100% original, legally clean Minecraft Bedrock Resource Pack assets.  
> **Namespace:** `roria_rpg` | **Zero unauthorized Roblox downloads or conversions.**

---

## Tier 1 — MVP Core Assets (Generated & Verified in Milestone 0)

| Asset Group | Quantity | Resource Pack Paths | Usage in Game |
|---|---:|---|---|
| **Capture Balls (Standard + 18 Custom Type Balls)** | **31** | `textures/items/balls/<ball_id>.png` + `textures/item_texture.json` | Bag UI, Battle Capture, Shop, PC Icons |
| **Gym Badges (Gyms 1–8)** | **8** | `textures/ui/roria/badges/badge_1..8.png` | Trainer Card, Progression HUD |
| **Currencies (Pokédollar, BP, Crystals)** | **3** | `textures/ui/roria/currency/{money,bp,crystals}.png` | Shops, Crystal Shop, Trainer Card |
| **Bag Pouch & Menu Icons** | **6** | `textures/ui/roria/pouch/{items,medicine,balls,berries,key,tms}.png` | Bag UI (`ActionFormData` button icons) |
| **Ro-Power Group Icons (7 Groups)** | **7** | `textures/ui/roria/ropowers/group_1..7.png` | Ro-Powers Shop & Active Boosts |
| **Mining Tools & Stamp Icons** | **4** | `textures/ui/roria/mining/{drill,dynamite,fossil_egg}.png`, `textures/ui/roria/stamps/capsule.png` | Underwater Mining & PB Stamps |
| **Base Creature 3D Entity Model & Animations** | **1 model + 18 type palettes (Normal + Shiny)** | `models/entity/roria_creature.geo.json`, `textures/entity/creature/type_*.png`, `animations/roria_creature.animation.json`, `render_controllers/roria_creature.render_controllers.json`, `entity/roria_creature.entity.json` | Visual 3D creature projection driven by `roria_rpg:is_shiny` & `roria_rpg:type_index` entity properties |
| **Battle & Overworld Particles** | **5** | `particles/roria_{capture_burst,shiny_sparkle,hit_impact,level_up,heal_pulse}.particle.json` | Capture burst, Shiny entrance, Attack impact, Level up, Nurse Joy heal |
| **Audio Event Mapping (`sound_definitions.json`)** | **12 events** | `sounds/sound_definitions.json` (mapped to legal vanilla Bedrock sound files as placeholders until custom `.ogg` audio is supplied) | UI click, battle start, hit, super effective, capture success/fail, shiny chime, level up, heal, evolution |

---

## Tier 2 — Custom Audio & Expanded Creature Models (Post-MVP Expansion)
- Replace `sound_definitions.json` placeholder entries with bespoke `.ogg` BGM tracks (zone themes, wild/trainer/gym battle themes) and individual creature cry `.ogg` clips.
- Add bespoke `.geo.json` models & animations per starter/legendary/featured creature family, overriding the base typed creature template.

## Tier 3 — World Props & Vehicles (Deferred With Map Phase)
- Hoverboard rideable entity geometry & textures (`Basic` / `Deluxe`).
- UMV Submarine model & underwater bubbles particles.
- Custom NPC skins (Nurse Joy, Poké Mart Clerk, Gym Leaders, Trainers) and PB Stamps particle texture atlases.
