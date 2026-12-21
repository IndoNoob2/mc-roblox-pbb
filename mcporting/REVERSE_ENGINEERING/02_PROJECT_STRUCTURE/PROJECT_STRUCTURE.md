# PROJECT STRUCTURE MAPPING (PHASE 1)

> **Verification Status:** `VERIFIED` — 100.00% of all 20 inspected game DataModel service roots (`259,214` descendants, `259,234` total rows in `PROJECT_OBJECT_INVENTORY.csv`).  
> **Place:** `Pengujian Beta` (`placeId: 96084932696793`, `universeId: 10781386555`), `ReplicatedStorage.Version = "v12.11 - Z-Fighting & Overlap Cleanup"`.

---

## 1. Executive Structural Profile

This project is a **hybrid architecture**: a complete **Pokémon Brick Bronze (PBB)** client-server RPG framework stored predominantly inside `ServerStorage` (252,707 descendants = **97.49%** of all instances) and `ServerScriptService`, overlaid with **two major custom extensions**:
1. **Custom Mitis Town & Route 1 3D Overhaul (`v12.11`)**: `Workspace.World_Mitis_Route1` (3,351 descendants), `Workspace.World_Interiors_SkyPods` (410 descendants), `Workspace.JumpShelf_LowerLedge`, `ReplicatedStorage._MitisAssetTemplates` (148 descendants), `ReplicatedStorage._MitisSurfaceAppearances` (3 PBR appearances), `Lighting.MitisAtmosphere`/`ColorGrading`/`Bloom`, and custom `StarterPlayerScripts` (`DoorAndCameraController`, `AmbientWorldMotion`, `Lunch`, `HD Icon Remover`).
2. **Multi-Layer Admin & Operations Stack**: Custom `ServerScriptService.ServerModules.OwnerAdmin` (17 modules + 5 original backups in `ServerStorage.OwnerAdmin_Backups`), `Workspace.AdminPanel` (17 scripts + 129-descendant GUI), and `Workspace.HD Admin` (7 scripts + external loader `require(3239236979)`).

---

## 2. Service & Container Inventory (All 20 Inspected DataModel Services)

| Service / Container | Direct Children | Total Descendants | % of Game | Scripts | Primary Role |
|---|---:|---:|---:|---:|---|
| `ServerStorage` | 16 | 252,707 | 97.49% | 603 | Core PBB runtime: 73 MapChunks, 27 Indoors, 2 SubContexts, Models, 21 BattleData/Data tables, Plugins (client code), RuntimeModules, Utilities, Stuff, ThirdParty, Legacy/OwnerAdmin backups |
| `Workspace` | 11 | 3,996 | 1.54% | 26 | Active Mitis/Route1 rework world + SkyPod interiors + SpawnBox + AdminPanel + HD Admin + embedded documentation scripts |
| `ReplicatedStorage` | 7 | 1,136 | 0.44% | 4 | 32 static Remotes, shared Models (NPCs/misc), Mitis PBR asset templates & surface appearances, Preload, Animation, Version marker |
| `Lighting` | 14 | 1,006 | 0.39% | 1 | Day/night & Mitis Atmosphere/PostFX + **unexpected stored Models** (`oof` w/ 1 script, 6 Mountain NPCs, `Fixing`, `ImageLabel`) |
| `ServerScriptService` | 7 | 307 | 0.12% | 56 | Server entry (`SDriver`), 18 `ServerModules` (BattleEngine, PlayerDataService, DataPersistence, OwnerAdmin, etc.), `Test` harness, Badge/Shutdown scripts, `OverhaulNotes` |
| `StarterPlayer` | 2 | 41 | 0.02% | 39 | `StarterPlayerScripts` (38 scripts: Mitis controllers + legacy/disabled camera/control scripts) & `StarterCharacterScripts` (`Health`) |
| `StarterGui` | 3 | 10 | 0.00% | 2 | 2 minimal `ScreenGui` containers (6 & 1 desc) + `WalkThroughPlayers` (main RPG UI is built procedurally by `ServerStorage.Plugins.*`) |
| `ReplicatedFirst` | 3 | 4 | 0.00% | 2 | Custom loading screen (`Loading`), legacy chat override (`Chat`), `Pre-preload` audio folder |
| `TextChatService` | 4 | 4 | 0.00% | 0 | 4 default configs; `ChatVersion = Enum.ChatVersion.LegacyChatService` |
| `StarterPack` | 2 | 2 | 0.00% | 2 | 2 utility LocalScripts (`NoJump/Reset`, `AnimationOverload`) |
| `InsertService` | 1 | 1 | 0.00% | 0 | `InsertionHash` StringValue (`{1B08F65A-C774-4B32-AF6D-9155398DF5F0}`) |
| `Players` | 0 | 0 | 0.00% | 0 | Empty in Edit DataModel |
| `MaterialService` | 0 | 0 | 0.00% | 0 | Empty in Edit DataModel |
| `Teams` | 0 | 0 | 0.00% | 0 | Empty in Edit DataModel |
| `SoundService` | 0 | 0 | 0.00% | 0 | Empty in Edit DataModel |
| `Chat` | 0 | 0 | 0.00% | 0 | Empty in Edit DataModel |
| `LocalizationService` | 0 | 0 | 0.00% | 0 | Empty in Edit DataModel |
| `TestService` | 0 | 0 | 0.00% | 0 | Empty in Edit DataModel |
| `VoiceChatService` | 0 | 0 | 0.00% | 0 | Empty in Edit DataModel |
| `Packages` | 0 | 0 | 0.00% | 0 | Empty in Edit DataModel |

