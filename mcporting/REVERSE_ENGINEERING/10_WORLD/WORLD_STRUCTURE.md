# WORLD & MAP STRUCTURE AUDIT (PHASE 9)

> **Verification Status:** `VERIFIED` — Complete structural audit of `Workspace`, `ServerStorage.MapChunks`, `ServerStorage.Indoors`, `ServerStorage.SubContexts`, `ServerStorage._LEGACY_MAP_BACKUP`, `Lighting`, and `ServerStorage.Data.Chunks`.

## 1. Dual-World Architecture Discovery (`VERIFIED`)

This place contains **TWO distinct world systems coexisting in the same place file**:
1. **Active Static Workspace Rework (`v12.11`)**:
   - `Workspace.World_Mitis_Route1` (`3,351` descendants, 7 children): Rebuilt Mitis Town + Route 1 exterior using modern `MeshPart` + PBR `SurfaceAppearance` templates (`ReplicatedStorage._MitisAssetTemplates`, `_MitisSurfaceAppearances`), with `MitisReworkSpawn` at `(0, 0.6, 108)` and `06_Exterior_Triggers` (8 door triggers + 2 zone markers).
   - `Workspace.World_Interiors_SkyPods` (`410` descendants, 11 interior pod folders): Floating interior "SkyPods" (`Pod_Lab_Windmill`, `Pod_House_Red_1F/2F`, `Pod_House_Blue_1F/2F`, `Pod_House_Yellow_1F`, `Pod_House_SE_Red_1F`, `Pod_House_SW_Blue_1F`, `Pod_House_EastHill_Yellow_1F`, `Pod_House_River_Blue_1F`, etc.) driven by custom attributes (`TriggerKind`, `TargetPodName`, `IsIndoor`, `PBB_IndoorCamAnchor`) and `StarterPlayerScripts.DoorAndCameraController`.
   - `Workspace.JumpShelf_LowerLedge`: Standalone ledge `MeshPart` with `SurfaceAppearance`.
2. **Original PBB Dynamic Chunk-Streamed World (`ServerStorage`)**:
   - `ServerStorage.MapChunks`: **73** top-level children (`165,822` descendants, `318` scripts) — streamed into Workspace on demand by `ServerModules.DataService` & `Plugins.Chunk` (`chunk1`..`chunk57`, `gym5`, `gym6`, `gym8a..k`, `Mobile` optimized folder, etc.).
   - `ServerStorage.Indoors`: **27** interior container folders (`46,682` descendants, `135` scripts) — PokeCenters, Marts, Labs, Houses, Gyms, Museum, StoneShop, Gates (`world`), etc.
   - `ServerStorage.SubContexts`: **2** multiplayer hub arenas (`10,813` descendants, `3` scripts) — `Colosseum` (PVP Battle Arena) and `Resort` (Trade Resort + Hatchery).
   - `ServerStorage._LEGACY_MAP_BACKUP`: **3** archived chunks (`9,303` descendants, `18` scripts) — pre-rework backups of old chunks.
   - `Workspace.SpawnBox`: 16-tile legacy PBB spawn staging box (`Y ≈ 52.18`, `Z ≈ 370..406`) where players spawn before chunk teleportation.

## 2. `Workspace` Mitis & SkyPod Hierarchy

### `Workspace.World_Mitis_Route1` (7 children, 3,351 descendants)
| Child | Class | Direct Children | Descendants |
|---|---|---:|---:|
| `01_Exterior_Terrain_Paths` | `Folder` | 920 | 1,814 |
| `02_Exterior_Structures` | `Folder` | 13 | 26 |
| `03_Exterior_Foliage` | `Folder` | 167 | 334 |
| `04_Exterior_Props` | `Folder` | 46 | 92 |
| `05_Exterior_Boundaries` | `Folder` | 534 | 1,068 |
| `06_Exterior_Triggers` | `Folder` | 10 | 10 |
| `MitisReworkSpawn` | `SpawnLocation` | 0 | 0 |

