# SOURCE VALIDATION REPORT (PHASE 0)

> **Audit Mode:** Static-Only Read-Only Inspection (Zero Mutation, Zero Play Test)  
> **Date:** 2026-12-14  
> **Target Environment:** Connected Roblox Studio (`Edit` DataModel) via `Roblox_Studio` MCP  
> **Methodology:** REA Evidence-Driven Static Reverse Engineering + Complete DataModel Extraction

---

## 1. Source Identification & Environment Profile

| Field | Value | Verification Status |
|---|---|---|
| **Workspace Directory** | `d:\Code\UjiCoba\mcporting` | VERIFIED |
| **Local `.rbxl` / `.rbxlx` Files in Workspace** | None found (only `.agents/` skill definitions) | VERIFIED |
| **Primary Source Channel** | Live Roblox Studio Edit DataModel (`studio_id: 88c33ed4-f000-435b-be7e-0629f3928850`) | VERIFIED |
| **Studio Mode** | `Edit` (Available DataModels: `Edit` only; Play Test NOT started) | VERIFIED |
| **Studio Display Name** | `Pengujian Beta (placeId: 96084932696793)` | VERIFIED |
| **Universe Display Name** | `Beta Testing` (`universes/10781386555`) | VERIFIED |
| **Place ID (Root Place)** | `96084932696793` (`root: true`, `serverSize: 50`) | VERIFIED |
| **Creator / Owner** | `users/542926867` (`Enum.CreatorType.User`), Visibility: `PRIVATE` | VERIFIED |
| **Cloud Persistence** | `persistedToCloud: true` (Created `2026-12-05T09:55:07Z`, Updated `2026-12-05T12:53:22Z`) | VERIFIED |
| **Internal Version Marker** | `ReplicatedStorage.Version.Value = "v12.11 - Z-Fighting & Overlap Cleanup"` | VERIFIED |
| **InsertService Hash** | `{1B08F65A-C774-4B32-AF6D-9155398DF5F0}` | VERIFIED |
| **HttpService.HttpEnabled** | `true` | VERIFIED |
| **Platform Support Flags** | Desktop: `true`, Mobile: `true`, Tablet: `true`, VR: `true`, Console: `false` | VERIFIED |

---

## 2. Source Readability & Coverage Summary

### 2.1 Successfully Readable Sources (VERIFIED)

| Source Category | Quantity | Size / Details | Read Status |
|---|---|---|---|
| **Game DataModel Containers** | 21 inspected services (11 non-empty game containers) | 259,214 total game instances across 85 unique ClassNames | **100% READABLE** |
| **`Script` (Server)** | 15 | Full `.Source` property readable | **100% READABLE** |
| **`LocalScript` (Client)** | 33 | Full `.Source` property readable | **100% READABLE** |
| **`ModuleScript` (Shared/Server/Data/Interact)** | 687 | Full `.Source` property readable | **100% READABLE** |
| **Total Scripts (`LuaSourceContainer`)** | **735** | **145,340 lines / 5,417,882 bytes**, `unreadable = 0` | **100% READABLE** |
| **Network Primitives** | 41 (`22 RemoteEvent`, `17 RemoteFunction`, `1 BindableEvent`, `1 BindableFunction`) | Names, paths, attributes, tags | **100% READABLE** |
| **Embedded Developer Docs (Inside Place)** | 7+ scripts (`Workspace.READ ME VERY IMPORTANT  [DOCUMENTATION]`, `Workspace.TODOLIST`, `ServerScriptService.OverhaulNotes`, `OverhaulNotes.Structure notes`, `ServerStorage.Todo.*`, `BattleEngine.Notes`) | Full Luau comment/source text | **100% READABLE** |
| **Universe Metadata (Open Cloud GET)** | `universes/10781386555` & root place `96084932696793` | HTTP 200 OK | **READABLE** |

### 2.2 Sources That Failed / Are Restricted / Not Available

| Source Category | Reason / Observed Error | Classification |
|---|---|---|
| **Cloud DataStore Entries & Schemas** | Open Cloud `GET /cloud/v2/universes/10781386555/data-stores` returned `403 Forbidden` (MCP token lacks `universe-datastores.objects:list` scope). Static inspection can inspect all DataStore API calls in code, not live stored records. | `RESTRICTED` / `OUT OF SCOPE` |
| **Universe Sub-Places List** | `GET /develop/v1/universes/10781386555/places` returned `404 Not Found`. Script audit (`ServerStorage.src.Assets` & `ServerModules.Context`) confirmed hardcoded legacy fork PlaceIds (`Main = 5359699923`, `Battle = 5471671498`, `Trade = 5471699911`) — none matching root place `96084932696793`. All `SubContexts` (`Colosseum`, `Resort`) assets and code ARE embedded inside `96084932696793`. | `PARTIALLY VERIFIED` (Legacy IDs verified; whether `10781386555` hosts separate sub-places remains `UNKNOWN`) |
| **External Roblox Cloud Assets** | Meshes, decals, textures, images, audio (`rbxassetid://`), animations, and third-party module `require(assetId)` calls (if any — e.g., HD Admin MainModule loader) are external references and not stored locally as raw binary files. | `EXTERNAL` |
| **Live Runtime State / Gameplay Behavior** | Strict Rule 2.1 prohibits running Play Test or simulating gameplay. Dynamically generated runtime instances, live client-server packet traces, and runtime `DataStore` responses are not directly observed. | `OUT OF SCOPE` (Static-Only Mandate) |
| **Local `.rbxl` / `.rbxlx` Export File** | Not present on disk in `d:\Code\UjiCoba\mcporting`. All inspection reads directly from Roblox Studio's Edit DataModel without modifying or saving the place. | `NOT FOUND` (Not blocking — direct Studio Edit DataModel read is superior and lossless) |