> **Note on Studio-Only Top-Level Services:** Internal Roblox Studio services (`CoreGui`, `CorePackages`, `Stats`, `DebuggerManager`, `MemStorageService`, `StylingService`, `VisualizationModeService`, etc.) are excluded from the game instance count (`259,214`). `AvatarSettings` had 0 readable descendants via script lookup in Edit mode (Studio UI exposes `DefaultAvatarRules` internally).

---

## 3. Instance Class Distribution (Top 35 of 85 Unique Classes)

| Rank | ClassName | Count | Share | Architectural Meaning |
|---:|---|---:|---:|---|
| 1 | `Part` | 160,104 | 61.77% | Base world/chunk/interior geometry primitives |
| 2 | `SpecialMesh` | 24,608 | 9.49% | Legacy PBB sculpted/tree/prop/character meshes |
| 3 | `WedgePart` | 15,058 | 5.81% | Slopes, roofs, cliffs, architectural geometry |
| 4 | `UnionOperation` | 11,690 | 4.51% | CSG union geometry across chunks/indoors |
| 5 | `Model` | 11,318 | 4.37% | Buildings, props, NPCs, Pokémon models, chunks, rooms |
| 6 | `CylinderMesh` | 10,588 | 4.08% | Columns, poles, rounded primitives |
| 7 | `BlockMesh` | 3,826 | 1.48% | Legacy scaled block meshes |
| 8 | `MeshPart` | 3,600 | 1.39% | Modern 3D meshes (heavily used in Mitis rework + assets) |
| 9 | `ManualWeld` | 2,219 | 0.86% | Legacy rigid joint welds on rigs/props |
| 10 | `Decal` | 1,933 | 0.75% | Signage, sprites, wall art, NPC faces |
| 11 | `SurfaceAppearance` | 1,864 | 0.72% | PBR materials (ColorMap/NormalMap/RoughnessMap) from Mitis rework |
| 12 | `SurfaceLight` | 1,381 | 0.53% | Interior/window area lighting |
| 13 | `PointLight` | 1,367 | 0.53% | Lamps, torches, glowing props |
| 14 | `Humanoid` | 953 | 0.37% | NPCs, trainers, statue/prop humanoids across chunks & indoors |
| 15 | `Shirt` | 905 | 0.35% | NPC clothing templates |
| 16 | `Texture` | 903 | 0.35% | Tiled ground/wall/roof textures |
| 17 | `Pants` | 900 | 0.35% | NPC clothing templates |
| 18 | `Weld` | 777 | 0.30% | Model assembly welds |
| 19 | `ModuleScript` | 687 | 0.27% | Core server/client logic, 21 data tables, 470 `.Interact` NPC scripts |
| 20 | `Motor6D` | 610 | 0.24% | Rigged joints for characters/NPCs/animations |
| 21 | `SpotLight` | 400 | 0.15% | Directional lights (lamps/gyms/indoors) |
| 22 | `StringValue` | 382 | 0.15% | Metadata tags, chunk/NPC/trainer/item config values |
| 23 | `ParticleEmitter` | 324 | 0.12% | Weather, waterfalls, fire, lamps, VFX |
| 24 | `CornerWedgePart` | 319 | 0.12% | Roof/cliff corner geometry |
| 25 | `SurfaceGui` | 292 | 0.11% | In-world signs, TVs, boards, PC screens, gym displays |
| 26 | `TrussPart` | 289 | 0.11% | Ladders/climbable props |
| 27 | `NumberValue` | 221 | 0.09% | Numeric config values (trainer IDs, chunk/door params) |
| 28 | `Frame` | 212 | 0.08% | Static GUI containers (`AdminPanel`, `VoltorbFlip`, `RorianBraviary`, `SurfaceGui`) |
| 29 | `Fire` | 212 | 0.08% | Torches, braziers, Brimber/volcano fire VFX |
| 30 | `Pose` | 204 | 0.08% | Keyframe animation poses in `TestAnimations` |
| 31 | `ImageLabel` | 162 | 0.06% | Static UI & SurfaceGui images |
| 32 | `Attachment` | 123 | 0.05% | Rig/VFX/constraint attachment points |
| 33 | `Folder` | 103 | 0.04% | Logical organization containers |
| 34 | `IntValue` | 91 | 0.04% | Integer IDs (trainer battle IDs, badge/item IDs) |
| 35 | `TextLabel` | 80 | 0.03% | Static UI & sign text elements |