### `Workspace.World_Interiors_SkyPods` (11 children, 410 descendants)
| Interior Pod | Class | Direct Children | Descendants |
|---|---|---:|---:|
| `Pod_Lab_Windmill` | `Folder` | 15 | 34 |
| `Pod_House_Red_1F` | `Folder` | 18 | 39 |
| `Pod_House_Red_2F` | `Folder` | 11 | 26 |
| `Pod_House_Blue_1F` | `Folder` | 16 | 35 |
| `Pod_House_Blue_2F` | `Folder` | 11 | 26 |
| `Pod_House_Yellow_1F` | `Folder` | 18 | 40 |
| `Pod_House_SE_Red_1F` | `Folder` | 19 | 41 |
| `Pod_House_SE_Red_2F` | `Folder` | 13 | 30 |
| `Pod_House_SW_Blue_1F` | `Folder` | 21 | 46 |
| `Pod_House_EastHill_Yellow_1F` | `Folder` | 18 | 40 |
| `Pod_House_River_Blue_1F` | `Folder` | 19 | 42 |

### Custom Trigger & Camera Attributes in Mitis/SkyPods (All 35 Verified)
| Path | Attributes |
|---|---|
| `Workspace.World_Mitis_Route1.06_Exterior_Triggers.EntryTrigger_Lab_Windmill` | `{"IsIndoor":true,"TargetSpawnCFrame":null,"TargetPodName":"Pod_Lab_Windmill","TriggerKind":"Door","ReturnSpawnCFrame":null}` |
| `Workspace.World_Mitis_Route1.06_Exterior_Triggers.EntryTrigger_House_Red` | `{"IsIndoor":true,"TargetSpawnCFrame":null,"TargetPodName":"Pod_House_Red_1F","TriggerKind":"Door","ReturnSpawnCFrame":null}` |
| `Workspace.World_Mitis_Route1.06_Exterior_Triggers.EntryTrigger_House_Blue` | `{"IsIndoor":true,"TargetSpawnCFrame":null,"TargetPodName":"Pod_House_Blue_1F","TriggerKind":"Door","ReturnSpawnCFrame":null}` |
| `Workspace.World_Mitis_Route1.06_Exterior_Triggers.EntryTrigger_House_Yellow` | `{"IsIndoor":true,"TargetSpawnCFrame":null,"TargetPodName":"Pod_House_Yellow_1F","TriggerKind":"Door","ReturnSpawnCFrame":null}` |
| `Workspace.World_Mitis_Route1.06_Exterior_Triggers.EntryTrigger_House_SE_Red` | `{"IsIndoor":true,"TargetSpawnCFrame":null,"TargetPodName":"Pod_House_SE_Red_1F","TriggerKind":"Door","ReturnSpawnCFrame":null}` |
| `Workspace.World_Mitis_Route1.06_Exterior_Triggers.EntryTrigger_House_SW_Blue` | `{"IsIndoor":true,"TargetSpawnCFrame":null,"TargetPodName":"Pod_House_SW_Blue_1F","TriggerKind":"Door","ReturnSpawnCFrame":null}` |
| `Workspace.World_Mitis_Route1.06_Exterior_Triggers.EntryTrigger_House_EastHill_Yellow` | `{"IsIndoor":true,"TargetSpawnCFrame":null,"TargetPodName":"Pod_House_EastHill_Yellow_1F","TriggerKind":"Door","ReturnSpawnCFrame":null}` |
| `Workspace.World_Mitis_Route1.06_Exterior_Triggers.EntryTrigger_House_River_Blue` | `{"IsIndoor":true,"TargetSpawnCFrame":null,"TargetPodName":"Pod_House_River_Blue_1F","TriggerKind":"Door","ReturnSpawnCFrame":null}` |
| `Workspace.World_Mitis_Route1.06_Exterior_Triggers.ZoneMarker_Route1_Entry` | `{"TriggerKind":"ZoneMarker","ZoneName":"Route 1"}` |
| `Workspace.World_Mitis_Route1.06_Exterior_Triggers.ZoneMarker_Cave_Approach` | `{"TriggerKind":"ZoneMarker","ZoneName":"Northern Cave Entrance"}` |
| `Workspace.World_Interiors_SkyPods.Pod_Lab_Windmill.PBB_IndoorCamAnchor` | `{"ClampX":4,"FOV":45,"ClampZ":2}` |
| `Workspace.World_Interiors_SkyPods.Pod_Lab_Windmill.ExitTrigger_Lab_Windmill` | `{"TargetPodName":"","TriggerKind":"Door","IsIndoor":false,"TargetSpawnCFrame":null}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_Red_1F.PBB_IndoorCamAnchor` | `{"ClampX":4,"FOV":45,"ClampZ":2}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_Red_1F.ExitTrigger_House_Red` | `{"TargetPodName":"","TriggerKind":"Door","IsIndoor":false,"TargetSpawnCFrame":null}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_Red_1F.StairTrigger_Red_Up` | `{"TargetPodName":"Pod_House_Red_2F","TriggerKind":"Stairs","IsIndoor":true,"TargetSpawnCFrame":null}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_Red_2F.PBB_IndoorCamAnchor` | `{"ClampX":4,"FOV":45,"ClampZ":2}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_Red_2F.StairTrigger_Red_Down` | `{"TargetPodName":"Pod_House_Red_1F","TriggerKind":"Stairs","IsIndoor":true,"TargetSpawnCFrame":null}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_Blue_1F.PBB_IndoorCamAnchor` | `{"ClampX":4,"FOV":45,"ClampZ":2}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_Blue_1F.ExitTrigger_House_Blue` | `{"TargetPodName":"","TriggerKind":"Door","IsIndoor":false,"TargetSpawnCFrame":null}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_Blue_1F.StairTrigger_Blue_Up` | `{"TargetPodName":"Pod_House_Blue_2F","TriggerKind":"Stairs","IsIndoor":true,"TargetSpawnCFrame":null}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_Blue_2F.PBB_IndoorCamAnchor` | `{"ClampX":4,"FOV":45,"ClampZ":2}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_Blue_2F.StairTrigger_Blue_Down` | `{"TargetPodName":"Pod_House_Blue_1F","TriggerKind":"Stairs","IsIndoor":true,"TargetSpawnCFrame":null}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_Yellow_1F.PBB_IndoorCamAnchor` | `{"ClampX":4,"FOV":45,"ClampZ":2}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_Yellow_1F.ExitTrigger_House_Yellow` | `{"TargetPodName":"","TriggerKind":"Door","IsIndoor":false,"TargetSpawnCFrame":null}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_SE_Red_1F.PBB_IndoorCamAnchor` | `{"ClampX":4,"FOV":45,"ClampZ":2}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_SE_Red_1F.ExitTrigger_House_SE_Red` | `{"TargetPodName":"","TriggerKind":"Door","IsIndoor":false,"TargetSpawnCFrame":null}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_SE_Red_1F.StairTrigger_SE_Red_Up` | `{"TargetPodName":"Pod_House_SE_Red_2F","TriggerKind":"Stairs","IsIndoor":true,"TargetSpawnCFrame":null}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_SE_Red_2F.PBB_IndoorCamAnchor` | `{"ClampX":4,"FOV":45,"ClampZ":2}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_SE_Red_2F.StairTrigger_SE_Red_Down` | `{"TargetPodName":"Pod_House_SE_Red_1F","TriggerKind":"Stairs","IsIndoor":true,"TargetSpawnCFrame":null}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_SW_Blue_1F.PBB_IndoorCamAnchor` | `{"ClampX":4,"FOV":45,"ClampZ":2}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_SW_Blue_1F.ExitTrigger_House_SW_Blue` | `{"TargetPodName":"","TriggerKind":"Door","IsIndoor":false,"TargetSpawnCFrame":null}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_EastHill_Yellow_1F.PBB_IndoorCamAnchor` | `{"ClampX":4,"FOV":45,"ClampZ":2}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_EastHill_Yellow_1F.ExitTrigger_House_EastHill_Yellow` | `{"TargetPodName":"","TriggerKind":"Door","IsIndoor":false,"TargetSpawnCFrame":null}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_River_Blue_1F.PBB_IndoorCamAnchor` | `{"ClampX":4,"FOV":45,"ClampZ":2}` |
| `Workspace.World_Interiors_SkyPods.Pod_House_River_Blue_1F.ExitTrigger_House_River_Blue` | `{"TargetPodName":"","TriggerKind":"Door","IsIndoor":false,"TargetSpawnCFrame":null}` |

