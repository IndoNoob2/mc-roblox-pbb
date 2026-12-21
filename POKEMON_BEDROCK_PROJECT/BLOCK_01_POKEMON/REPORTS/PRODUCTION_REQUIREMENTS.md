# Technical Production Requirements — Phase A5

**Generated At**: `2026-12-14T20:22:00+08:00`  
**Stage**: `STAGE_A_SURVEY_AND_DISCOVERY` (Phase A5)  
**Primary Authoring Tool**: Blender `5.3.0` (`D:\Code\Blender\blender.exe`)  
**Bedrock Inspection Tool**: Blockbench `5.2.4` (`D:\Program Files\BlockBench\Blockbench.exe`)  
**Texture Editing Tool**: GIMP `3.2.8` (`D:\Program Files\GIMP 3\bin\gimp-3.2.exe`)

---

## 1. Visual Direction & Modeling Complexity Analysis (Stylized Smooth 3D)

Pokémon models MUST follow a **Stylized Smooth 3D** creature aesthetic: smooth, appealing organic silhouettes, expressive facial features, controlled smooth shading with crisp hard-edge accents on claws/horns/spikes, and clean stylized surface materials—**never** Minecraft-style cuboids, angular ultra-low-poly meshes, or bloated photorealistic sculpts.

### Quality Priority Order
1. Recognizable Pokémon identity.
2. Smooth and attractive silhouette.
3. Good proportions and anatomy.
4. Animation quality.
5. Performance and memory efficiency.
6. Texture resolution & avoiding unnecessary surface detail.