---

## 4. Deep Breakdown of Key Containers

### 4.1 `ServerStorage` (16 Direct Children — 252,707 Descendants, 603 Scripts)
| Child | Class | Direct Children | Descendants | Scripts | Role |
|---|---|---:|---:|---:|---|
| `Utilities` | `ModuleScript` | 5 | 7 | 8 | - |
| `BattleData` | `Folder` | 6 | 6 | 6 | - |
| `Data` | `Folder` | 14 | 15 | 15 | - |
| `MapChunks` | `Folder` | 73 | 165,822 | 318 | - |
| `Models` | `Folder` | 23 | 19,216 | 1 | - |
| `RuntimeModules` | `Folder` | 8 | 13 | 13 | - |
| `Stuff` | `Folder` | 21 | 609 | 10 | - |
| `SubContexts` | `Folder` | 2 | 10,813 | 3 | - |
| `ThirdParty` | `Folder` | 1 | 134 | 4 | - |
| `Todo` | `Folder` | 3 | 3 | 3 | - |
| `src` | `Folder` | 4 | 4 | 4 | - |
| `Indoors` | `Folder` | 27 | 46,682 | 135 | - |
| `Driver` | `ModuleScript` | 0 | 0 | 1 | - |
| `Plugins` | `ModuleScript` | 32 | 58 | 59 | - |
| `OwnerAdmin_Backups` | `Folder` | 4 | 6 | 5 | - |
| `_LEGACY_MAP_BACKUP` | `Folder` | 3 | 9,303 | 18 | - |

### 4.2 `Workspace` (11 Direct Children — 3,996 Descendants, 26 Scripts)
| Child | Class | Direct Children | Descendants | Scripts |
|---|---|---:|---:|---:|
| `Terrain` | `Terrain` | 0 | 0 | 0 |
| `Camera` | `Camera` | 0 | 0 | 0 |
| `UnionMeshPreload` | `Model` | 5 | 37 | 0 |
| `SpawnBox` | `Model` | 21 | 21 | 0 |
| `AdminPanel` | `Script` | 5 | 136 | 17 |
| `READ ME VERY IMPORTANT  [DOCUMENTATION]` | `Script` | 0 | 0 | 1 |
| `TODOLIST` | `Script` | 0 | 0 | 1 |
| `HD Admin` | `Folder` | 4 | 29 | 7 |
| `World_Mitis_Route1` | `Folder` | 7 | 3,351 | 0 |
| `World_Interiors_SkyPods` | `Folder` | 11 | 410 | 0 |
| `JumpShelf_LowerLedge` | `MeshPart` | 1 | 1 | 0 |

### 4.3 `ReplicatedStorage` (7 Direct Children — 1,136 Descendants, 4 Scripts)
| Child | Class | Direct Children | Descendants | Scripts |
|---|---|---:|---:|---:|
| `Animation` | `ModuleScript` | 0 | 0 | 1 |
| `Remote` | `Folder` | 32 | 33 | 0 |
| `Preload` | `Folder` | 3 | 3 | 0 |
| `Models` | `Folder` | 10 | 942 | 3 |
| `Version` | `StringValue` | 0 | 0 | 0 |
| `_MitisAssetTemplates` | `Folder` | 74 | 148 | 0 |
| `_MitisSurfaceAppearances` | `Folder` | 3 | 3 | 0 |