## 3. `ServerStorage.MapChunks` (73 Children, 165,822 Descendants, 318 Scripts)
| Chunk / Folder | Class | Direct Children | Descendants | Scripts |
|---|---|---:|---:|---:|
| `Mobile` | `Folder` | 7 | 23,543 | 94 |
| `Regions` | `Folder` | 16 | 43 | 0 |
| `chunk1` | `Model` | 27 | 2,871 | 5 |
| `chunk10` | `Model` | 775 | 3,124 | 0 |
| `chunk11` | `Model` | 1632 | 3,799 | 17 |
| `chunk12` | `Model` | 409 | 2,759 | 3 |
| `chunk13` | `Model` | 932 | 2,234 | 0 |
| `chunk14` | `Model` | 146 | 3,938 | 6 |
| `chunk15` | `Model` | 636 | 4,541 | 5 |
| `chunk16` | `Model` | 1408 | 2,474 | 2 |
| `chunk17` | `Model` | 363 | 2,294 | 1 |
| `chunk18` | `Model` | 830 | 2,650 | 2 |
| `chunk19` | `Model` | 866 | 3,802 | 23 |
| `chunk2` | `Model` | 763 | 3,699 | 7 |
| `chunk20` | `Model` | 1263 | 4,931 | 17 |
| `chunk21` | `Model` | 830 | 4,557 | 12 |
| `chunk22` | `Model` | 1397 | 5,356 | 9 |
| `chunk23` | `Model` | 1572 | 2,647 | 4 |
| `chunk24` | `Model` | 707 | 1,856 | 2 |
| `chunk25` | `Model` | 2104 | 5,885 | 19 |
| `chunk26` | `Model` | 355 | 530 | 0 |
| `chunk27` | `Model` | 151 | 995 | 2 |
| `chunk28` | `Model` | 465 | 1,472 | 1 |
| `chunk29` | `Model` | 149 | 581 | 0 |
| `chunk3` | `Model` | 1090 | 4,494 | 7 |
| `chunk30` | `Model` | 279 | 1,228 | 0 |
| `chunk31` | `Model` | 104 | 400 | 0 |
| `chunk32` | `Model` | 144 | 985 | 0 |
| `chunk33` | `Model` | 180 | 1,256 | 0 |
| `chunk34` | `Model` | 89 | 565 | 0 |
| `chunk35` | `Model` | 1848 | 2,451 | 0 |
| `chunk36` | `Model` | 974 | 2,326 | 0 |
| `chunk37` | `Model` | 408 | 469 | 0 |
| `chunk38` | `Model` | 842 | 1,418 | 2 |
| `chunk39` | `Model` | 1604 | 4,245 | 12 |
| `chunk4` | `Model` | 487 | 2,827 | 0 |
| `chunk40` | `Model` | 593 | 991 | 0 |
| `chunk41` | `Model` | 331 | 476 | 0 |
| `chunk42` | `Model` | 1345 | 2,587 | 3 |
| `chunk43` | `Model` | 146 | 167 | 0 |
| `chunk44` | `Model` | 325 | 573 | 0 |
| `chunk45` | `Model` | 340 | 1,562 | 4 |
| `chunk46` | `Model` | 35 | 615 | 3 |
| `chunk47` | `Model` | 67 | 188 | 0 |
| `chunk48` | `Model` | 119 | 1,695 | 0 |
| `chunk49` | `Model` | 100 | 1,597 | 5 |
| `chunk5` | `Model` | 833 | 2,158 | 7 |
| `chunk50` | `Model` | 162 | 1,922 | 2 |
| `chunk51` | `Model` | 39 | 272 | 0 |
| `chunk52` | `Model` | 239 | 1,673 | 13 |
| `chunk53` | `Model` | 567 | 3,236 | 6 |
| `chunk54` | `Model` | 57 | 69 | 0 |
| `chunk55` | `Model` | 3056 | 13,808 | 13 |
| `chunk57` | `Model` | 234 | 956 | 1 |
| `chunk6` | `Model` | 204 | 1,251 | 1 |
| `chunk7` | `Model` | 372 | 818 | 0 |
| `chunk8` | `Model` | 565 | 2,632 | 1 |
| `chunk9` | `Model` | 806 | 2,618 | 2 |
| `gym5` | `Model` | 297 | 1,955 | 2 |
| `gym6` | `Model` | 216 | 3,757 | 1 |
| `gym7` | `Model` | 310 | 442 | 1 |
| `gym8a` | `Model` | 131 | 312 | 1 |
| `gym8b` | `Model` | 141 | 165 | 0 |
| `gym8c` | `Model` | 156 | 393 | 0 |
| `gym8d` | `Model` | 102 | 339 | 0 |
| `gym8e` | `Model` | 120 | 774 | 0 |
| `gym8f` | `Model` | 102 | 450 | 0 |
| `gym8g` | `Model` | 251 | 380 | 0 |
| `gym8h` | `Model` | 153 | 248 | 0 |
| `gym8i` | `Model` | 114 | 200 | 0 |
| `gym8j` | `Model` | 177 | 258 | 0 |
| `gym8k` | `Model` | 60 | 443 | 0 |
| `mining` | `Model` | 348 | 524 | 0 |

