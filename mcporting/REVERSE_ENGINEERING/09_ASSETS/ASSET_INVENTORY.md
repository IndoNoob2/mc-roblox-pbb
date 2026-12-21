# ASSET INVENTORY SUMMARY (PHASE 8)

> **Verification Status:** `VERIFIED` — 100.00% scan of all `259,214` DataModel instances, all `735` script sources, `GifData` sprite tables, `Cries` audio sheets, `Data.Chunks` music tracks, and `ServerStorage.src.Assets`.  
> **Full Machine-Readable Table:** [ASSET_INVENTORY.csv](file:///d:/Code/UjiCoba/mcporting/REVERSE_ENGINEERING/09_ASSETS/ASSET_INVENTORY.csv) (`5,205` asset records covering `28,151` DataModel instance property references + `3,613` script/table asset IDs = **`5,172` unique Asset IDs**).

## 1. Asset Breakdown by Category

| Asset Category | Reference Count | Availability Classification | Bedrock Porting Action |
|---|---:|---|---|
| `Mesh` | 15,716 | `EXTERNAL; REPLACEMENT_REQUIRED` | Convert/rebuild legally licensed 3D geometry/models |
| `Texture_Decal` | 4,510 | `EXTERNAL; REPLACEMENT_REQUIRED` | Replace decals/textures with Bedrock RP textures |
| `PokemonSpriteSheet` | 3,361 | `EXTERNAL; REPLACEMENT_REQUIRED` | 3,361 Roblox image sprite sheets from `GifData`; in Bedrock replace with 3D entity models or licensed textures |
| `PBR_Texture_NormalMap` | 1,864 | `EXTERNAL; REPLACEMENT_REQUIRED` | Mitis rework `SurfaceAppearance` normal maps |
| `PBR_Texture_RoughnessMap` | 1,864 | `EXTERNAL; REPLACEMENT_REQUIRED` | Mitis rework `SurfaceAppearance` roughness/MER maps |
| `PBR_Texture_ColorMap` | 1,864 | `EXTERNAL; REPLACEMENT_REQUIRED` | Mitis rework `SurfaceAppearance` albedo maps (1,864 refs across shared templates) |
| `AvatarClothing` | 1,792 | `EXTERNAL; REPLACEMENT_REQUIRED` | NPC `Shirt`/`Pants`/`ShirtGraphic` Roblox catalog templates -> Bedrock NPC skin textures |
| `VFXTexture` | 324 | `EXTERNAL; REPLACEMENT_REQUIRED` | 324 `ParticleEmitter` textures -> Bedrock particle JSON textures |
| `ScriptAssetRef` | 252 | `EXTERNAL; REPLACEMENT_REQUIRED` | 252 hardcoded `rbxassetid://` / `asset/?id=` literals across scripts (UI icons, cursors, sounds, animations) |
| `UIImage` | 193 | `EXTERNAL; REPLACEMENT_REQUIRED` | 193 `ImageLabel`/`ImageButton` textures -> Bedrock UI / JSON UI / server-ui icon paths |
| `ChunkMusicAudio` | 56 | `EXTERNAL; REPLACEMENT_REQUIRED` | 56 BGM tracks defined in `ServerStorage.Data.Chunks` -> Bedrock `.ogg` sound definitions |
| `SkyboxTexture` | 16 | `EXTERNAL; REPLACEMENT_REQUIRED` | 16 Skybox faces (`SubContexts.Colosseum`, `SubContexts.Resort`) |
| `Audio` | 8 | `EXTERNAL; REPLACEMENT_REQUIRED` | 8 static `Sound` instances in DataModel |

## 2. Static `Sound` Instances & Embedded `KeyframeSequence` Animations

### Static `Sound` Instances (8 total)
| FullPath | Properties |
|---|---|
| `ReplicatedFirst.Pre-preload.Intro` | `id=rbxassetid://126156483544697 vol=0.45 loop=false` |
| `ReplicatedStorage.Preload.ContinueMenu` | `id=rbxassetid://424126550 vol=0.50 loop=false` |
| `ReplicatedStorage.Preload.NewGame` | `id=rbxassetid://534995636 vol=0.50 loop=false` |
| `ReplicatedStorage.Preload.Alarm` | `id=rbxassetid://292244949 vol=0.50 loop=false` |
| `ServerStorage.MapChunks.chunk3.Defaultio.Rukiryaxe.SlashSound` | `id=rbxasset://sounds/swordslash.wav vol=0.70 loop=false` |
| `ServerStorage.Indoors.chunk8.SawMill.Defaultio.Rukiryaxe.SlashSound` | `id=rbxasset://sounds/swordslash.wav vol=0.70 loop=false` |
| `ServerStorage.Indoors.chunk36.Barn.Pitchfork.ChargeUp` | `id=http://www.roblox.com/asset/?id=101090565 vol=1.00 loop=false` |
| `ServerStorage.Indoors.chunk36.Barn.Pitchfork.SonicBoom` | `id=http://www.roblox.com/asset/?id=101084318 vol=0.50 loop=false` |

### Locally Embedded `KeyframeSequence` Objects (`AVAILABLE` locally in place, 8 total)
All 8 local animation rigs reside in `ServerScriptService.Test.TestAnimations` (`Backward`, `HoboBoardMount`, `Idle1`, `Idle2`, `LeftTurn`, `Mount`, `Moving`, `RightTurn` — 35 Keyframes, 204 Poses). All other animations (character idle/walk/wave/sleep/hoverboard) are referenced by external `AnimationId` in `ServerStorage.src.Assets` and `StarterPack.AnimationOverload`.

### Pokémon Cry Audio Sprite Sheets (`ServerStorage.Data.Cries` & `AltCries`)
- **802 base species cries** indexed by `soundId` sheets `1..13, 16, 17` with exact `(startTime, duration)` offsets.
- **65 alternate/Mega cries** indexed by `soundId` sheets `14, 15, 16` with `(startTime, duration)` offsets.
- Underlying Roblox audio asset IDs for those sheets are stored inside runtime client/audio scripts (cross-referenced in D2/D3 dossiers).