### Target Mesh Architecture (Dual-Output Pipeline)
1. **Master Editable Source (`.blend`)**:
   - Clean quad-dominant organic topology with edge loops around eyes, jaw, shoulders, hips, wings, and tail joints.
   - Smooth shading on organic forms with sharp edges/weighted normals on spikes, claws, horns, ear tips, and metallic accessories (e.g., Meowth's coin).
   - Target real-world scale anchored to PokéAPI `height_dm` (1 Minecraft block = 1.0 m) while preserving stylized appeal.
   - **Initial Triangle Budget (to be validated via Stage B prototypes & Bedrock testing)**:
     - **`~2,000 – 8,000` triangles** per standard creature model (smaller base stages toward `2,000–4,500`, complex/winged/Mega forms toward `4,500–8,000`).
   - Preserve editable `.blend` sources cleanly without accumulating oversized intermediate exports.
2. **Bedrock-Compatible Game-Ready Geometry (`.geo.json` via `poly_mesh`)**:
   - Uses Minecraft Bedrock's `poly_mesh` bone geometry (`normalized_uvs: true`, explicit `positions`, `normals`, `uvs`, `polys`) rather than `cubes` so the stylized smooth silhouette is preserved inside Bedrock.
   - Anatomical parts are cleanly partitioned to their driving bones with clean joint collars/sockets so rotations animate cleanly without mesh gaps in Bedrock's per-bone transform model.

---

## 2. Texture, Material & Shiny Variant Complexity

- **Default Game-Ready Texture Resolution**: **`512x512`** PNG (efficient UV layouts and atlases where appropriate).
- **High-Complexity Exception**: **`1024x1024`** only when visual complexity genuinely justifies it (e.g., Mega Charizard X/Y with detailed wing membranes & flame accents).
- **Stylized Material Separation (Clean, Not Over-Engineered)**:
  - `BASE_COLOR/` — Clean stylized color blocking with subtle tonal shading; **Shiny variants reuse 100% of geometry, UVs, rigs, and animations** with a swapped texture.
  - `ROUGHNESS/` — Visually clear surface contrast (matte fur/skin vs. satin scales vs. glossy eyes vs. polished metal) without noisy photorealistic micro-detail.
  - `METALLIC/` — Only where genuinely metallic (e.g., Meowth's forehead coin, Perrserker's steel claws/helm).
  - `EMISSIVE/` — Only where genuinely glowing (e.g., Charizard/Charmander tail flames, Mega Charizard X mouth flames, Umbreon rings).
  - `NORMAL/` & `TRANSPARENCY/` — Used sparingly and only when adding clear silhouette/surface value.
- **Bedrock Packing**:
  - Standard Bedrock Base Color PNG (`512x512` default) + optional lightweight `.texture_set.json` (`_mer.png`) where metallic/emissive/roughness separation is needed.

---

## 3. Rigging & Skeleton Archetypes

Do NOT force all Pokémon into a single skeleton. Stage B validates three distinct anatomical archetypes:

| Archetype | Prototype Example | Core Bone Hierarchy | Special Rig Requirements |
| :--- | :--- | :--- | :--- |
| **Winged Biped / Dragon** | Charizard, Mega X, Mega Y | `root -> pelvis -> spine_1..2 -> chest -> neck_1..2 -> head (+ jaw)`, `wing_l/r (shoulder, elbow, wrist, fingers)`, `arm_l/r`, `leg_l/r`, `tail_1..4 + tail_flame` | Multi-joint wing fold/flap mechanics, long neck pitch, multi-segment tail sway, emissive flame bone |
| **Quadruped Canine/Feline** | Eevee, Eeveelutions, Persian | `root -> pelvis -> spine_1..2 -> chest -> neck -> head (+ jaw, ear_l/r)`, `front_leg_l/r (3-joint)`, `back_leg_l/r (3-joint)`, `tail_1..3` | Fluffy collar deformation, expressive long ears, quadruped walk/run/gallop cycle, Vaporeon/Sylveon appendage bones (fins, ribbons) |
| **Stylized Biped / Regional Variants** | Meowth, Alolan Meowth, Galarian Meowth, Perrserker | `root -> pelvis -> spine -> chest -> head (+ jaw, ear_l/r, whiskers/beard)`, `arm_l/r`, `leg_l/r`, `tail_1..3` | Distinct posture & proportions per regional form (agile upright Kanto, smug slender Alolan, stocky bearded Galarian), quadruped evolution transition to Persian |

---

## 4. Animation Requirements

All animations authored at **24 or 30 FPS** in Blender NLA/Actions, exported to Bedrock `.animation.json` with verified bone names and looping metadata:

| Category | Target Clips | Prototype Application Notes |
| :--- | :--- | :--- |
| **Movement** | `idle`, `walk`, `run`, `jump`, `fly`, `swim` | `fly` for Charizard / Mega X / Mega Y; `swim` for Vaporeon; ground locomotion tailored to biped vs. quadruped |
| **Battle** | `attack`, `special_attack`, `damage`, `faint`, `victory` | Species-distinct attacks (e.g., Flamethrower / Wing Attack for Charizard, Swift / Bite for Eevee, Scratch / Pay Day for Meowth) |
| **Interaction** | `summon`, `return` | Consistent scale/pose pop-in & recall curves |
| **Transformation** | `evolution`, `mega_evolution` | Charizard -> Mega X/Y flare-up pose; evolution anticipation pose |
| **Status** | `sleep`, `poison`, `paralysis`, `burn`, `freeze` | Adapted per anatomy (e.g., curled-up sleep for Eevee/Meowth, folded-wing sleep for Charizard) |

---

## 5. Alternate Forms, Regional Forms & Mega Evolutions Strategy

- **Shared-Base Modifiers vs. Dedicated Sculpt**:
  - **Shiny Variants**: 100% shared geometry, UV, rig, and animations; separate texture set.
  - **Mega Evolutions** (Mega Charizard X & Y): Share core rig naming conventions with base Charizard, with distinct sculpted silhouette geometry (shoulder spikes, wing membrane shape, horn/snout structure, extra wrist fins on Mega Y) and form-specific materials/emissives.
  - **Regional Forms** (Alolan & Galarian Meowth): Dedicated head/body proportions and materials (e.g., Galarian beard/brow/coin vs. Alolan head shape/palette) while keeping consistent rig naming conventions.
  - **Branching Evolutions** (Eevee -> 8 Eeveelutions): Share a standardized quadruped rig topology template, with bespoke species silhouettes, ear/tail/collar anatomy, and form-specific bones (e.g., Sylveon ribbons, Vaporeon tail fin).

---

## 6. Estimated Storage Requirements (Drive D: 185.46 GB Free)

| Scope | Breakdown | Estimated Storage |
| :--- | :--- | ---: |
| **Stage A (Completed)** | Raw PokéAPI cache (~72 MB) + Database JSONs (~6.7 MB) + Minimal Prototype References (~11.8 MB) + Reports | `~95 MB` |
| **Stage B (3 Prototype Families)** | Editable `.blend` files with versioned revisions (`V001..APPROVED`), `1024px` source PNGs, preview renders, Bedrock exports (core 3 hero families + variants) | `~1.5 – 4.0 GB` |
| **Stage C (Full Mass Production — 1,025 species / 1,351+ varieties)** | Full references (~750 MB) + Versioned `.blend` sources (~30–60 MB/variety) + Source PBR textures (~15–30 MB/variety) + Bedrock exports (~2–5 MB/variety) | `~65 – 120 GB` |

**Storage Verdict**: Drive D (`185.46 GB` free) comfortably fits Stage A, Stage B, and staged Stage C batches. For full National Pokédex mass production in Stage C, archival compression of superseded revisions into `BACKUPS/` and batch-by-batch storage monitoring will keep Drive D well within safe headroom.