## 4. `ServerStorage.Indoors` (27 Children, 46,682 Descendants, 135 Scripts)
| Indoor Container | Class | Direct Children | Descendants | Scripts |
|---|---|---:|---:|---:|
| `chunk1` | `Folder` | 7 | 2,730 | 6 |
| `chunk10` | `Folder` | 1 | 349 | 0 |
| `chunk11` | `Folder` | 6 | 2,419 | 8 |
| `chunk12` | `Folder` | 1 | 156 | 0 |
| `chunk13` | `Folder` | 13 | 5,489 | 0 |
| `chunk14` | `Folder` | 1 | 394 | 1 |
| `chunk15` | `Folder` | 3 | 691 | 2 |
| `chunk18` | `Folder` | 1 | 331 | 1 |
| `chunk19` | `Folder` | 4 | 4,586 | 15 |
| `chunk2` | `Folder` | 5 | 1,542 | 8 |
| `chunk20` | `Folder` | 11 | 6,626 | 17 |
| `chunk21` | `Folder` | 1 | 2,773 | 2 |
| `chunk22` | `Folder` | 1 | 749 | 0 |
| `chunk23` | `Folder` | 1 | 808 | 0 |
| `chunk24` | `Folder` | 1 | 296 | 1 |
| `chunk25` | `Folder` | 5 | 1,619 | 6 |
| `chunk3` | `Folder` | 5 | 2,079 | 5 |
| `chunk36` | `Folder` | 2 | 415 | 2 |
| `chunk39` | `Folder` | 8 | 1,782 | 11 |
| `chunk45` | `Folder` | 1 | 166 | 1 |
| `chunk46` | `Folder` | 3 | 1,092 | 3 |
| `chunk49` | `Folder` | 4 | 766 | 4 |
| `chunk5` | `Folder` | 5 | 1,324 | 4 |
| `chunk52` | `Folder` | 4 | 613 | 4 |
| `chunk8` | `Folder` | 2 | 822 | 0 |
| `chunk9` | `Folder` | 3 | 1,147 | 2 |
| `world` | `Folder` | 24 | 4,891 | 32 |