---

## 3. Container-Level Snapshot (Initial Validation)

| Container / Service | Direct Children | Total Descendants | Scripts | Notes |
|---|---:|---:|---:|---|
| `ServerStorage` | 16 | 252,707 | 603 | Bulk of game: `MapChunks` (73 chunks, 165,822 desc), `Indoors` (27 rooms, 46,682 desc), `Models` (19,216 desc), `SubContexts` (10,813 desc), `_LEGACY_MAP_BACKUP` (9,303 desc), `Plugins`, `Data`, `BattleData`, `RuntimeModules`, `Utilities`, `Stuff`, `src`, `ThirdParty`, `Todo`, `OwnerAdmin_Backups`, `Driver` |
| `Workspace` | 11 | 3,996 | 26 | `World_Mitis_Route1` (3,351 desc), `World_Interiors_SkyPods` (410 desc), `AdminPanel` (136 desc, 17 scripts), `HD Admin` (29 desc, 7 scripts), `UnionMeshPreload`, `SpawnBox`, `JumpShelf_LowerLedge`, doc scripts |
| `ReplicatedStorage` | 7 | 1,136 | 4 | `Remote` (32 children, 33 desc), `Models` (942 desc, 3 scripts), `_MitisAssetTemplates` (148 desc), `_MitisSurfaceAppearances` (3 desc), `Preload`, `Animation`, `Version` |
| `Lighting` | 14 | 1,006 | 1 | Post-processing effects (`Atmosphere`, `Bloom`, `ColorCorrection`, `ColorGrading`, `SunRays`) + **unexpected models stored in Lighting** (`oof` with 1 script, 6 NPC models `Mountain Lady`/`Mountain Man`, `Fixing`, `ImageLabel`) |
| `ServerScriptService` | 7 | 307 | 56 | `ServerModules` (46 scripts), `Test` (3 scripts), `SDriver` (2 scripts), `OverhaulNotes` (2 scripts), `JoinBadgeScript`, `MetOwnerBadgeScript`, `ShutdownWarning` (disabled) |
| `StarterPlayer` | 2 | 41 | 39 | `StarterPlayerScripts` (38 scripts including legacy/disabled camera/control scripts + custom `DoorAndCameraController`, `AmbientWorldMotion`, `Lunch`, `HD Icon Remover`), `StarterCharacterScripts` (1 script: `Health`) |
| `StarterGui` | 3 | 10 | 2 | Two `ScreenGui` instances + `WalkThroughPlayers` |
| `ReplicatedFirst` | 3 | 4 | 2 | `Pre-preload` (1 Sound), `Loading`, `Chat` |
| `TextChatService` | 4 | 4 | 0 | LegacyChatService configured (`ChatVersion = Enum.ChatVersion.LegacyChatService`) |
| `StarterPack` | 2 | 2 | 2 | `NoJump/Reset`, `AnimationOverload` |
| `InsertService` | 1 | 1 | 0 | `InsertionHash` |
| `Players`, `SoundService`, `Teams`, `MaterialService`, `Chat`, `LocalizationService`, `TestService`, `VoiceChatService`, `Packages` | 0 each | 0 | 0 | Empty in Edit mode |

---

## 4. Analysis Constraints & Additional Requirements

1. **Multi-Place Verification Needed (After Phase 6):** Once all `TeleportService` calls and `Context` / `SubContexts` modules are inspected, any external `PlaceId` targets (if separate places exist outside `96084932696793`) will be explicitly logged in `FINAL_GAP_ANALYSIS.md`.
2. **External `require(number)` Modules:** Any numeric asset `require(assetId)` (such as HD Admin's external loader) cannot be statically read inside the place file and will be flagged as `EXTERNAL` / `UNKNOWN` rather than assumed.
3. **Zero-Modification Guarantee:** All Roblox Studio MCP calls executed during this audit are strictly read-only (`list_roblox_studios`, `get_studio_state`, `search_game_tree`, read-only `execute_luau` serialization queries, read-only `open_cloud_invoke` GET). No instances, scripts, or properties in `Pengujian Beta` are created, edited, deleted, or played.
4. **Extraction Integrity:** Scripts and instance inventories are extracted losslessly via Roblox `EncodingService` (`Zstd` + `Base64`) into local scratch workspace for deterministic Python static analysis, verified by script index, path, and exact byte length.