### 4.4 `ServerScriptService` (7 Direct Children — 307 Descendants, 56 Scripts)
| Child | Class | Direct Children | Descendants | Scripts |
|---|---|---:|---:|---:|
| `Test` | `Folder` | 4 | 251 | 3 |
| `ServerModules` | `Folder` | 18 | 47 | 46 |
| `OverhaulNotes` | `ModuleScript` | 1 | 1 | 2 |
| `SDriver` | `Script` | 1 | 1 | 2 |
| `JoinBadgeScript` | `Script` | 0 | 0 | 1 |
| `MetOwnerBadgeScript` | `Script` | 0 | 0 | 1 |
| `ShutdownWarning` | `Script` | 0 | 0 | 1 |

### 4.5 `Lighting` (14 Direct Children — 1,006 Descendants, 1 Script — **Anomalous Asset Storage**)
| Child | Class | Direct Children | Descendants | Scripts | Observation |
|---|---|---:|---:|---:|---|
| `ColorCorrection` | `ColorCorrectionEffect` | 0 | 0 | 0 | Standard post-processing/atmosphere |
| `SunRays` | `SunRaysEffect` | 0 | 0 | 0 | Standard post-processing/atmosphere |
| `oof` | `Model` | 320 | 831 | 1 | **Non-lighting object stored in Lighting** |
| `Mountain Lady` | `Model` | 13 | 17 | 0 | **Non-lighting object stored in Lighting** |
| `Mountain Lady` | `Model` | 13 | 17 | 0 | **Non-lighting object stored in Lighting** |
| `Mountain Lady` | `Model` | 13 | 17 | 0 | **Non-lighting object stored in Lighting** |
| `Mountain Man` | `Model` | 12 | 15 | 0 | **Non-lighting object stored in Lighting** |
| `Mountain Man` | `Model` | 12 | 15 | 0 | **Non-lighting object stored in Lighting** |
| `Mountain Man` | `Model` | 12 | 15 | 0 | **Non-lighting object stored in Lighting** |
| `Fixing` | `Model` | 5 | 65 | 0 | **Non-lighting object stored in Lighting** |
| `ImageLabel` | `ImageLabel` | 0 | 0 | 0 | **Non-lighting object stored in Lighting** |
| `ColorGrading` | `ColorGradingEffect` | 0 | 0 | 0 | Standard post-processing/atmosphere |
| `Bloom` | `BloomEffect` | 0 | 0 | 0 | Standard post-processing/atmosphere |
| `MitisAtmosphere` | `Atmosphere` | 0 | 0 | 0 | Standard post-processing/atmosphere |

### 4.6 Attributes, Tags & Runtime Configuration
- **Custom Instance Attributes:** `35` instances — ALL 35 belong to the Mitis Town / Route 1 SkyPod rework (`Workspace.World_Mitis_Route1.06_Exterior_Triggers.*` and `Workspace.World_Interiors_SkyPods.Pod_*`), encoding `TriggerKind` (`Door`/`Stairs`/`ZoneMarker`), `TargetPodName`, `IsIndoor`, `ZoneName`, and `PBB_IndoorCamAnchor` (`ClampX`, `ClampZ`, `FOV`).
- **CollectionService Tags:** Only Studio internal tags (`gui-object-defaults`, `size-full`, `data-testid=...`); **0 gameplay CollectionService tags** exist in the Edit DataModel (`VERIFIED`).
- **ValueObjects:** `382 StringValue`, `221 NumberValue`, `91 IntValue`, `11 BoolValue`, `6 Vector3Value`, `2 ObjectValue` — heavily used inside `MapChunks`/`Indoors` for NPC trainer IDs, door metadata, item pickups, and region config.
- **Place Physics & Replication Settings (`VERIFIED`):** `Workspace.StreamingEnabled = false`, `Workspace.Gravity = 196.2`, `FallenPartsDestroyHeight = -10000`, `Players.MaxPlayers = 60`, `Players.CharacterAutoLoads = true`, `StarterPlayer.CharacterWalkSpeed = 16`, `CharacterJumpPower = 50`, `CameraMinZoomDistance = 5`, `CameraMaxZoomDistance = 15`, `EnableMouseLockOption = false`.