## 5. `SubContexts` & `_LEGACY_MAP_BACKUP`
| Container | Child | Class | Descendants | Scripts |
|---|---|---|---:|---:|
| `SubContexts` | `Colosseum` | `Folder` | 8,057 | 2 |
| `SubContexts` | `Resort` | `Folder` | 2,754 | 1 |
| `_LEGACY_MAP_BACKUP` | `MapChunks_chunk1` | `Model` | 2,871 | 5 |
| `_LEGACY_MAP_BACKUP` | `MapChunks_chunk2` | `Model` | 3,699 | 7 |
| `_LEGACY_MAP_BACKUP` | `Indoors_chunk1` | `Folder` | 2,730 | 6 |

## 6. Lighting, Atmosphere & Environment Configuration (`VERIFIED`)
- **Time Cycle:** `Lighting.ClockTime = 14.2` (`14:12:00` default in Edit mode); dynamically updated every 10s by `ServerModules.Misc` (with `_f.OwnerAdminTimeOverride` support).
- **Lighting Properties:** `Brightness = 1.9`, `GlobalShadows = true`, `Ambient = (0.251, 0.282, 0.322)`, `OutdoorAmbient = (0.463, 0.518, 0.573)`, `FogStart = 0`, `FogEnd = 100000`, `ShadowSoftness = 0.5`, `GeographicLatitude = 41.733`.
- **Post-Processing & Atmosphere:** `Lighting.MitisAtmosphere` (`Density=0.25, Offset=0.2, Haze=0.8, Glare=0.1`), `Lighting.Bloom`, `Lighting.ColorCorrection`, `Lighting.ColorGrading`, `Lighting.SunRays`.
- **Skyboxes:** Stored per sub-context (`SubContexts.Colosseum.Skybox`, `SubContexts.Resort.Skybox`).
- **SpawnLocations (17 total):** 16 grid tiles in `Workspace.SpawnBox` (PBB staging area) + 1 `Workspace.World_Mitis_Route1.MitisReworkSpawn` at `(0, 0.6, 108)`.