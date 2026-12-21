# D3 Technical Reverse-Engineering Dossier: World, Chunks, Encounters, Movement, Custom Mitis Overhaul, Doors, Camera, Weather, Interactables, Audio & NPCs

**Target Place:** `Pengujian Beta` (`placeId: 96084932696793`) — Pokémon Brick Bronze Reborn (`TGE Entertainment` / `mrbobbilly` open-source base + custom Mitis/Route 1 overhaul & `OwnerAdmin` layer)  
**Scope:** `D3_WORLD_EVENTS_MOVEMENT_NPC` partition (**63 assigned scripts** in `script_partition.json` L133–197; note task brief referenced "65 scripts", exact partition count is **63**), plus **19 cross-referenced server/client scripts** (`DataManager`, `DataService`, `Data.Chunks`, `PlayerDataService`, `BattleEngine`, `BattleEngine.Extension`, `Plugins.Battle`, `Assets`, `Misc`, `Driver`, `UsableItemsClient`, `UsableItemsServer`, `Data.Trainers`, `Plugins.Menu.Map`, `Plugins.Menu.Options`, `Plugins.Menu.MovesOutsideBattle`, `ManaphyEvent`, `OverhaulNotes`, `READ ME`) verified statically for complete end-to-end accuracy.  
**Verification Labels Used Throughout:** `VERIFIED` (directly observed in static `.luau` source), `PARTIALLY VERIFIED` (partially observable in `.luau`, Studio instance property/hierarchy not included in text export), `INFERRED` (deduced from cross-file evidence), `UNKNOWN`, `NOT FOUND`.

---

## Executive Count Summary

| Category | Exact Count | Verification | Notes |
|---|---:|---|---|
| Assigned D3 Scripts (`script_partition.json`) | **63** | `VERIFIED` | All 63/63 scripts read 100% line-by-line (total 27,316 lines across D3) |
| Chunk Definitions (`ServerStorage.Data.Chunks`) | **73** | `VERIFIED` | `chunk1`–`chunk55`, `chunk57` (no `chunk56`), `gym5`, `gym6`, `gym7`, `gym8a`–`gym8k` (11), `mining`, `colosseum`, `resort` |
| Server `PlayerEvents` Keys (`0056.luau`) | **116** | `VERIFIED` | 104 serialized in `PlayerDataService.indexToEvent` (`0061.luau` L3613–3720) + 12 unserialized/pseudo/buggy (`GiveAurSArceus`, `TessAfterGym` missing from save index!) |
| Client `Plugins.Events` Handlers (`0647.luau`, 14,320L) | **150 + 3** | `VERIFIED` | 3 top-level remote/network listeners (`PickUpManaphyEgg.PlaySound`, `eggFound`, `SkipToBridge`) + 150 table handlers (**146 active**, **4 commented-out/disabled**) |
| `InanimateInteract` Handlers (`0621.luau`, 1,475L) | **43** | `VERIFIED` | **41 active** + **2 commented-out** (`ManaphyEgg`, `SantaClaus`) |
| Movement / Vehicle Systems | **5** | `VERIFIED` | `RunningShoes`, `Hoverboard`, `ControlScript.MasterControl` + `NoJump/Reset` + `AnimationOverload`, HM02 `Fly` (14 destinations), UMV Submarine (`ToggleSubmarine`) |
| Redundant Player No-Collide Scripts | **3** | `VERIFIED` | `StarterGui.WalkThroughPlayers`, `StarterPlayerScripts.DisableCharacterCollision`, `StarterPlayerScripts.R15 NoCollide` |
| Custom Mitis/Route 1 Overhaul Scripts | **2 (+7 OSTs)** | `VERIFIED` | `DoorAndCameraController` (`0734.luau`), `AmbientWorldMotion` (`0735.luau`) + custom Mitis/Route 1/Continue/Intro/Battle/Eyes-Meet OST IDs |

---

## 1. Chunk & Room Streaming Architecture (`Plugins.Chunk`, `Chunk.Door`, `Chunk.Room`, `Plugins.Region`)

### 1.1 Server-to-Client Chunk Streaming Protocol (`VERIFIED`)
Chunks and interiors are never replicated statically in `Workspace` under PBB's core system; instead, they are streamed per player on demand through a `PlayerGui` staging transfer (`ServerStorage.Plugins.DataManager` `0613.luau` + `ServerScriptService.ServerModules.DataService` `0050.luau`):

1. **Client Request (`ServerStorage.Plugins.DataManager:loadChunk`, `0613.luau` L96–165) [`VERIFIED`]:**
   - Sends `_p.Network:get('DataRequest', {'Chunk', id, _p.Utilities.isTouchDevice() or _p.Menu.options.reduceGraphics})` — on the first load of a session, bundles `{'LocalIndoorsOrigin'}` to obtain a dedicated indoor coordinate slot (`L101–107`).
   - Displays a spinning Pokéball loading icon (`rbxassetid://5695232230`, 250°/s rotation after 0.25s delay, `L24–73`).
2. **Server Fulfillment (`ServerScriptService.ServerModules.DataService.fulfillRequest`, `0050.luau` L557–970) [`VERIFIED`]:**
   - Sets `PlayerData.currentChunk = chunkId` (`L568`).
   - Creates a temporary `Model` container `rf` with `StringValue` `RequestFor = player.Name`, parents cloned `map`, `rooms`, and `grassFolder` inside it, and parents `rf` to `player.PlayerGui` (which replicates ONLY to that client, `L570–573, 923`).
   - Schedules cleanup of `rf` after 30s (`L924–926`), or 3s after client sends `{'ChunkReceived', rq}` (`L927–929`; `0613.luau` L162).
   - **Local Indoors Origin Allocation (`0050.luau` L38, L957–970) [`VERIFIED`]:** Assigns each player an unoccupied cell in a `5×5` grid at `Vector3.new(x * 200, 400, y * 200)` (`x, y ∈ 1..5`, supporting 25 simultaneous players separated by 200 studs at `Y = 400`; fallback `Vector3.new(0, 400, 0)`).
   - **Mobile & Reduced-Graphics Chunk Variants (`0050.luau` L575–655, L767–769) [`VERIFIED`]:**
     - When `reducedGraphics == true` (`isTouchDevice() or Menu.options.reduceGraphics`):
       1. First tries `ServerStorage.MapChunks.Mobile[chunkId]:Clone()` (`L576`); falls back to `ServerStorage.MapChunks[chunkId]:Clone()` (`L579–600`). *(Cross-check: `script_partition.json` confirms Mobile variants exist at least for `chunk21`, `chunk25`, `chunk39`, etc., `PARTIALLY VERIFIED` for full list since non-script instances aren't in `.luau`.)*
       2. **Mobile Grass (`MGrass`):** If `map.MGrass` exists, destroys desktop `map.Grass` and sets all `MGrass` children `Transparency = 0` (`L604–610`).
       3. **Room Optimization:** Inside `Museum`, destroys `m.Lapras` (`L767–769`).
     - When `reducedGraphics == false`:
       1. Destroys `map.MGrass` (`L612`).
       2. **Desktop Grass Deduplication (`L613–654`):** Caches grass per `chunkId` in `grassDataCache` by hashing `Size + BrickColor.Number + MeshId + Mesh.Scale`. Clears `map.Grass` children and transmits 1 prototype Part per hash plus an array of `CFrame`s in `grassReplication`. On the client (`0613.luau` L118–140), clones each prototype across all CFrames and auto-upgrades legacy grass MeshId `12212520` -> `rbxassetid://510670078` at `Scale / 200` (`L125–128`).
     - Runtime toggle in Options (`ServerStorage.Plugins.Menu.Options`, `0636.luau` L59–65, L279–293) disables `Lighting.GlobalShadows`, brightens `Ambient` (`0.6`) / `OutdoorAmbient` (`0.75`), forces `setDay(true)`, and swaps `Grass`/`MGrass` via `{'Grass', chunk.id, v}` on non-touch devices.
   - **Server-Side Item & Battle Sanitization (`0050.luau` L657–749) [`VERIFIED`]:**
     - Strips trainer `Party` data, forwarding only client-safe fields (`Name`, `IntroPhrase`, `LosePhrase`, `Interact`, `RematchQuestion`, `EyesMeetMusic`, `WinEvent`, `InteractRequired`, `IgnoreWalls`, `DontWalk`).
     - Replaces `#Item` children's `ObtainableItemNumber`/`TM` IntValues with one-time session UUIDs (`ItemId`) tracked in `PlayerData.currentObtainableItems`, destroying already-collected items checked via `BitBuffer.GetBit`.
   - **Server-Side Conditional Chunk Spawns & Exploit Gates (`0050.luau` L831–922) [`VERIFIED`]:**
     - Spawns legendary/overworld models into `map` only when eligible: `chunk17` (`Shaymin` if `not completedEvents.Shaymin` and `gracidea`), `chunk25` (`Snorlax`), `chunk34` (`Victini`), `chunk54` (`Cresselia`), `chunk57` (`Mew`), `chunk37` (`Tornadus`+`Thundurus` before `RNatureForces`, or `Landorus` + `flags.landorusEnabled = true` if both #641 & #642 are in party), `chunk40` (**hard Badge 6 gate** -> `Heatran`), `chunk41` (**hard Badge 6 + `OpenJDoor` gate** -> `Diancie`), `chunk44` (**hard Badge 6 gate** -> `Raikou`+`Entei`+`Suicune`), `chunk14` (1-in-5 spawn of `Pansage`/`Pansear`/`Panpour` matching `getFirstNonEgg():getTypes()`, `L895–922`).
     - Commented-out historical events: Oct 2016 White Haunters (`L790–819`) and Winter 2016 Santa (`L821–830`).
   - **Client Local Cloning (`0613.luau` L108–164) [`VERIFIED`]:** Clones `map` and all `rooms` out of `PlayerGui` into `ReplicatedStorage` (during `Chunk:new`) then parents `chunk.map` to `workspace` (making chunks purely client-local so players in different chunks don't render each other's terrain!). `DataManager:cleanCache()` (`L359–360`) is disabled (`do return end`).

### 1.2 Chunk Lifecycle, Regions, Day/Night & Lighting (`ServerStorage.Plugins.Chunk`, `0649.luau`, 866L) [`VERIFIED`]
- **Constructor (`Chunk:new`, `0649.luau` L21–95):**
  - Parents `self.map` and `self.rooms` to `ReplicatedStorage`, converts every `BasePart` in `self.map.Regions` into a rotated `Region` object via `_p.Region.FromPart(part)` and destroys `self.map.Regions` (`L35–42`).
  - Initializes `roomStack = {}`, `doors = {}`, `npcs = {}`, `doorDebounce = false`, `indoors = false`.
- **Initialization (`Chunk:init`, `0649.luau` L776–818):**
  - Iterates `self.map:GetChildren()`: hooks `Door` models via `Door:new` + `hookupDoor`, `CaveDoor:*` BaseParts via `hookupCaveDoor`, `#Item` models via `hookupItem`, and NPC Models (any `Model` with `Humanoid`, spawning `_p.NPC:new`, animating unless `NoAnimate` child exists).
  - Calls `_p.NPC:collectNPCs(self.map, self.npcs)` (skipped for `chunk23` when `EnteredPast and not DefeatTEinAC`, `L799–801`).
  - Fires `_p.Events['onLoad_'..self.id](self, withData)` (`L804–807`).
  - Starts a 0.5-second polling loop (`regionThread`, `L810–815`) calling `self:checkRegion()` (if only 1 region exists, runs once immediately instead of polling).
- **Region Detection & Rotated Region3 (`Plugins.Region`, `0626.luau`, 412L) [`VERIFIED`]:**
  - Uses AxisAngle's Rotated Region3 library (`Region.FromPart` `L330–332`, `CastPoint` `L354–364`, `BoxPointCollision` `L185–204`) to test player's `HumanoidRootPart.Position` against arbitrary rotated region boxes (`0649.luau` L229–242).
  - On region transition (`changedRegions`, `0649.luau` L135–227):
    - Pops `'RegionMusic'` (1.5s fade), stacks new `regionData.Music` (supports `StartMusicAtZeroVolume` muting flag, `MusicVolume`, single ID or playlist table).
    - Unless `regionData.NoSign` or `DataManager.ignoreRegionChangeFlag`, slides in a top-left wood/colored signboard (`rbxassetid://5694272973`, optional `regionData.SignColor`, 0.5s ease-out in, 2.5s hold, 0.5s ease-in out, `L169–226`).
- **Day/Night Cycle & Lighting Overrides (`VERIFIED`):**
  - Server clock (`ServerModules.Misc`, `0054.luau` L430–449): in `'adventure'` context, `simulatedSecondsPerSecond = 30` (1 in-game day = **48 real minutes**), updates `Lighting.TimeOfDay` every 10s from `os.time() * 30` (unless frozen by `_f.OwnerAdminTimeOverride`).
  - Client night window (`DataManager`, `0613.luau` L78–94): Night = `17:50`–`06:30`, Day = `06:31`–`17:49`. Calls `currentChunk:setDay(isDay)`.
  - `Chunk:setDay` (`0649.luau` L106–132): Forces `isDay = true` if `Menu.options.reduceGraphics`; recursively switches all BaseParts named `'Light'` between `SmoothPlastic` (day) and `Neon` (night) and toggles child `Light` instances (`Enabled = not isDay`).
  - Per-chunk `lighting` overrides (`DataManager:loadChunk` `0613.luau` L152–160; restored in `Chunk:destroy` `0649.luau` L833–839):
    - `chunk13` (Fortulose Manor): `FogColor = Color3.fromHSV(5/6, 0.2, 0.5)`, `FogStart = 45`, `FogEnd = 200` (`0105.luau` L489–493).
    - `chunk23` (Anthian Sewer): `Ambient = rgb(145,145,145)`, `OutdoorAmbient = rgb(108,108,108)` (`0105.luau` L787–791).
    - `chunk24` (Route 11 Desert): `FogColor = rgb(216,194,114)`, `FogStart = 40`, `FogEnd = 200` (dynamically lerped for day/night in `Events.onLoad_chunk24`, `0647.luau` L11111–11162).
    - `chunk53` (Route 19 Swamp): `FogColor = Color3.fromHSV(26, 54, 40)` (**BUG**: HSV values out of `[0,1]` range!), `FogStart = 25`, `FogEnd = 100` (`0105.luau` L1327–1331).
    - **Skybox changes**: `NOT FOUND` in `Chunk`/`Data.Chunks` (only `Fog*`/`Ambient`/`OutdoorAmbient` and `ColorCorrectionEffect` in Past Anthian `chunk23` `0647.luau` L10668 and UMV underwater lighting in `onBeforeEnter_DomeLab` `0647.luau` L3450–3535).

### 1.3 Doors, Rooms, Sub-Rooms, Indoor Camera & CaveDoors (`0649.luau`, `0650.luau`, `0651.luau`) [`VERIFIED`]
- **Door Model Animations (`ServerStorage.Plugins.Chunk.Door`, `0650.luau`, 135L):**
  - Supports 4 distinct physical opening mechanisms (`Door:open` / `Door:close`, `L38–132`):
    1. **Hinged (`Hinge`, `HingeCCW`, `HingeCW`):** Rotates ±80° (`math.rad(80)`) around hinge Y-axis; recursively animates nested `SubDoor` models for double doors (`L30–35, 81–94`).
    2. **Directional Sliding (`SlideForward`/`SlideFwd`/`SlideBack`/`SlideRight`/`SlideLeft`/`SlideUp`/`SlideDown`):** Slides by `0.9 * part.Size` along chosen axis (`L24–28, 95–107`).
    3. **PokéCenter Dual Sliding (`pcdoorl` / `pcdoorr`):** 2-stage cubic-eased X+Z slide (`L108–124`).
    4. **Curtain/Drape (`drape`):** Halves duration, shrinks X-size by 60% and shifts `+2` studs X (`L44–45, 125–131`).
- **Room Instancing (`ServerStorage.Plugins.Chunk.Room`, `0651.luau`, 118L):**
  - Positions cloned room at `localIndoorsOrigin + Vector3.new(0, (level - 1) * 100, 0)` (each stacked sub-room sits **+100 studs higher**, `0649.luau` L284–287).
  - Creates a `999×1×999` black floor `BlackPlate` beneath `Base` (`0651.luau` L28–39) and computes horizontal camera clamp `indoorCamMinX = minX + 10`, `indoorCamMaxX = maxX - 10` (`L51–54`).
  - Recursively hooks `InsideDoor` (triggers `stackSubRoom`), `SubRoom` (stair/pad touch trigger with `id`), `#Item`, NPC Models, and `CaveDoor:*` (`L57–95`).
  - Spawns `roomData[id].NPCs` from `ReplicatedStorage.Models.NPCs` (`0649.luau` L290–310).
- **Door Entry/Exit & Indoor Camera (`0649.luau` L54–104, L427–614):**
  - Entering a `Door`: disables `Menu`/`WalkEnabled`, unequips `Hoverboard`, tweens camera to door (`DoorViewAngle` default 35°, `DoorViewZoom` default 20), fires `Events['onDoorFocused_'..id]` (aborts entry if it returns truthy!).
  - **Chunk-to-Chunk Doors (`door.id:sub(1,2) == 'C_'`):** Transitions directly to target chunk (`chunkId = door.id:sub(3)`), calls `onExitC_<oldChunkId>`, teleports to staging spawn box `CFrame.new(3 + rand(-20,20), 70, 389 + rand(-20,20))`, destroys old chunk, loads new chunk, spawns outside matching `C_<oldChunkId>` door (`L456–515`).
  - **Standard Indoor Entry:** Fades region music to `0` (if room has own music) or `0.55` (otherwise), stacks `'RoomMusic'` (`getRoomMusic` defaults: `PokeCenter` = `186438148`, `Gate<N>` = `534997159` vol `0.45`, overridden by `roomData.Music`, `L411–425`), calls `MasterControl:SetIndoors(true)`, binds `'IndoorCameraStep'` (`L98–104`) at `Enum.RenderPriority.Camera.Value`.
  - **PBB Indoor Camera Formula (`indoorCamFunc`, `0649.luau` L54–72):** Fixed 40° downward pitch, 18 studs back (`Vector3.new(0, math.sin(40°), -math.cos(40°)) * 18`), clamped X to `[indoorCamMinX, indoorCamMaxX]`, plus optional `Events['cameraOffset_'..room.id](hp - room.basePosition)` (used in `Museum` & `Gym4`).
  - **Multi-Exit / Gate Room (`ToChunk:<otherChunkId>`):** Exiting a Gate into a different chunk triggers full chunk swap via spawn box (`L345–396`).
- **CaveDoors (`Chunk:hookupCaveDoor`, `0649.luau` L627–710):**
  - Part name regex `^CaveDoor:([^:|]+):?([^|]*)|?(.*)$` -> `(otherChunkId, subId, otherRoomId)` (supports 2:1 fallback `:a`, e.g., Anthian Housing/Shopping). Uses circular iris transition (`FadeOutWithCircle`/`FadeInWithCircle`) and spawn-box staging.

### 1.4 Special Chunk Behaviors & Restrictions (`0105.luau`, `0649.luau`, `0669.luau`, `0644.luau`) [`VERIFIED`]
- **Hoverboard Disabled (`noHover = true` or `chunk.indoors`):** `gym5`, `gym6`, `gym7`, `mining`, plus ALL indoor rooms (`0669.luau` L122).
- **Fly Disabled (`canFly = false` or `chunk.indoors`):** `chunk7`, `chunk16`, `chunk23`, `chunk26`, `chunk28`–`chunk34`, `gym5`, `chunk37`, `chunk38`, `gym6`, `chunk40`–`chunk44`, `gym7`, `chunk47`, `gym8a`–`gym8k`, `mining`, `colosseum`, `resort` (`0105.luau`; note **BUG** in `chunk57` L1397: `CanFly = false` was placed inside `regions['Secret Lab']` with capital `C`, so Fly is NOT actually blocked there!).
- **RTD Disabled (`RTDDisabled = true`):** `Route 2`, `Route 4`, `Route 5`, `Old Graveyard`, `Route 7`, `Route 8`, `Rosecove Beach`, `chunk28`–`chunk34`, `gym5`, `gym6`, `gym7`, `Aqua Cave`, `Route 19`, `Luminescence Cave`, `Crescent Town`, `Secret Lab`, `Lagoona Trenches`.
- **Caves / Indoors Grassless Encounters (`GrassNotRequired = true`):** `chunk7` (20%), `chunk16` (2%), `chunk23` (2%), `chunk26` (2%), `chunk28`–`chunk34` (1%), `chunk35` (2%), `chunk38` (2%, `NoGrassIndoors`), `chunk40` (4%), `chunk41` (3%), `chunk42`–`chunk43` (3%), `chunk47` (3%, `NoGrassIndoors`), plus Haunted Mansion rooms dynamically setting `GrassNotRequired = true`, `GrassEncounterChance = 3` (`0647.luau` L5357–5374).
- **Underwater Mining (`mining` chunk):** Entered via `onBeforeEnter_DomeLab` (`0647.luau` L3450–3535) with server `ToggleSubmarine` (`0054.luau` L118–200), custom blue underwater fog/lighting, and `RuntimeModules.Mining`.
- **Gym Jump Unlock:** `MasterControl:SetJumpEnabled(true)` is toggled inside `Gym2` (`0647.luau` L2755+) and reset to `false` on `exitDoor` (`0649.luau` L549) and `blackedOut` (`0654.luau` L638).

---

## 2. Custom Mitis / Route 1 Overhaul & World / StarterPlayer Scripts

### 2.1 Custom Mitis / Route 1 Overhaul Layer (`0734.luau`, `0735.luau` + Custom OSTs) [`VERIFIED`]
This place contains a **modern Luau visual/spatial overhaul of Mitis Town & Route 1** living in `Workspace.World_Mitis_Route1` and `Workspace.World_Interiors_SkyPods`, driven by two newly authored scripts in `StarterPlayerScripts`:

1. **`StarterPlayer.StarterPlayerScripts.DoorAndCameraController` (`0734.luau`, 157L) [`VERIFIED`]:**
   - Uses modern typed Luau (`BasePart?`, `os.clock()`, `task.wait()`, `TweenService`, `AssemblyLinearVelocity`, `CFrame.lookAt`, `:GetAttribute()`).
   - Waits up to 15s for `workspace.World_Mitis_Route1` and `workspace.World_Interiors_SkyPods`; exits silently if absent (`L7–9`).
   - Creates persistent `ScreenGui` named `MitisDoorFadeGui` (`DisplayOrder = 50`, `IgnoreGuiInset = true`, `ResetOnSpawn = false`) with a black fade `Frame` (`FADE_SEC = 0.25`, `DEBOUNCE_SEC = 0.8`, `L12–30, 38–52`).
   - `bindContainer` (`L139–153`) scans all `BasePart` descendants of `World_Mitis_Route1.06_Exterior_Triggers` and `World_Interiors_SkyPods` having attribute `TriggerKind == "Door"` or `"Stairs"`, connecting `.Touched` to `handleTrigger` (`L105–137`).
   - **Teleport & Camera Switching (`handleTrigger`, `L105–137`):**
     - Reads pad attributes: `TargetSpawnCFrame` (`CFrame`), `IsIndoor` (`boolean`), `TargetPodName` (`string`).
     - Fades to black (`0.25s`), zeros `hrp.AssemblyLinearVelocity = Vector3.zero`, teleports `hrp.CFrame = targetCF`, calls `setIndoorCamera(targetPod)` or `setOutdoorCamera()`, waits `0.05s`, fades back in (`0.25s`).
   - **Cutaway Indoor Camera (`setIndoorCamera` L64–83 + `RenderStepped` L86–103):**
     - Finds `worldPods[podName].PBB_IndoorCamAnchor` (`BasePart`); reads optional attributes `ClampX` (default `4`), `ClampZ` (default `2`), `FOV` (default `45`).
     - Computes `activePodOrigin = anchor.Position - Vector3.new(0, 20, 24)`.
     - Every `RenderStepped`: forces `cam.CameraType = Enum.CameraType.Scriptable` and `cam.FieldOfView = activeFOV`; computes parallax offset `dx = clamp(rel.X * 0.28, ±ClampX)`, `dz = clamp(rel.Z * 0.18, ±ClampZ)`; aims at `activePodOrigin + Vector3.new(dx * 0.5, 2.5, -2 + dz * 0.5)`; smooth-lerps `cam.CFrame` by `math.min(1, dt * 8)`.
     - `setOutdoorCamera` (`L54–62`): clears `activeAnchor`, restores `CameraType = Custom`, `FieldOfView = 70`. Also called on `player.CharacterAdded` (`L155–157`).

2. **`StarterPlayer.StarterPlayerScripts.AmbientWorldMotion` (`0735.luau`, 41L) [`VERIFIED`]:**
   - Waits up to 15s for `workspace.World_Mitis_Route1` (`L4–5`), then reads `02_Exterior_Structures` and `01_Exterior_Terrain_Paths` (`L7–8`).
   - On `RunService.RenderStepped` (`L24–41`):
     - Spins `SM_Windmill_Blades` around local Z at `BLADE_SPEED = math.rad(18)` rad/s (`~18°/s`, `L26–28`).
     - Bobs and rotates `SM_Fountain_Water` (`bob = sin(t * 2.4) * 0.08`, Y-rotation `t * 0.35`, `L29–32`).
     - Animates every `BasePart` named `SM_River_Water_Tile` (`phase = ch.Position.X * 0.08`, `waveY = sin(t * 1.8 + phase) * 0.06`, `driftX = sin(t * 0.7 + phase) * 0.12`, `L14–19, 33–40`).

3. **Custom Overhaul Audio Assets (`VERIFIED`):**
   - `Data.Chunks` `chunk1` (`0105.luau` L93, L100): Mitis Town `95978128187018` (`--mitis_town_ost`), Route 1 `103222825251527` (`--route_01_ost`).
   - `src.Assets` (`0474.luau` L4): Continue Screen `140125260739338` (`--continue_or_newgame_ost`).
   - `Plugins.Intro` (`0622.luau` L31): New-player aerial Mitis tour `136838428842871` (`--new_player_cutscene_preview_mitis`).
   - `Plugins.Battle` (`0654.luau` L465, L2052): Trainer battle `115099385961739` (`--battle_trainer_npc_ost`), Wild battle `77899151887217` (`--wild_pokemon_ost`).
   - `Plugins.Events` (`0647.luau` L852, L1976, L6248): Rival Jake/Anthony battle `121318954343383`.
   - `Plugins.NPC` (`0625.luau` L87, L175): Random trainer Eyes-Meet pool `{103784173296472, 87225981175028, 78277756256971}`.

4. **CRITICAL Architectural Interaction & Conflict Analysis (`VERIFIED`):**
   - `DoorAndCameraController` operates **100% independently** of PBB's `Plugins.Chunk` / `DataManager` / `MasterControl` / `Menu` / `MusicManager` / `Hoverboard` / `Battle`!
   - **Concrete Integration Gaps & Hazards:**
     - Does **NOT** set `DataManager.currentChunk.indoors = true`, `MasterControl:SetIndoors(true)`, or unequip `Hoverboard` when teleporting into `World_Interiors_SkyPods`.
     - Does **NOT** freeze `MasterControl.WalkEnabled` or disable `_p.Menu` / `_p.NPCChat` during the 0.55s fade transition (player can walk/open menus/trigger chat mid-teleport).
     - Does **NOT** stack/fade `MusicManager` (`RoomMusic`) or trigger PBB's `Events.onBeforeEnter_*` / `onExit_*` hooks.
     - **Camera Conflict Hazard:** While `activeAnchor ~= nil`, `DoorAndCameraController`'s `RenderStepped` loop (`0734.luau` L86–103) unconditionally overwrites `CameraType = Scriptable`, `FieldOfView = activeFOV`, and `cam.CFrame` every frame — if ANY PBB battle, cutscene, or `Chunk.indoorCamFunc` runs while a player is inside a SkyPod, the two camera controllers will violently fight each other!

### 2.2 Bootstrapper, Control, Camera & Character Scripts (`StarterPlayer` / `StarterPack` / `StarterGui`)
- **`StarterPlayerScripts.Lunch` (`0712.luau`, 7L) [`VERIFIED`]:** PBB's client launcher (intentional/typo spelling "Lunch"). Calls `ReplicatedStorage.Remote.Launch:InvokeServer()` (handled by `ServerModules.Misc` `0054.luau` L66–83, which clones `Driver` + `Utilities` + `Plugins` + `Assets` + `UsableItemsClient` + `BattleUtilities` into `PlayerGui`, kicking if invoked twice), destroys `Launch` locally, parents `Driver` to `LocalPlayer`, `require(d)`, then destroys both `d` and itself.
- **`StarterPlayerScripts.HD Icon Remover` (`0714.luau`, 3L) [`VERIFIED`]:** Requires `ReplicatedStorage.HDAdminSetup`, gets `API`, calls `hd:SetTopbarEnabled(false)` to hide HD Admin's topbar icon.
- **`StarterPlayerScripts.ControlScript` (`0725.luau`, 6L) + `ControlScript.MasterControl` (`0726.luau`, 258L) — Modernized Control Bridge [`VERIFIED`]:**
  - `0725.luau` replaces legacy Roblox input spawning with a 6-line wrapper that preserves the `PlayerScripts.ControlScript.MasterControl` require path (expected by `Driver` `0610.luau` L42 and `NoJump/Reset` `0695.luau` L3) while deferring movement/camera/touch to Roblox's modern `PlayerModule`.
  - `0726.luau` acquires `PlayerModule:GetControls()` (`L93–94`). On `RenderStep("Move")` (`L103–122`), toggles `Controls:Enable()`/`Disable()` based on `self.WalkEnabled or (moveFunc ~= defaultMoveFunc)`. When a custom `moveFunc` (i.e., `Hoverboard`) is installed via `AddToPlayerMovement`, forwards `Controls:GetMoveVector()` (`L113–116`).
  - Exposes `WalkTo` (with `MaxForce`/walk animation & timeout), `Look`/`LookAt` (tweened torso yaw), `Stop`, `Hidden`, `SetJumpEnabled` (updates both `JumpPower = 50/0` and R15 `JumpHeight = 7.2/0`, `L209–217`), `SetWalkEnabled` (`L219–226`), `SetIndoors` (`L228–232`), `InstallPlugins` (`L250–255`).
  - **Dead Legacy Submodules (`0727`–`0733`):** `DPad`, `Gamepad`, `KeyboardMovement`, `Thumbpad`, `Thumbstick`, `TouchJump`, `VehicleController` under `ControlScript.MasterControl` are **NEVER required** by `0725`/`0726` and are **SHA-256 byte-for-byte identical** to `OLDMASTERCONTROL`'s `0718`–`0724` (`VERIFIED`). Side effect: legacy `KeyboardMovement` (`0729.luau` L108–133) had custom Left/Right-arrow indoor strafing tied to `MasterControl.IsIndoors`, which is now inactive.
- **`StarterPlayerScripts.[READ ME, OPEN ME] OLDMASTERCONTROL` (`0715.luau`–`0724.luau`, 10 scripts) [`VERIFIED`]:** Inactive ModuleScript archive holding the legacy 2015–2016 Roblox `ControlScript` (`0716.luau`, 321L) + `MasterControl` (`0717.luau`, 236L) + 7 input modules (`0718`–`0724`). Its header comment (`0715.luau` L1–3) notes swapping it in for Hoverboards, which is obsolete now that `0726.luau` supports `usingCustomMove`.
- **`StarterPlayerScripts.CameraScript` + 12 Submodules (`0698.luau`–`0710.luau`) [`PARTIALLY VERIFIED`]:** Legacy 2014–2016 Roblox camera stack (`ClickToMove`, `PopperCam`, `RootCamera` + 7 modes, `ShiftLockController`, `TransparencyController`). Note: `Disabled` Studio property is not present in `.luau` exports, so disabled status is `INFERRED` from `0725.luau` L1 ("Modern Roblox uses PlayerModule for movement/camera/touch controls"). Custom PBB modifications `VERIFIED` inside `0698`–`0701`: `Invisicam` commented out (`0698.luau` L13), `PopperCam` (`0700.luau` L48–50, L62) ignores PBB's standard tree `UnionOperation` (`Grass` material, `Size ≈ (17.914, 15.394, 17.914)`), and `RootCamera` (`0701.luau` L138, L709) uses `12.5`-stud default zoom + `GetCameraActualZoom()`.
- **3 Redundant Player No-Collide Scripts [`VERIFIED`]:**
  1. `StarterGui.WalkThroughPlayers` (`0694.luau`, 18L): `RunService.Stepped` loop setting `CanCollide = false` on all other players' character BaseParts every physics step (cleanly handles R6 & R15).
  2. `StarterPlayerScripts.DisableCharacterCollision` (`0711.luau`, 88L): Osyris/tbradm 2015 hack — sets other players' `Humanoid.RigType = R6`, briefly renames parts to `'BREAK'`, sets `CanCollide = false`.
  3. `StarterPlayerScripts.R15 NoCollide` (`0713.luau`, 37L): Second duplicate hack setting other players' `H.RigType = R6`, renaming `Head`/`HumanoidRootPart` to `'Break'`, setting `CanCollide = false`.
- **`StarterPack.NoJump/Reset` (`0695.luau`, 37L) [`VERIFIED`]:** Configures `MaxSlopeAngle = 75`, `JumpPower = 0`, `AutoJumpEnabled = false`; blocks `Sit` and `Jump` (unless `MasterControl.JumpEnabled`); kicks local player if `Humanoid.WalkSpeed > 30` unless UserId is in original PBB dev whitelist (`1084073, 1123551, 14838908, 21632574, 1281876, 1560128, 747409`, `L27–31`).
- **`StarterPack.AnimationOverload` (`0696.luau`, 553L) + `ReplicatedStorage.Animation` (`0030.luau`, 24L) [`VERIFIED`]:**
  - Renames `Humanoid.Name = 'PleaseDoNotReset'` (`0696.luau` L34) to block Roblox reset scripts; exits early for R15 after 0.5s (`L22–28`).
  - Destroys default R6 `Animate` and runs custom R6 animator using `rbxassetid://180426354` for walk (**BUG** at `L358`: checks `"http://www.roblox.com/asset/?id=180426354"`, so `setAnimationSpeed(speed/14.5)` never matches `rbxassetid://180426354`!).
  - Bridges `KeyframeReached` callbacks to `ReplicatedStorage.Animation.keyframeReachedEvents` (`0030.luau`, consumed by `WalkEvents` for sand footprints).
- **`StarterCharacterScripts.Health` (`0697.luau`, 1L) [`VERIFIED`]:** Single comment line overriding Roblox's default character health regeneration script.

---
## 3. Story Events, Cutscenes & Quest Progression (`PlayerEvents`, `Plugins.Events`, `Plugins.Intro`)

### 3.1 Server-Side `PlayerEvents` Complete Catalog (`ServerScriptService.ServerModules.PlayerEvents`, `0056.luau`, 330L) [`VERIFIED`]
`PlayerData:completeEvent(eventName, ...)` (`0061.luau` L637–657) is **client-callable** via `Network:get('PDS', 'completeEvent', ...)`; `PlayerData:completeEventServer(...)` (`L659–680`) is server-only and fires `'eventCompleted'` back to the client. Events serialize into save bitfields strictly by their 1-based index in `PlayerDataService.indexToEvent` (`0061.luau` L3613–3720, **104 slots**, max 1023).

**Total Keys in `0056.luau`:** **116** (`104` serialized + `12` unserialized/pseudo/buggy).

| Save Idx (`0061`) | Event Name (`0056`) | Line | Mode | Prerequisites / Server Logic / Rewards & Security Notes |
|---:|---|---:|---|---|
| 1 | `MeetJake` | L19 | `trusted` | Met Anthony/Jake outside home (`chunk1`) |
| 2 | `MeetParents` | L20 | `trusted` | Met parents outside lab (`chunk1`) |
| 3 | `ChooseFirstPokemon` | L21–50 | `function` | Validates 1 of **21 Gen 1–7 starters**; creates Lv.5 `shinyChance=20000`, `untradable=true`; sets `party[1]`, `starterType` (`Grass`/`Fire`/`Water`) |
| 4 | `JakeBattle1` | L51 | `manualOnly` | Completed on server after Rival Battle 1 (`num=107`) |
| 5 | `PCPorygonEncountered` | L52 | `manualOnly` | Silvent PC wild Porygon (`PDEvent` in `Data.Chunks`) |
| 6 | `ParentsKidnappedScene` | L53 | `trusted` | Gate1 cutscene (`chunk1`) |
| 7 | `BronzeBrickStolen` | L54–56 | `function` | Removes 1 `bronzebrick` from bag (`chunk2` Gale Forest) |
| 8 | `JakeTracksLinda` | L57 | `trusted` | Exited `LindaHome` (`chunk2`) |
| 9 | `BronzeBrickRecovered` | L58–63 | `manual` table | Grants 1 `bronzebrick` after beating Linda (`num=108`) |
| 10 | `IntroducedToGym1` | L64 | `trusted` | Gym 1 intro (`onBeforeEnter_Gym1`) |
| 11 | `GivenSawsbuckCoffee` | L65–67 | `function` | Grants 1 `sawsbuckcoffee` (`onBeforeEnter_SawsbuckCoffee`) |
| 12 | `ReceivedRTD` | L68–70 | `function` | Requires `badges[1]` (`onExit_Gym1`) |
| *(none)* | `GetCut` | L71–77 | `function` | Grants **HM01 Cut** (`obtainTM(1, true)`). **`pseudo=true` & `badges[1]` check commented out!** Restored on load from `hms` bit 1 (`0061.luau` L4151–4153) |
| 13 | `EeveeAwarded` | L78 | `manualOnly` | Retired original group Eevee reward |
| 14 | `RunningShoesGiven` | L79 | `trusted` | Unlocks Running Shoes (note: `RunningShoes:init` `0632.luau` L160–175 always enables shoes unless forced off) |
| 15 | `GroudonScene` | L80 | `manualOnly` | Mt. Igneus (`chunk7`) Groudon awakening & Eclipse battle (`num=111`) |
| 16 | `JakeBattle2` | L81 | `manualOnly` | Gate4 Rival Battle 2 (`num=110`) |
| 17 | `TalkToJakeAndSebastian` | L82 | `trusted` | Brimber City arrival (`onExit_Gate4`) |
| 18 | `IntroToUMV` | L83 | `trusted` | Lagoona `DomeLab` intro |
| 19 | `TestDriveUMV` | L84–86 | `function` | Calls `PlayerData:diveInternal()` (free first UMV dive) |
| 20 | `ReceivedBWEgg` | L87–95 | `function` | Requires `#party < 6`; grants `Seviper` (`choice==1`) or `Zangoose` egg (`shinyChance=20000`) |
| 21 | `DamBusted` | L96 | `manualOnly` | SawMill dam cleared (`chunk8`) |
| *(none)* | `GetOldRod` | L97–103 | `pseudo` | Requires `DamBusted`; grants `oldrod`. Restored on load if bag has `oldrod` (`0061.luau` L4154–4156) |
| 22 | `JakeStartFollow` | L104 | `trusted` | Jake partner begins following on Route 8 (`chunk10`) |
| 23 | `JakeEndFollow` | L105 | `trusted` | Jake partner stops following |
| 24 | `GivenSnover` | L106 | `manualOnly` | Retired Christmas 2015 Snover event (`onBeforeEnter_Kresmas`) |
| 25 | `KingsRockGiven` | L107–109 | `function` | Grants 1 `kingsrock` (`chunk11`) |
| 26 | `RosecoveWelcome` | L110 | `trusted` | Exited `Gate9` into Rosecove City |
| 27 | `LighthouseScene` | L111–116 | `manual` table | Grants 1 `protector` after Rosecove Lighthouse Eclipse battles (`num=69,70,71`) |
| 28 | `ProfAfterGym3` | L117 | `trusted` | Post-Gym 3 Professor encounter (`onExit_Gym3`) |
| 29 | `JakeAndTessDepart` | L118 | `trusted` | Rosecove departure scene (`chunk11`) |
| 30–32 | `RotomBit0`..`RotomBit2` | L119–121 | `manual+server` | 3-bit integer encoding Haunted Mansion Rotom quest progress `0..7` (`getRotomEventLevel`/`setRotomEventLevel`, `0061.luau` L4223–4242) |
| *(none)* | `Rotom1`..`Rotom6` | L122–123 | `pseudo` | Sequential state transitions (`level == n-1` -> `n`) for 6 Haunted appliances |
| *(none)* | `Rotom7` | L124–131 | `manual+pseudo` | Server `PDEvent` for Haunted GameBoy wild Rotom (`level == 6` -> `7`) |
| 33 | `JTBattlesR9` | L132 | `manualOnly` | Route 9 Jake/Tess battles (`num=72,73`) |
| 34 | `GivenLeftovers` | L133–135 | `function` | Grants 1 `leftovers` (shared between `LeftoversHome` & `chunk14` Ashley!) |
| 35 | `Jirachi` | L136 | `manualOnly` | `chunk51` Aqua Cave Jirachi `PDEvent` + roaming unlock |
| 36 | `MeetAbsol` | L137 | `trusted` | Route 10 Absol cutscene (`chunk15`) |
| 37 | `ReachCliffPC` | L138 | `trusted` | Reached Cragonos Cliffs PokéCenter (`chunk17`; updates `chunk16` blackout destination) |
| 38 | `BlimpwJT` | L139 | `trusted` | Blimp ride from Cragonos Peak (`chunk18`) to Anthian (`chunk19`) |
| 39 | `MeetGerald` | L140 | `trusted` | Met Gerald in Anthian PokéBall Shop (`chunk20`) |
| 40–45 | `G4Found/Gave` `Tape`/`Wrench`/`Hammer` | L141–146 | `trusted` | 6 flags for Anthian Gym 4 tool-finding puzzle (`onBeforeEnter_Gym4`) |
| 46 | `SeeTEship` | L147 | `trusted` | Saw Team Eclipse ship exiting Gym 4 (`onExit_Gym4`) |
| 47 | `GeraldKey` | L148–151 | `function` | Requires `badges[4]`; grants `basementkey` |
| 48–49 | `TessStartFollow`, `TessEndFollow` | L152–153 | `trusted` | Tess partner follow flags in `chunk23` Anthian Sewer |
| *(none)* | `GetAbsol` | L154–173 | `pseudo` | Grants `megakeystone` + Lv.45 story Absol holding `Absolite` (`party[1]`, `giveStoryAbsol` `0061.luau` L682–703; undone via `undoGiveStoryAbsol` on loss before `EnteredPast`) |
| 50 | `DefeatTEinAC` | L174–180 | `manual` table | Grants `skytrainpass` + **HM02 Fly** (`obtainTM(2, true)`) after beating Tyler (`num=106`) |
| 51 | `EnteredPast` | L181–187 | `manual` table | Locks in story Absol (`absolMeta = nil`), grants `corekey` after beating Prof. Zak (`num=105`) |
| 52–54 | `LearnAboutSanta`, `BeatSanta`, `NiceListReward` | L189–203 | `manualOnly` | Disabled Christmas 2016 Alolan Sandshrew/Vulpix quest (callback commented out) |
| 55–56 | `G5Shovel`, `G5Pickaxe` | L205–206 | `manualOnly` | Gym 5 digging tools (`onG5GetShovel`/`onG5GetPickaxe`) |
| 57 | `Shaymin` | L210 | `manualOnly` | `chunk17` Shaymin `PDEvent` + roaming unlock |
| 58–65 | `RJO`/`RJP`, `GJO`/`GJP`, `PJO`/`PJP`, `BJO`/`BJP` | L211–218 | mixed | 4-Jewel Desert Castle Ruins puzzle (`RJO`/`BJO` `manualOnly`; others check prior flag sequentially) |
| 66 | `Victini` | L219 | `manualOnly` | `chunk34` Victini `PDEvent` + roaming unlock |
| 67 | `TEinCastle` | L220 | `manualOnly` | Team Eclipse encounter in Castle Ruins (`chunk28`, `num=131,132`) |
| 68 | `Snorlax` | L221 | `manualOnly` | `chunk25` Snorlax `PDEvent` |
| 69 | `GiveEkans` | L222 | `manualOnly` | Sanjay Ekans trade (`PDS.giveEkans` grants `pokeflute`) |
| 70 | `vAredia` | L223–225 | `function` | Requires `badges[4]` + `skytrainpass`; unlocks Aredia Fly point |
| 71 | `gsEkans` | L226 | `manualOnly` | Tracks whether traded Ekans was shiny (changes jar color in `chunk25`) |
| 72 | `RNatureForces` | L227–229 | `function` | Requires `badges[5]`; releases roaming Tornadus/Thundurus (`chunk37`) |
| 73 | `Landorus` | L230 | `manualOnly` | `chunk37` Landorus `PDEvent` + roaming unlock |
| 74 | `Heatran` | L231 | `manualOnly` | `chunk40` Heatran `PDEvent` + roaming unlock |
| 75 | `OpenJDoor` | L232 | `function` | Requires server `flags.hasjkey` (party Unowns O,P,E,N verified by `PDS.hasJKey`) |
| 76 | `Diancie` | L233 | `manualOnly` | `chunk41` Diancie `PDEvent` + roaming unlock |
| 77 | `FluoDebriefing` | L234–237 | `function` | Requires `badges[6]`; grants **HM08 Rock Climb** (`obtainTM(8, true)`) |
| 78 | `vFluoruma` | L238–240 | `function` | Requires `badges[5]`; unlocks Fluoruma Fly point |
| 79 | `TERt14` | L241 | `manualOnly` | Route 14 Eclipse ambush (cutscene commented out in `0647.luau` L12375!) |
| 80 | `RBeastTrio` | L242–244 | `function` | Requires `badges[6]`; releases roaming Raikou/Entei/Suicune (`chunk44`) |
| 81 | `PBSIntro` | L245–248 | `function` | Grants `stampcase` + **`+100` `stampSpins`** (modded from 3 free spins stated in dialogue `0647.luau` L12041!) |
| 82 | `hasHoverboard` | L249 | `manualOnly` | Completed by `PDS.setHoverboard` / `purchaseHoverboard` |
| 83 | `Eevee2Awarded` | L250–260 | `function` | **SECURITY:** Client-callable without server group check (`4205161` only checked client-side in `0647.luau` L1351); grants Lv.5 Eevee (`shinyChance=20000`) |
| 84 | `TessBattle2` | L275 | `manualOnly` | Completed via `Trainers.Battles[171].onWin` (`0116.luau` L2620) |
| 85 | `vFrostveil` | L207–209 | `function` | Requires `badges[6]`; unlocks Frostveil Fly point |
| 86 | `BeatCyn` | L280–282 | `function` | **SECURITY:** Client-callable with no battle verification! Grants `gyaradosite` |
| 87 | `DefeatTEinFC` | L277–279 | `manual` table | Completed after `chunk47` Frostveil Caves Eclipse Admin (`num=159`) |
| 88 | `TalkToTess` | L283 | `trusted` | Frostveil City arrival Tess cutscene (`chunk46`) |
| 89 | `GivenCubchoo` | L284–294 | `function` | **SECURITY:** Client-callable with no battle verification (also called by `Battles[181].onWin`)! Grants Lv.5 Cubchoo (`shinyChance=10000`) |
| 90 | `TessAndWayne` | L295 | `trusted` | Decca Town Tess & Roria League member Wayne scene (`chunk49`) |
| 91 | `vDeccaT` | L296–298 | `function` | Requires `badges[7]`; unlocks Decca Town Fly point |
| 92 | `vPortDe` | L299–301 | `function` | Requires `badges[7]`; unlocks Port Decca Fly point |
| 93 | `TessPortDecca` | L302 | `trusted` | Port Decca arrival scene (`chunk52`) |
| 94 | `ShipTickets` | L303 | `trusted` | Port Decca `ShipTickets` intro |
| 95 | `BeatenOgre` | L304–306 | `function` | **CRITICAL SECURITY:** Client-callable even though `chunk53` Ogre event is commented out! Grants **2 `masterball`s** (`Battles[198].onWin` also calls it) |
| 96 | `Cresselia` | L307 | `manualOnly` | `chunk54` Cresselia `PDEvent` + roaming unlock |
| 97 | `LottoIntro` | L308 | `trusted` | Foxy's Lucky Lotto intro (`chunk20`) |
| 98 | `BoatIntro` | L309–311 | `function` | Grants **HM03 Surf** (`obtainTM(3, true)`); client-callable without Badge 7 check! |
| 99 | `DefeatTyroneInCT` | L312 | `manualOnly` | Crescent Town Eclipse Admin Tyrone (`Battles[199].onWin`) |
| 100 | `vCrescentTown` | L313–315 | `function` | Requires `badges[7]`; unlocks Crescent Town Fly point |
| 101 | `Mew` | L316–318 | `function` | Requires `badges[6]`; unlocks Mew roaming (`chunk57` `ReleaseMew`) |
| 102 | `BeatenAniva` | L319–321 | `function` | **SECURITY:** Client-callable with no battle verification! Grants `soothebell` |
| 103 | `GivenRCoffee` | L322–324 | `function` | **SECURITY:** Client-callable! Grants `rogerscoffee` |
| 104 | `GSBallObtained` | L325–327 | `function` | **SECURITY:** Client-callable with no battle verification! Grants `powerweight` (despite event name `GSBallObtained`!) |
| *(MISSING!)* | **`GiveAurSArceus`** | L261–274 | `function` | **CRITICAL EXPLOIT / BACKDOOR:** Completely unconditional client-callable function, AND **absent from `indexToEvent`**, so completion NEVER persists across sessions! Grants **Lv.100 Arceus** (`ivs={31,31,31,31,31,31}`, `evs={0,252,0,252,4,0}`, **`cheatSpeed=999`**, `untradable=true`) once per session infinitely! |
| *(MISSING!)* | **`TessAfterGym`** | L276 | `trusted` | **PERSISTENCE BUG:** Absent from `indexToEvent` (`0061.luau` L3613–3720), so `onExitC_gym7` (`0647.luau` L13136–13188) resets and replays every session after rejoin! |

---

### 3.2 Client `Plugins.Events` Complete Handler Catalog (`ServerStorage.Plugins.Events`, `0647.luau`, 14,320L) [`VERIFIED`]

#### Top-Level Remote/Network Listeners & Helpers (`0647.luau` L1–111) [`VERIFIED`]
- **`onObtainItemSound`** (`L31–33`, sound `288899943`), **`onObtainBadgeSound`** (`L34–36`, `306170183`), **`onObtainKeyItemSound`** (`L37–39`, `304774035`).
- **`ReplicatedStorage.Remote.PickUpManaphyEgg.PlaySound.OnClientEvent`** (`L41–47`): If player is in `chunk11`, plays sound `409175253` parented to the egg's `Main` part (residual listener for excluded `ManaphyEvent`, `0455.luau`).
- **`_p.Network:bindEvent('eggFound', ...)`** (`L49–58`): Sets `PlayerData.daycareManHasEgg = true`; if currently in `chunk9`, turns `chunk.npcs.DayCareMan` to face `Vector3.new(0, 0, -1)`.
- **`_p.Network:bindEvent('SkipToBridge', function(trainerName))`** (`L61–89`): Custom admin/debug story-skip event! Sets `trainerName`, marks `MeetJake`, `MeetParents`, `ChooseFirstPokemon`, `JakeBattle1` completed locally, fades out, reloads `chunk1`, teleports player to `chunk.npcs.HealGuy` (`+Vector3.new(0, 0, 5)`), and fades in.
- **`touchEvent(eventName, part, completeOnTouch, eventFn)`** (`L91–107`): Reusable `.Touched` one-shot cutscene trigger helper (checks `completedEvents[eventName]`, fires `PlayerData:completeEvent(eventName)` if `completeOnTouch`).

#### Character Renames Across This Fork (`VERIFIED`)
This PBB Reborn fork partially renamed main cast members inconsistently across `0647.luau`: Jake → **"Anthony"** (still "Jake" in Anthian/later chunks), Prof. Cypress → **"Professor Zak"**, Gym 1 Chad → **"Terence"**, Gym 2 Sebastian → **"Faltz"** (still "Spencer" at `L3716`), Tess → **"Teresa"** / **"Tess"**, Gym 3 Naya → **"Caleb"**, Gym 4 Stephen → **"Erick"**, Gym 5 Ryan → **"Fred"**, Gym 6 → **"Rose"** (unchanged), custom Gym 7 → **"Anna"**, custom Gym 8 → **"Skylar"**.

#### Complete Table of All 150 Returned Event Handlers (`0647.luau` L112–14320) [`VERIFIED`]
*(146 active `[ACT]`, 4 commented-out/disabled `[DIS]`)*

| # | Status | Lines | Handler Name | Key Triggers, Battles, Quests, Shops, Teleports, Music & Bugs |
|---:|:---:|---|---|---|
| 1 | `ACT` | L113–120 | `init` | Binds local references `Utilities`, `MasterControl`, `chat`, `interact`, `completedEvents`, `network` |
| 2 | `ACT` | L121–307 | `onLoad_colosseum` | Wires **Move Deleter** (`PDS.deleteMove`), **Move Reminder** (`PDS.remindMove`, 1 Heart Scale or `$30,000`), and Colosseum info NPCs |
| 3 | `ACT` | L308–317 | `onLoad_resort` | Wires Trade Resort NPCs |
| 4 | `ACT` | L318–373 | `onExit_yourhomef1` | First exit cutscene: Anthony/Jake greets player outside home, walks to lab (`MeetJake`) |
| 5 | `ACT` | L374–502 | `onLoad_chunk1` | Mitis Town / Route 1: parents outside lab (`MeetParents`), Gate1 blocker before starter, **HealGuy** (`PDS.getPartyPokeBalls`), post-`ParentsKidnappedScene` state |
| 6 | `ACT` | L503–912 | `onBeforeEnter_lab` | Prof. Zak starter lab: **21-starter selection** (`ChooseFirstPokemon`, `PDS.getStarterData`), **Rival Battle 1** (`num=107`, custom rival OST `121318954343383`, `JakeBattle1`, `IgnoreBlackout`), **David** Robux extra starter seller (`PDS.buyStarter`, 100 R$) |
| 7 | `ACT` | L913–923 | `onBeforeEnter_yourhomef1` | Mom dialogue & healing; reflects `ParentsKidnappedScene` |
| 8 | `ACT` | L924–928 | `onBeforeEnter_friendhomef1` | Jake's house interior NPCs |
| 9 | `ACT` | L929–1010 | `onDoorFocused_Gate1` | Team Eclipse kidnaps parents at Dig Site (`ParentsKidnappedScene`); aborts door entry until cutscene completes |
| 10 | `ACT` | L1011–1192 | `onLoad_chunk2` | Cheshma Town / Gale Forest / Route 2: Linda steals Bronze Brick (`BronzeBrickStolen`), Gale Forest confrontation & battle (`num=108`, mus `619682749`, `BronzeBrickRecovered`) |
| 11 | `ACT` | L1193–1196 | `onBeforeEnter_LindaHome` | Wires Linda's house NPC |
| 12 | `ACT` | L1197–1251 | `onExit_LindaHome` | Jake tracks Linda toward Gale Forest (`JakeTracksLinda`) |
| 13 | `ACT` | L1252–1324 | `onBeforeEnter_PokeCenter` | **Global PokéCenter Nurse Joy** (takes party balls via `PDS.getPartyPokeBalls`, animates healing machine, plays `301970857` + `300394295`, NurseBow) + **PokéMart Clerk** (`Menu.shop:open()`) |
| 14 | `ACT` | L1325–1349 | `onBeforeEnter_SawsbuckCoffee` | Free Sawsbuck Coffee NPC (`GivenSawsbuckCoffee`) + Coffee shop (`openShop('coffee')`) |
| 15 | `ACT` | L1350–1374 | `onBeforeEnter_EeveeHouse` | Group-join Eevee NPC: checks `player:IsInGroup(4205161)` client-side, calls `Eevee2Awarded` |
| 16 | `ACT` | L1375–1704 | `onBeforeEnter_Gym1` | Silvent Electric Gym: light-circuit puzzle, **Gym Leader Terence** (`num=109`, VS `Terence`, mus `494373237`, Badge 1 / TM24 Thunderbolt; `IntroducedToGym1`) |
| 17 | `ACT` | L1705–1789 | `onExit_Gym1` | Post-Badge 1 **RTD** device gift cutscene (`ReceivedRTD`) |
| 18 | `ACT` | L1790–1827 | `onLoad_chunk3` | Silvent City: HM01 Cut NPC (`GetCut` after Badge 1), **Custom `GenesectBlocker` + `CaveDoor:chunk57` (Mew Secret Lab)** unlocked at Badge 6 (`L1813–1825`) |
| 19 | `ACT` | L1828–1958 | `onLoad_chunk4` | Route 5 / Old Graveyard: Running Shoes giver (`RunningShoesGiven`) & Route 5 NPCs |
| 20 | `ACT` | L1959–2016 | `onDoorFocused_Gate4` | Rival Battle 2 (`num=110`, mus `121318954343383`, `JakeBattle2`) |
| 21 | `ACT` | L2017–2091 | `onExit_Gate4` | Brimber City intro with Jake & Gym 2 Leader (`TalkToJakeAndSebastian`) |
| 22 | `ACT` | L2092–2106 | `onBeforeEnter_FriendshipHouse` | Friendship checker NPC (`PDS.getHappiness`) |
| 23 | `ACT` | L2107–2124 | `onLoad_chunk5` | Brimber City: Gym 2 unlock check (`GroudonScene`) + Badge 2 gate |
| 24 | `ACT` | L2125–2207 | `onLoad_chunk6` | Route 6: Mt. Igneus entrance (`loadChunk('chunk7')`) |
| 25 | `ACT` | L2208–2754 | `onLoad_chunk7` | Mt. Igneus interior: Eclipse Boss & **Groudon awakening cutscene** (`num=111`, mus `317470444`, `GroudonScene`, reloads `chunk6`) |
| 26 | `ACT` | L2755–2999 | `onBeforeEnter_Gym2` | Brimber Fire Gym: lava jumping puzzle (`SetJumpEnabled(true)`), **Gym Leader Faltz** (`num=112`, VS `Faltz`, mus `494373237`, Badge 2) |
| 27 | `ACT` | L3000–3048 | `onLoad_chunk8` | Route 7: dam water level state (`DamBusted`) |
| 28 | `ACT` | L3049–3097 | `onBeforeEnter_SawMill` | **Custom Post-8-Badge Boss `Defaultio` / Lumberjack Boss Josh** (`num=217`, mus `494373237`, `GSBallObtained` -> awards `Power Weight`; **BUG** `L3089` overwrites interact even if player loses!) |
| 29 | `ACT` | L3098–3136 | `onBeatLumberjack` | SawMill lumberjack win hook |
| 30 | `ACT` | L3137–3212 | `onLoad_chunk9` | Lagoona Lake: **DayCareMan** (`PDS.getDCPhrase`, `takeEgg`, `keepEgg`), lake water state |
| 31 | `ACT` | L3213–3374 | `onBeforeEnter_DayCare` | DayCare Lady (`PDS.getDCInfo`, `leaveDCPokemon`, `takeDCPokemon`) + B/W Seviper/Zangoose egg giver (`ReceivedBWEgg`) |
| 32 | `ACT` | L3375–3625 | `onBeforeEnter_DomeLab` | Fossil Reviver (`PDS.hasFossil`, `reviveFossil` — 11 fossils + fossil eggs) & **UMV Submarine Dive** (`IntroToUMV`, `TestDriveUMV`, `PDS.countBatteries`/`dive`, `ToggleSubmarine`, underwater fog, loads `mining` chunk & returns to `chunk9`) |
| 33 | `ACT` | L3626–3651 | `onBeforeEnter_OldRodHouse` | Fisherman grants **Old Rod** (`GetOldRod`, requires `DamBusted`) |
| 34 | `ACT` | L3652–3748 | `onLoad_chunk10` | Route 8: Jake following partner (`JakeStartFollow`/`JakeEndFollow`), Odd Keystone well check (`PDS.hasOKS`) |
| 35 | `ACT` | L3749–3769 | `onDoorFocused_Gate8` | Prevents leaving Route 8 while Jake is following |
| 36 | `ACT` | L3770–3873 | `onBeforeEnter_Kresmas` | Legacy Christmas 2015 Snover cabin (`GivenSnover`, `num=641`) |
| 37 | `ACT` | L3874–5080 | `onLoad_chunk11` | **Rosecove City & Beach (1,207L):** **Custom Cynthia Boss** (`num=136`, VS `Cynthia`, mus `2049088345`, `BeatCyn` -> `Gyaradosite`, `L3874–3923`), **Animated Beach Waves** (`1/7` wild `MiscEncounter` on touch while speed > 0.5, `L3927–3951`), King's Rock NPC (`KingsRockGiven`), **Lighthouse Eclipse Raid** (`num=69,70,71`, mus `317470444`, `LighthouseScene` -> `Protector`), `JakeAndTessDepart` cutscene |
| 38 | `ACT` | L5081–5122 | `onExit_Gate9` | Rosecove welcome cutscene (`RosecoveWelcome`) |
| 39 | `ACT` | L5123–5271 | `onBeforeEnter_Gym3` | Rosecove Water Gym: `RuntimeModules.Gym3Puzzle`, **Gym Leader Caleb** (`num=113`, VS `Caleb`, mus `494373237`, Badge 3) |
| 40 | `ACT` | L5272–5346 | `onExit_Gym3` | Post-Gym 3 Professor encounter (`ProfAfterGym3`) |
| 41–71 | `ACT` | L5347–6221 | **Haunted Mansion Suite (31 handlers)** | `setRotomEventValue`, `onEnter/ExitHauntedMansion` (enables indoor `GrassEncounterChance=3`), `RotomElectrifyFrom`, `onLoad_chunk13`, `HMFoyer` (**Litwick blue candles 1/30 chance**), `HMStub1`/`2`, `HMMotherLounge` (**behind-player rocking chair state machine revealing hidden TM**), `HMMusicRoom`..`HMBadBedroom` + **7 `onHaunted*Clicked` Rotom stages** (`Jukebox`, `Computer`, `Toaster`, `Television`, `HairDryer`, `BabyMonitor`, `GameBoy` -> launches `RuntimeModules.RotomGBC` minigame [auto-skipped on touch devices] -> wild `Gameboy` Rotom!) |
| 72 | `ACT` | L6222–6455 | `onLoad_chunk12` | Route 9: Jake & Tess double-arc battles (`num=72,73`, mus `121318954343383`/`197819173`, `JTBattlesR9`), Badge 4 gate |
| 73 | `ACT` | L6456–6520 | `onLoad_chunk14` | Roria Hotel Construction Site: **Custom Tower Boss Ashley** (`num=151`, VS `Ashley`, `battleSceneType='Work'`, mus `494373237`; **shares `GivenLeftovers` flag** with `LeftoversHome`!) |
| 74 | `ACT` | L6521–6536 | `onBeforeEnter_LeftoversHome` | Grants `Leftovers` (`GivenLeftovers`) |
| 75 | `ACT` | L6537–7050 | `onLoad_chunk15` | Route 10: spinning windmill blades, daily **Beekeeper** (`PDS.getHoneyData`/`getHoney`), **Honey Tree** visual state (Teddiursa/Combee), **Absol cutscene** (`MeetAbsol`) |
| 76–77 | `ACT` | L7051–7156 | `onBeforeEnter_CableCars`, `CableCarPeak` | Cable Car / Sky Train access (`PDS.hasSTP`) |
| 78 | `ACT` | L7157–7162 | `onBeforeEnter_DrifloonWindmill` | Friday Drifloon check (`PDS.isDinWM`) |
| 79 | `ACT` | L7163–7166 | `onLoad_chunk17` | Cragonos Cliffs: completes `ReachCliffPC` |
| 80 | `ACT` | L7167–7446 | `onLoad_chunk18` | Cragonos Peak: Blimp flight cutscene with Jake & Tess (`BlimpwJT`, loads `chunk19`) |
| 81 | `ACT` | L7447–7772 | `onLoad_chunk19` | Anthian Housing District: Tuesday Trubbish Dumpster (`PDS.isTinD`), blimp return to `chunk18`, Eclipse invasion state |
| 82–83 | `ACT` | L7773–7828 | `cameraOffset_Museum`, `onBeforeEnter_Museum` | Custom curved museum camera offset + Museum NPCs |
| 84 | `ACT` | L7829–8233 | `onLoad_chunk20` | Anthian Shopping District: Gerald basement key (`GeraldKey`), **Ash-Greninja Robux dealer** (`PDS.buyAshGreninja`, 250 R$, `L8173–8231`) |
| 85 | `ACT` | L8234–8331 | `onBeforeEnter_LottoShop` | **Custom Foxy's Lucky Lotto (`LottoIntro`):** Charges `$3,000` (`PDS.buyTicket`), rolls **client-side RNG** `awardlevel` `0..5`, calls `PDS.giveTicketItems(awardlevel)` (exploitable!) |
| 86–87 | `ACT` | L8332–8547 | `onBeforeEnter/Exit_PokeBallShop` | Gerald story (`MeetGerald`, `FluoDebriefing`) + Specialty PokéBall Shop (`openShop('ball')`) |
| 88–89 | `ACT` | L8548–8567 | `onBeforeEnter_StoneShop`, `ZombiesHardware` | Evolution Stone Shop (`openShop('stone')`) + Hardware NPCs |
| 90 | `ACT` | L8568–8729 | `onBeforeEnter_HerosHoverboards` | **Hero's Hoverboards Shop:** Free `Basic` styles (`PDS.setHoverboard`) vs 50 R$ Deluxe styles (`PDS.ownsHoverboard`/`purchaseHoverboard`) |
| 91 | `ACT` | L8730–8735 | `onBeforeEnter_SixthsFurniture` | Furniture shop NPCs |
| 92 | `ACT` | L8736–8812 | `onBeforeEnter_RorianBraviary` | Third-party Roblox clothing catalog store (`Network:get('RorianBraviary', 'open')`) |
| 93 | `ACT` | L8813–8893 | `onBeforeEnter_SushiPlace` | **Magik Sushi (`PDS.buySushi`, `$5,000`):** Sushi eating animation (`EatSushi`/`R15_Sushi`) + fortune cookie item (berries or Prism Scale) |
| 94–96 | `ACT` | L8894–8921 | `onBeforeEnter_ApartmentLow`/`Medium`/`High` | Anthian apartment interiors |
| 97 | `ACT` | L8922–9036 | `onLoad_chunk21` | Anthian Battle District: Battle District NPCs & Gym 4 entrance |
| 98–100 | `ACT` | L9037–9592 | `cameraOffset_Gym4`, `onBeforeEnter/Exit_Gym4` | Anthian Flying Gym: custom altitude camera, 3-tool scavenger hunt (`G4Found/Gave Tape/Wrench/Hammer`), wind puzzles, **Gym Leader Erick** (`num=96,97,98`, VS `Erick`, mus `494373237`, Badge 4), Eclipse ship cutscene (`SeeTEship`) |
| 101 | `ACT` | L9593–10657 | `onLoad_chunk22` | **Anthian Park Climax (1,065L):** Legacy Santa lawyer (`LearnAboutSanta`/`NiceListReward`), **Prof. Zak Eclipse Reveal**, story **Absol + Mega Keystone** (`GetAbsol`), **Prof. Zak Battle** (`num=105`, VS `Prof. Zak`, mus `506415622`), **Dialga & Palkia** time-freeze portal into past `chunk23` (`EnteredPast`, mus `316929620`/`510817248`) |
| 102–103 | `ACT` | L10658–10820 | `onLoad_chunk23`, `onDoorFocused_C_chunk20` | Anthian Sewer: **Past-Anthian monochrome filter** (`ColorCorrection.Saturation = -1`, `L10668`), Tess following partner (`TessStartFollow`/`TessEndFollow`) |
| 104 | `ACT` | L10821–11110 | `onBeforeEnter_EnergyCore` | **Eclipse Admin Tyler Battle** (`num=106`, mus `619682749`) with custom `blackoutHandler`; restores present `chunk22`, completes `DefeatTEinAC` (`Sky Train Pass` + **HM02 Fly**) |
| 105 | `ACT` | L11111–11162 | `onLoad_chunk24` | Route 11 Desert: **deep sand 0.5× speed multiplier** (`RunningShoes:setSpeedMultiplier('Sand', 0.5)`) + dynamic day/night desert fog color interpolation |
| 106 | `ACT` | L11163–11202 | `onBeforeEnter_Greenhouse` | Gracidea flower quest (`PDS.getGreenhouseState`, requires all 5 Flabébé/Floette/Florges colors in party -> grants `gracidea`) |
| 107 | `ACT` | L11203–11291 | `onLoad_chunk25` | Aredia City (`vAredia`): **Sanjay Ekans Trade** (`PDS.giveEkans` -> `Poké Flute`; shiny Ekans sets `gsEkans` changing display jar colors) |
| 108–111 | `ACT` | L11292–11420 | `onLoad/Unload_gym5`, `onG5GetShovel`/`Pickaxe` | Aredia Ground Gym: `RuntimeModules.Gym5`, **Gym Leader Fred** (`num=126`, VS `Fred`, mus `494373237`, Badge 5) |
| 112–120 | `ACT` | L11421–11885 | `onLoad_chunk28`–`34`, `onUnload_chunk33`, `onActivateMummy` | **Desert Castle Ruins (9 handlers):** Eclipse battles (`num=131,132`, `TEinCastle`), `RuntimeModules.PuzzleJ`, 4 jewels (`RJO`/`GJO`/`PJO`/`BJO`), torch/rope burning tool (`c33f08c4`), **Mummy Battle** (`num=130`, mus `619613819`), `chunk34` Victini chamber |
| 121 | `ACT` | L11886–11991 | `onLoad_chunk37` | Nature's Den: **Tornadus & Thundurus** roaming release (`RNatureForces`) + floating **Landorus** hover animation |
| 122 | `ACT` | L11992–11996 | `onBeforeEnter_PowerPlant` | Rotom appliance room check (`PDS.hasRTM`) |
| 123 | `ACT` | L11997–12007 | `onLoad_chunk38` | Route 13: Diancie Jewel Door check (`OpenJDoor`, `PDS.hasJKey`) |
| 124 | `ACT` | L12008–12011 | `onLoad_chunk39` | Fluoruma City (`vFluoruma`) |
| 125 | `ACT` | L12012–12085 | `onBeforeEnter_PBStampShop` | Poké Ball Stamp Shop (`PBSIntro` -> Stamp Case + 100 spins; `RuntimeModules.PBStamps`) |
| 126–128 | `ACT` | L12086–12301 | `onLoad/Unload_gym6`, `onExitC_gym6` | Fluoruma Grass Gym: `RuntimeModules.Gym6`, **Gym Leader Rose** (`num=147`, VS `Rose`, mus `494373237`, Badge 6), `FluoDebriefing` -> **HM08 Rock Climb** |
| 129 | `ACT` | L12302–12346 | `onLoad_chunk40` | Igneus Depths: scrolling `Lavafall` texture + **Heatran** idle/roar animations |
| 130 | `ACT` | L12347–12374 | `onLoad_chunk41` | Chamber of the Jewel: **Diancie** sparkle animation |
| 131 | `DIS` | L12375–12700 | `onLoad_chunk43` *(COMMENTED OUT)* | `--[==[ Removed for bug fixing` — Route 14 Jake-joins-Eclipse reveal & battles (`num=152,153,160`, `TERt14`) are **completely disabled**! |
| 132 | `DIS` | L12701–12755 | `onDoorFocused_Gate19` *(COMMENTED OUT)* | Legacy Tess Battle 2 (`num=160`) replaced by `onLoad_chunk45` |
| 133 | `ACT` | L12756–12825 | `onLoad_chunk45` | Route 15 (Snow): **Tess Battle 2** (`num=171`, mus `197819173`, `TessBattle2`) + Badge 7 Eclipse cave blocker |
| 134 | `DIS` | L12826–12836 | `onLoad_chunk46` *(COMMENTED OUT)* | Unused stub checking `BeatenZakSecond` |
| 135 | `ACT` | L12837–12946 | `onLoad_chunk44` | Cragonos Sanctuary: **Raikou, Entei & Suicune** animated escape releasing roaming Beast Trio (`RBeastTrio`) |
| 136 | `ACT` | L12947–13044 | `onLoad_chunk46` | **Custom Frostveil City:** `vFrostveil`, Tess arrival (`TalkToTess`), **Custom Boss Rawson** (`num=181`, mus `494373237`, `GivenCubchoo` via `Battles[181].onWin`; commented-out Ashley VS card), Badge 7 + `DefeatTEinFC` Eclipse blocker |
| 137–138 | `ACT` | L13045–13188 | `onLoad_gym7`, `onExitC_gym7` | **Custom Frostveil Ice Gym:** **Gym Leader Anna** (`num=166`, VS `Anna`, mus `494373237`, Badge 7 Peak Badge / TM14 Blizzard) + post-gym Tess cutscene (`TessAfterGym` — **fails to save across sessions!**) |
| 139 | `ACT` | L13189–13327 | `onLoad_chunk47` | **Custom Frostveil Caves:** Eclipse Admin battle (`num=159`, `battleSceneType='TECave'`, mus `317470444`, `DefeatTEinFC`) |
| 140 | `ACT` | L13328–13400 | `onLoad_chunk49` | **Custom Decca Town:** `vDeccaT`, Tess & Roria League member Wayne cutscene (`TessAndWayne`) |
| 141 | `ACT` | L13401–13583 | `onLoad_chunk52` | **Custom Port Decca:** `vPortDe` (**BUG** `L13402`: checks `completedEvents.vPortDecca` instead of `vPortDe`!), `TessPortDecca`, Roger intro, **BoatIntro** -> grants **HM03 Surf**, boat ride to `chunk55` |
| 142 | `ACT` | L13584–13596 | `onBeforeEnter_BPMart` | Port Decca BP Shop (`openShop('bpstore')`) |
| 143 | `ACT` | L13597–13655 | `onBeforeEnter_ShipTickets` | Ship Tickets desk (`ShipTickets`; **BUGS**: `L13601` checks `completedEvents.ShipTicketss` with double `s` so cutscene replays every visit; `L13646`/`13652` call lowercase `salesperson:say` instead of `:Say` and index `interact[salesperson]` instead of `interact[salesperson.model]`!) |
| 144 | `ACT` | L13656–13725 | `onLoad_chunk53` | **Custom Route 19 Swamp:** Fog setup (**BUG** `L13661–13662`: reassigns local `fogend`/`fogstart` instead of `lighting.FogEnd`/`FogStart`!); **commented-out 100K Ogre Event** (`num=198`, `BeatenOgre`, 2 Master Balls, `L13684–13723`) |
| 145–146 | `DIS`/`ACT` | L13726–13758 | `onLoad_chunk54` | Duplicate stub (`L13726–13731` disabled) + active **Cresselia** floating bob animation |
| 147 | `ACT` | L13759–14081 | `onLoad_chunk55` | **Custom Crescent Town:** `vCrescentTown`, BoatMan return to `chunk52` (**BUG** `L13815`: `interact[pilot.model]` is nested inside `if d and d.viaBoat then`, so players who Fly/load into `chunk55` cannot talk to BoatMan!), **Eclipse Admin Tyrone** kidnapping Tess (`num=199`, `DefeatTyroneInCT`), **Aniva** Battle Line boss (`num=216`, `BeatenAniva` -> `Soothe Bell`), **CoffeeGuy** (`GivenRCoffee` -> `Roger's Coffee`) |
| 148 | `ACT` | L14082–14168 | `onLoad_gym8k` | **Custom Crescent Fairy Gym (Room K of `gym8a`–`8k`):** **Gym Leader Skylar** (`num=208`, VS `Skylar`, mus `494373237`, Badge 8 Pixie Badge, TM99 Dazzling Gleam, Lv.100 trade obedience) |
| 149 | `ACT` | L14169–14174 | `onLoad_chunk57` | **Custom Secret Lab (Mew):** Sets `Mew`/`ComputerInteract` (`InanimateInteract.ReleaseMew`) |
| 150 | `ACT` | L14175–14320 | `onLoad_chunk51` | **Custom Aqua Cave (Jirachi):** At night (`not DataManager.isDay`), listens to `player.Chatted` matching `^i%s+wish%s+%a` near `(-273.343, 52.488, -234.183)`; logs wish to DataStore `'Doc'` key `'wish3'` via **`network:post('Doc', 'wish', msg)`** (`0054.luau` L396–403); plays orb cutscene (mus `380888410`) and launches wild `Wish` Jirachi battle (mus `608811548`) |

### 3.3 Intro Sequence (`ServerStorage.Plugins.Intro`, `0622.luau`, 994L) [`VERIFIED`]
- **`Intro:perform(loadedGui, onLoad)` (`0622.luau` L515–991):**
  - Preloads splash & Hoopa fire sprites, displays credits (`TGE Entertainment` / `FunZy, Leroy, Austin, Small, mrbobbilly`), animates dual fire `AnimatedSprite`s + Hoopa reveal, plays `Assets.musicId.ContinueScreen` (`140125260739338`, `0474.luau` L4).
  - Waits for `CLICK/TAP TO PLAY`, invokes `_p.Network:get('PDS', 'getContinueScreenInfo')`:
    - **Returning Player:** Shows Trainer Card summary (`trainerName`, `badges`, `owned` Pokédex count) with **Continue** (`PDS.continueGame` -> `PlayerData:loadEtc(etc)` -> loads saved chunk/room/CFrame) and **New Game** (shows overwrite warning confirmation).
    - **New Player:** Calls `PDS.startNewGame`, loads `chunk1`, enters `Intro:newGame`.
- **`Intro:newGame` (`0622.luau` L16–390) & `newPlayerInfo` (`L392–513`):**
  - Plays custom aerial Mitis tour OST `136838428842871` (`--new_player_cutscene_preview_mitis`, `L31`), runs skippable 4-camera-shot tour of Mitis Town, Route 1, Dig Site, Prof. Lab, and bedroom window (`L42–186`).
  - Spawns player in `chunk1` → `yourhomef1` → sub-room `yourhomef2` bed (`NewGameSpawn`), plays sleep/wake/alarm-clock throw sequence (R15 uses `R15_IntroSleep`/`R15_IntroWake`/`R15_IntroTossClock`; R6 uses `IntroSleep`/`IntroSit`; alarm SFX `292244949`, smash SFX `292244971`, `L200–345`).
  - Opens Trainer Card name prompt (`_p.Menu.card:enterName()`, gated by `Chat:CanUserChatAsync`), displays developer info popup (`newPlayerInfo`, references `"Project Bronze"` / `"Pokemon Brick Bronze Reborn"` and notes Roblox Guests cannot save), then hands control to player to walk downstairs (`onExit_yourhomef1` -> `MeetJake` -> `onBeforeEnter_lab`).

---
## 4. Wild Encounter, Fishing & Step/Walk Systems (`WalkEvents`, `Fishing`, `Region`, `BattleEngine`, `PlayerDataService`)

### 4.1 Step Tracking, Grass Detection & Sand Footprints (`ServerStorage.Plugins.WalkEvents`, `0648.luau`, 215L) [`VERIFIED`]
- **Main Loop (`WalkEvents:beginLoop`, `0648.luau` L186–212):** Runs on `RunService.Heartbeat` (started at end of `Driver` `0610.luau` L417).
  1. Only runs while `_p.MasterControl.WalkEnabled` and `not _p.Battle.currentBattle`.
  2. Calls **`_p.NPC.trainersCheck()` FIRST** (`L196`); if a trainer spots the player, aborts step processing immediately.
  3. Computes horizontal XZ delta `(pos - lastTorsoPos) * Vector3.new(1, 0, 1)` (`L199–202`).
  4. Raycasts downward from torso (`up = +1.5`, `down = -5.5`, or `hoverdown = -7.5` when `_p.Hoverboard.equipped`, `L11–13, L204–206`), ignoring non-collidable parts **EXCEPT** parts named `'Grass'` or `'MiscGrass'`.
  5. Accumulates `distanceWalked`; whenever grounded and `distanceWalked >= studsPerGrassStep` (**`2` studs**, `L17`), invokes `onStepTaken(isInGrass, isInMiscGrass)`.
- **Sand Footprints (`0648.luau` L110–166):** When standing on a BasePart named `'Sand'`, binds `ReplicatedStorage.Animation:BindKeyframeReachedEvent('walk', 'RightFootDown'/'LeftFootDown', ...)` (`0030.luau` L8–15) to place decal `329666477` footprints beneath R6 feet (3s hold + 1s fade-out; suppressed while running).
- **Custom Step Hooks (`bindToStep`/`unbindFromStep`, `L168–184`):** Used by `Fishing` (`'FishingStreak'`) to reset fishing chain on walking (`0619.luau` L47, L199).

### 4.2 Exact Wild Encounter Formula, Repel, Roaming, Egg Cycles & Overworld Abilities (`VERIFIED`)
1. **Wild Encounter Roll (`WalkEvents.onStepTaken`, `0648.luau` L79–93):**
   - Selects encounter table: `regionData.Grass` (when `inGrass` OR `regionData.GrassNotRequired` respecting `not (chunk.indoors and regionData.NoGrassIndoors)`) or `regionData.MiscEncounter` (when `inMiscGrass`).
   - **Post-Encounter Grace:** Enforces `immunitySteps = 8` grass steps (**16 studs**) after every wild encounter before rolling again (`L19, L83–87`).
   - **Probability Formula:** `math.random(100) <= (regionData.GrassEncounterChance or 12)` — default **12% per 2 studs** walked (caves override to 1%–4%, Mt. Igneus = 20%, Old Graveyard = 9%, Haunted Mansion = 3%).
   - Calls `_p.Battle:doWildBattle(encounter, nil, _p.Repel.steps > 0)` and resets `immunitySteps = 8`.
2. **Repel System (`0610.luau` L175–183, `0473.luau` L126–171, `0648.luau` L63–78, `0654.luau` L317–325, `0041.luau` L399–409):**
   - Step counts stored doubled on client (`steps * 2` because grass checks occur every 2 studs): `Repel = 200` (100×2), `Super Repel = 400` (200×2), `Max Repel = 500` (250×2). Decrements by 1 per grass step; at 0 prompts to reuse another (`PDS.useItem`).
   - **Level Filter:** Client rolls candidate level `l` from precomputed day/night distribution `encounter.ld[isDay and 1 or 2]` (`0105.luau` L27–56); if `l < PlayerData.firstNonEggLevel`, aborts silently. Otherwise sends `rfl = l` (repel-forced level) to server, which filters `encounterList` to entries whose `[minLv, maxLv]` contains `rfl` and matches day/night (`0041.luau` L399–409).
3. **Server Encounter Generation, Roaming & Conditional Encounters (`BattleEngine:new`, `0041.luau` L325–465):**
   - **Day/Night Filtering (`L410–414`):** `entry[5] == 'day'` has weight 0 at night; `'night'` has weight 0 during day.
   - **Weather Injection (`L342`):** `encounterData.Weather` sets `self.startWeather` (used by `chunk24` Route 11 `sandstorm`).
   - **Verification / Event Flags (`L338–340`):** `encounterData.Verify(PlayerData)` (e.g., `Odd Keystone`, `Gracidea`, `Poké Flute`, `Drifloon` Friday, `Trubbish` Tuesday, `Landorus`, `Victini`, `Diancie`) and `encounterData.PDEvent` (`completeEventServer`) gate static encounters.
   - **Roaming Legendaries (`L364–387`, `0105.luau` L1447–1461):** On normal unlocked non-rod encounters, rolls `PlayerData:random2(4096) <= roamChance` (`4/4096` base; `×4` with Roaming RO-Power Lv1; `×2` with `RoamingCharm` GamePass; max `32/4096` = 1/128). Draws Level 40 from unlocked `completedEvents` pool (`Jirachi` 4, `Shaymin` 4, `Victini` 4, `RNatureForces` -> Thundurus 3 / Tornadus 3, `Landorus` 2, `Heatran` 4, `Diancie` 4, `RBeastTrio` -> Raikou/Entei/Suicune 3 each, `Cresselia` 4, `Mew` 3), clears `rfl`, plays legendary battle music `608811548` vol `0.8`.
   - **Special Formes (`L430–446`):** Pumpkaboo/Gourgeist (`s` 30%, avg 50%, `L` 15%, `S` 5%), Flabébé/Floette/Florges (red 40%, `o` 30%, `y` 20%, `w` 9%, `b` 1%), Unown (`a`–`z` 2/54 each, `!` 1/54, `?` 1/54), Crystal Onix (`chunk42`/`chunk43`, shiny-locked `foe[6] = false`, `forme = 'crystal'`).
   - **Hidden Ability (`L451–453`):** Only rolled if player owns `AbilityCharm` GamePass (`random2(512) == 69` → 1/512).
4. **Egg Hatching, DayCare Exp & Overworld Poison (`0648.luau` L18, L49–62; `0061.luau` L853–891):**
   - `grassStepsPerEggStep = 2` (1 egg step = 4 studs). Every 256 egg steps (**512 grass steps = 1,024 studs**), posts `PDS.completedEggCycle`.
   - Server anti-cheat cooldown (`0061.luau` L859–863): rejects calls faster than `30s` on foot, `20s` on `Basic` Hoverboard, `15s` on Deluxe Hoverboard.
   - Calls `Daycare_tryBreed()` (70%/50%/20% or 88%/80%/40% with `OvalCharm`, posts `'eggFound'`), adds `+256` Exp to deposited DayCare Pokémon, adds happiness `(2, 2, 1)` to non-egg party Pokémon, and subtracts `reduceBy` from non-fossil eggs' `eggCycles` (`checkForHatchables` posts `'hatch'` -> queued in `WalkEvents.queuedHatch`).
   - **Overworld Poison Damage:** `NOT FOUND` — completely absent from both `WalkEvents` and `PlayerData:completedEggCycle` (matches Gen V+ mechanics).
5. **Overworld Abilities Affecting Encounters & Steps (`VERIFIED`):**
   - **`Synchronize`** (`0041.luau` L454–457): **50% chance** to copy `firstNonEgg.nature` onto wild Pokémon (standard & roaming, not `GetPokemon`).
   - **`Suction Cups`** (`0619.luau` L162): **100% fishing bite chance** (vs 80% base) when `firstNonEggAbility == 'Suction Cups'`.
   - **`Flame Body` / `Magma Armor`** (`0061.luau` L869–876): Any non-egg party Pokémon sets `reduceBy = 2`, stacking multiplicatively with Hatching RO-Power `1 + level` (up to `6` cycles per egg cycle).
   - **`Illuminate`, `Stench`, `Cute Charm`, `Static`, `Magnet Pull`, `Compound Eyes`, `Hustle`, `Vital Spirit`, `Pressure`, `Sticky Hold`, `Arena Trap`, `No Guard`, `Pickup`:** `NOT FOUND` / unimplemented in overworld (`BattleClient:activatePickup` in `0654.luau` L1563–1588 is commented out with `do return end`).

### 4.3 Fishing System (`ServerStorage.Plugins.Fishing`, `0619.luau`, 254L) [`VERIFIED`]
- **Rod Availability (`0619.luau` L19–22, L226–251; `0061.luau` L2324–2331):** `PDS.getWtrOp()` only returns `{ord = true}` (`Old Rod`); **Good Rod, Super Rod, and Surf are commented out / unimplemented** (`0619.luau` L20–21; `0061.luau` L2326 `-- check if can surf`).
- **Casting & Bite Timing (`Fishing:Fish`, `0619.luau` L87–224):**
  - Welds `OldRod` model to `Right Arm` (R6) or `RightHand` (R15), plays `RodCast`/`R15_RodCast` -> `RodIdle`/`R15_RodIdle`, casts bobber with animated `RodString` (`L95–155`).
  - Waits random `0.2..4.2s` (`L157`). Clicking before bite → `"Reeled in too soon..."` + `PDS.resetFishStreak`.
  - Bite roll (`L162`): `100%` if `firstNonEggAbility == 'Suction Cups'`, else `80%` (`math.random(5) > 1`).
  - On bite: displays `'!'` billboard (`L168–194`) for **~0.75s window** (`0.35 + 0.25 + 0.15s`); clicking in time plays `RodReel`, binds `'FishingStreak'` walk-break listener (`L199`), and starts `Battle:doWildBattle(encounters, {battleSceneType = regionData.RodScene or 'Fishing'})`.
- **Chain Fishing Shiny Formula (`0041.luau` L416–419, L448–450):**
  - `shinyChance = math.floor(4096 * math.max(0.025, math.cos(math.min(fishingStreak, 100) / 100 * math.pi / 2)))` (improves from `1/4096` to cap `1/102` at streak ~98–100; resets on shiny, walking, early reel, or missed bite).
- **Data Bug in `chunk49` & `chunk50` `OldRodList` (`0105.luau` L1265–1271, L1291–1297):** Entries pass 4 fields `{'Magikarp', 30, 32, 40}` instead of `{name, weight, time}`, so `ConstantLevelList` sets Lv.10, weight `30`, and time = `32` (never matching `'day'`/`'night'`).

---

## 5. NPC, Dialogue & World Interactables (`Plugins.NPC`, `Plugins.NPCChat`, `InanimateInteract`, `Models.NPCs.*`)

### 5.1 NPC Spawning, Rigging, AI & Trainer Line-of-Sight (`ServerStorage.Plugins.NPC`, `0625.luau`, 600L) [`VERIFIED`]
- **NPC Construction & Trainer Wiring (`NPC:new`, `0625.luau` L29–117):**
  - Reads `#Battle` IntValue -> looks up filtered battle entry in `currentChunk.battles[tostring(v)]` -> checks `BitBuffer.GetBit(PlayerData.defeatedTrainers, v)`.
  - Defeated trainers use `Interact` (and optional `[y/n]` `RematchQuestion`). Undefeated trainers without `InteractRequired` register in weak table `watchingTrainers` (`L106–113`).
  - Static dialogue ModuleScripts under `ReplicatedStorage.Models.NPCs.*`: `JakeDad.Interact` (`0031.luau`, 1L), `OldLady.Interact` (`0032.luau`, 1L), `OldMan.Interact` (`0033.luau`, 1L).
- **Trainer Line-of-Sight (`NPC.trainersCheck`, `0625.luau` L147–267):**
  - Checks all `watchingTrainers`: horizontal distance `< 30` studs, vertical `|ΔY| < 3.5` studs (expanded to `-1 < ΔY < +15` in `Gym2`, `L160–162`), forward cone `< 15°` (`math.deg(acos) < 15`, `L167`), unobstructed raycast from trainer `Head` to player `Head` (unless `IgnoreWalls`, `L169–171`).
  - On sight: disables movement/menu/hoverboard, stacks random Eyes-Meet music from custom **`eyesMeetPool = {103784173296472, 87225981175028, 78277756256971}`** (`L87, L175`), pops `'!'` billboard above trainer (`L188–202`), waves (unless Eclipse Grunt), walks within 4 studs (`10s` timeout unless `DontWalk`), turns player to face trainer, says `IntroPhrase`, launches `Battle:doTrainerBattle`.
- **Rigging, Movement & Partner Following (`0625.luau` L270–598):**
  - `NPC:Rig` (`L283–347`) builds R6 `Motor6D` joints + `BodyPosition` (`MaxForce = 2e4`) + `BodyGyro` (`inf, 9e3, inf`).
  - `Animate` loads `NPCIdle`/`NPCWalk`, `WalkTo` moves via `Humanoid:MoveTo` + `BodyPosition`, `Look`/`LookAt` tweens `BodyGyro`, `StartFollowingPlayer` (`L519–594`) teleports if `>15` studs, computes `PathfindingService:ComputeSmoothPathAsync` at WalkSpeed `26` if `>9` studs, or walks directly if `>4.5` studs.

### 5.2 Click/Hover Targeting & Dialogue Engine (`ServerStorage.Plugins.NPCChat`, `0620.luau`, 583L) [`VERIFIED`]
- **Hover Cursor Icons & Interaction Distances (`0620.luau` L14–22, L57–187):**
  - Raycasts mouse/touch target; displays icon near mouse: `chatIcon` (`280707363`), `pcIcon` (`297224196`), `interactIcon` (`316539069`), `playerIcon` (Battle `313817596` / Trade `314439179`).
  - Max interaction distances: standard NPC `6.5` studs, inanimate default `8.5` studs (`Snorlax = 17`, `rockClimb = 9` XZ), `Water` (`< 8.5` XZ & `-8 < ΔY < -2.9`), PvP/Trade Player `10` studs.
- **Dialogue Formatting (`NPCChat:say`, `:choose`, `0620.luau` L256–545):**
  - Uses custom Avenir bitmap font (`Utilities.Write`) scrolling at `70` height-units/sec; supports `[y/n]` Yes/No confirmation returning boolean, `[ma]` manual-advance flag (advanced via `:manualAdvance()`), speech-bubble pointer arrow (`280222900`), Gamepad `ButtonA`/`ButtonX` + click/tap advance, `silentInteract` map, and dynamic choice lists (`:choose(...)`).

### 5.3 World Interactables Catalog (`Plugins.NPCChat.InanimateInteract`, `0621.luau`, 1,475L + `Chunk:hookupItem`) [`VERIFIED`]
Overworld `#Item` Pokéballs (`Chunk:hookupItem`, `0649.luau` L712–774) support visible and invisible hidden items (`part.Transparency == 1` revealed on click/touch), validate via `PDS.obtainItem(ItemId)` (`0061.luau` L1370–1388), emit 12 sparkle particles (`286854973`), swing `Hinge` `-90°`, and play `288899943`.

**All 43 `InanimateInteract` Handlers (`0621.luau`: 41 Active + 2 Commented-Out):**

| # | Status | Lines | Interactable Key | PDS / Event / Mechanic Summary |
|---:|:---:|---|---|---|
| 1 | `ACT` | L8–86 | `hackableShrubbery` | **HM01 Cut** (`PDS.getCutter`, req Badge 1); slices bush with slash VFX + SFX `316598829` (commented-out Christmas tree hook `L61–71`) |
| 2 | `ACT` | L87–123 | `durantHill` | **Dig** (`PDS.getDigger`); 30% chance to trigger `Anthill` Durant wild battle (`Safari` scene) |
| 3 | `ACT` | L124–182 | `spiritombWell` | `chunk10` Odd Keystone (`PDS.hasOKS`) -> triggers `Well` Spiritomb wild encounter |
| 4–5 | `ACT` | L183–337 | `headbuttablePalmTree`, `headbuttablePineTree` | **Headbutt** (`PDS.getHeadbutter`); shakes tree with SFX `330262909`, 50% chance for `PalmTree`/`PineTree` wild battle |
| 6 | `ACT` | L338–341 | `Water` | Delegates to `_p.Fishing:OnWaterClicked(pos)` |
| 7–8 | `ACT` | L342–548 | `SpookyBook`, `SpookyBookButton` | Haunted Mansion secret wardrobe: spawns vacuum vortex (`360064127`, `360068426`) sucking player into `HMBadBedroom` |
| 9–15 | `ACT` | L549–612 | `HauntedJukebox`, `HauntedComputer`, `HauntedToaster`, `HauntedTelevision`, `HauntedHairDryer`, `HauntedBabyMonitor`, `HauntedGameBoy` | Dispatches to `Events.onHaunted*Clicked` (7-stage Haunted Mansion Rotom quest -> `RotomGBC` minigame -> wild Rotom) |
| 16 | `ACT` | L613–621 | `JirachiMonument` | Reads monument riddle hint for Aqua Cave Jirachi wish |
| 17–19 | `ACT` | L622–696 | `Pansage`, `Pansear`, `Panpour` | `chunk14` 1-in-5 elemental monkey wild encounters (`Sage`/`Sear`/`Pour`) |
| 20 | `DIS` | L673–695 | `ManaphyEgg` *(COMMENTED OUT)* | Rosecove Beach Manaphy Egg (`Network:get('GrabManaphyEgg')`, SFX `304774035`; paired with excluded `ServerStorage.Stuff.Exclude.ManaphyEvent` `0455.luau`) |
| 21 | `ACT` | L697–713 | `Drifloon` | `chunk15` Friday windmill wild Drifloon (`Windmill`) |
| 22 | `ACT` | L714–747 | `HoneyTree` | `chunk15` slathers honey (`PDS.slatherHoney`, 1h attract / 24h expire) or battles attracted `Teddiursa`/`Combee` (`HoneyTree`) |
| 23 | `ACT` | L748–767 | `gym4tool` | Collects Gym 4 `Tape`/`Wrench`/`Hammer` (`G4Found*`) |
| 24–25 | `ACT` | L768–870 | `EmptyDumpster`, `FullDumpster` | `chunk19` Tuesday animated lid dumpster -> wild Trubbish (`Dumpster`, `Trash` scene) |
| 26 | `DIS` | L818–869 | `SantaClaus` *(COMMENTED OUT)* | Winter 2016 Santa battle (`num=120`, mus `576461904`, VS `576438342`) |
| 27 | `ACT` | L871–889 | `ShayminEncounter` | `chunk17` Gracidea wild Shaymin (`Grace`) |
| 28 | `ACT` | L890–948 | `mashableMineral` | **Rock Smash** (`PDS.getSmasher`, req Badge 5); swaps rock for shattering `BrokenRock` debris + 1/3 `rockSmashEncounter` (Dwebble/Shuckle; skipped if `KeyRockSmash`) |
| 29–30 | `ACT` | L949–990 | `jewelStand`, `restartPuzzleJ` | Desert Castle Ruins 4-jewel pedestals (`RJP`/`GJP`/`PJP`/`BJP`); `restartPuzzleJ` is a 4-line stub |
| 31 | `ACT` | L991–1031 | `ancientSarcophagus` | `chunk33` sarcophagus opening (`BJO` + `MummyBattleTrigger`) |
| 32 | `ACT` | L1032–1112 | `vicSeal` | `chunk34` Victini chamber seal -> wild Victini (`Victory`) |
| 33 | `ACT` | L1113–1140 | `Snorlax` | `chunk25` plays **Poké Flute** (`PDS.hasFlute`, SFX `610093998`) -> wild Snorlax (`Snore`) |
| 34 | `ACT` | L1141–1157 | `Landorus` | `chunk37` wild Landorus (`Landforce`) |
| 35 | `ACT` | L1158–1167 | `sign` | Reads `SignText` StringValue lines via `NPCChat` |
| 36 | `ACT` | L1168–1220 | `motorized` | Rotom forme-change appliances (`fan`/`frost`/`heat`/`mow`/`wash` via `PDS.motorize`, `0061.luau` L3533–3608) |
| 37 | `ACT` | L1221–1320 | `rockClimb` | **HM08 Rock Climb** (`PDS.getClimber`, req Badge 6); detects `Weld`/`Studs` faces, climbs cliff at 22 studs/s with dust particles |
| 38 | `ACT` | L1321–1339 | `heatran` | `chunk40` wild Heatran (`Heat`) |
| 39 | `ACT` | L1340–1364 | `jDoor` | `chunk38` Unown `O-P-E-N` Jewel Door (`OpenJDoor` -> opens `CaveDoor:chunk41`) |
| 40 | `ACT` | L1365–1378 | `diancie` | `chunk41` wild Diancie (`Jewel`) |
| 41 | `ACT` | L1379–1386 | `rDoor` | Unfinished Regigigas/Regi chamber hint door |
| 42 | `ACT` | L1387–1400 | `cresselia` | `chunk54` wild Cresselia (`Pysc`) |
| 43 | `ACT` | L1401–1475 | `ReleaseMew` | **Custom `chunk57` Secret Lab Mew Release (`Mew`):** Tweens glass pod & flies Mew away to unlock roaming Mew (**BUG** `L1407/1420`: `Vector3.new(model.Main.Position)` passes a `Vector3` to `Vector3.new()` evaluating to `(0,0,0)`, and neon `ball` is never `:Destroy()`ed!) |

---

## 6. Player Movement, Vehicles, Weather, Audio & VFX (`RunningShoes`, `Hoverboard`, `Rain`, `Particles`, `MusicManager`, `Animation`, `NoJump/Reset`, `AnimationOverload`)

### 6.1 Movement & Vehicle Systems (`VERIFIED`)
1. **`ServerStorage.Plugins.RunningShoes` (`0632.luau`, 177L):**
   - Speeds: **Walk = `16` studs/s**, **Run = `26` studs/s** (`L13–14`).
   - Composable `speedMultipliers` dictionary (`setSpeedMultiplier(tag, mult)` `L79–87`; e.g., `chunk24` deep sand `'Sand' = 0.5`).
   - Controls: Desktop `LeftShift` (rebindable via `hotkey`, optional `toggleMode`), Gamepad `ButtonB`, Touch HUD button cycling `caButtonState` `1` (Walk) → `2` (Run) → `3` (Hoverboard if `hasHoverboard`, `L106–158`).
   - Plays custom `Run` (`5701227498`) or `R15_Run` (`5454984332`) animation tracks.
2. **`ServerStorage.Plugins.Hoverboard` (`0669.luau`, 320L) + `PlayerData:hover` (`0061.luau` L2207–2322):**
   - Hotkey `R` (requires `completedEvents.hasHoverboard`; blocked if `chunk.indoors or chunk.data.noHover`, `0669.luau` L122).
   - **Physics & Speeds (`0669.luau` L10–25, L141–275):**
     - **Basic Hoverboards (`'Basic '*`):** `MaxSpeed = 36` studs/s; **Deluxe / 50 R$ Hoverboards:** `MaxSpeed = 40` studs/s.
     - Reverse = `15`, Acceleration = `40`, CoastDecel = `0.8`, TurnRate = `4` rad/s, MaxTilt = `45°`.
     - Server spawns `ServerStorage.Models.Hoverboards[currentHoverboard or 'Basic Grey']`, welds `Main` to `HumanoidRootPart` (offset `3.2` R6 or `0.2 + root.Size.Y/2 + HipHeight` R15), grants `SetNetworkOwner(player)` (`0061.luau` L2217–2265).
     - Client drives board via `BodyPosition`, `BodyGyro`, `BodyVelocity`, `BodyAngularVelocity`, dual front/back terrain-slope raycasts, custom hover animations (`h_idle`/`h_mount`/`h_forward`/`h_backward`/`h_left`/`h_right`), and `Follow` camera zoom clamped `7–15` studs.
3. **HM02 Fly (`Plugins.Menu.MovesOutsideBattle` `0644.luau` + `Plugins.Menu.Map` `0643.luau`):** Requires Badge 4 (`badges[4]`) + outdoors + `chunk.data.canFly ~= false`. Swoops `GenericFly` bird model across **14 Roria towns/cities** (`0643.luau` L12–27).
4. **UMV Submarine (`Misc.ToggleSubmarine` `0054.luau` L118–200 + `onBeforeEnter_DomeLab` `0647.luau` L3450–3535):** Hides character parts/hats, welds `UMVModel` with animated propeller & bubbles to `HumanoidRootPart` inside `mining` chunk (`noHover = true`).
5. **Anti-Speedhack & Movement Guards (`StarterPack.NoJump/Reset` `0695.luau`, `AnimationOverload` `0696.luau`):** Blocks jumping/sitting, enforces `MaxSlopeAngle = 75`, kicks if `WalkSpeed > 30` (bypassed by Hoverboard since Hoverboard uses `BodyVelocity` instead of `Humanoid.WalkSpeed`!), renames `Humanoid` to `'PleaseDoNotReset'`.

### 6.2 Weather, Particles, Audio & Custom Animations (`VERIFIED`)
- **Screen-Space Weather (`ServerStorage.Plugins.Rain`, `0664.luau`, 114L):**
  - Renders tiled, scrolling 2D `ImageLabel`s inside a fullscreen `ScreenGui` rotated to `angle`:
    - **Rain:** `rbxassetid://337973384`, tile `900×679`, default `105°` angle × `2` speed, blue tint `Color3.new(0.6, 0.7, 1)` (`L14–16, L82–87`).
    - **Sandstorm:** `rbxassetid://389508322`, tile `300×225` (`L91–94`).
    - **Hail / Snow:** `rbxassetid://389514941`, tile `650×650` (`L96–99`).
- **3D Billboard Particle Engine (`ServerStorage.Plugins.Particles`, `0623.luau`, 223L):**
  - Spawns anchored `Part` + `BillboardGui` + `ImageLabel` sprites integrated on `RenderStepped` with ballistic trajectory `p0 + v*t + 0.5*a*t^2`, `VelocityVariation` cone randomization, `TimedProperty` keyframes, `RotVelocity`, and custom `OnUpdate` callbacks (used for `#Item` sparkles, Cut slashes, Rock Climb dust, etc.).
- **Music Stack Manager (`ServerStorage.Plugins.MusicManager`, `0628.luau`, 141L):**
  - LIFO named stack (`'RegionMusic'`, `'RoomMusic'`, `'BattleMusic'`, `'TeamPreview'`, cutscene names).
  - Constants: `OUTDOOR_DEFAULT_VOLUME = 0.4`, `OUTDOOR_MAX_VOLUME = 0.45` (clamps outdoor tracks!), `INDOOR_VOLUME_MULTIPLIER = 0.55` (applied to `'RoomMusic'`).
  - Methods: `stackMusic(idOrList, name, vol)` (supports looping playlists via `.Ended`), `popMusic(nameOrAll, fadeTime, keepTop)`, `fadeToVolume(slot, targetVol, dur)`, `prepareToStack(fade)`, `returnFromSilence()`.
  - **Key Audio IDs (`VERIFIED`):**
    - Custom Overhaul OSTs: Continue `140125260739338`, Mitis Aerial Intro `136838428842871`, Mitis Town `95978128187018`, Route 1 `103222825251527`, Wild Battle `77899151887217`, Trainer Battle `115099385961739`, Rival Battle `121318954343383`, Eyes-Meet `{103784173296472, 87225981175028, 78277756256971}`.
    - Classic/Reborn Boss & Zone OSTs: PokéCenter `186438148` (blackout uses `288895151`), Gates `534997159`, Gym Leader `494373237`, Cynthia `2049088345`, Roaming/Legendary `608811548`, Eclipse Grunt `317469005`, Eclipse Boss `317470444`, Prof. Zak `506415622`, PvP `317635368`, 2v2 `314907282`, Team Preview `454019829`.
- **Custom Animations (`ServerStorage.src.Assets`, `0474.luau` L13–82):** 43 R6 animation IDs (`IntroSleep`, `NPCIdle/Walk/Wave/Dance1–3/BreakDance`, `NurseBow`, `Run`, `RodIdle/Cast/Reel`, `ThrowBall`, `EatSushi`, `Carry`, `h_idle/mount/forward/backward/left/right`, Absol/Dialga/Palkia/Heatran/Beast Trio) + 12 R15 animation IDs (`R15_IntroSleep/Wake/TossClock`, `R15_Idle/Run/ThrowBall/Sit/Sushi`, `R15_RodIdle/Cast/Reel`, `R15_Carry`).

---

## 7. Security Vulnerabilities, Confirmed Bugs & Complete 63-Script Summary Table

### 7.1 High-Priority Security Exploits & Confirmed Bugs Found in D3 Scope (`VERIFIED`)
1. **[CRITICAL EXPLOIT] Unconditional Infinite Arceus Backdoor (`ServerModules.PlayerEvents`, `0056.luau` L261–274 + `0061.luau` L3613–3720):** `GiveAurSArceus` is a client-callable `function` with zero checks AND is missing from `indexToEvent` (never saves), allowing any client to invoke `PDS:completeEvent('GiveAurSArceus')` once per session infinitely for Lv.100 6×31 IV `cheatSpeed=999` Arceus.
2. **[CRITICAL EXPLOIT] Client-Controlled Lucky Lotto Rewards (`0061.luau` L3235–3467 + `0647.luau` L8234–8331):** `PDS.giveTicketItems(awardlevel)` is public and trusts client-supplied `awardlevel` (1–5) without verifying `buyTicket()` payment, granting infinite free Mega Stones (`mewtwonitex/y`, `diancite`, `latiosite`, `latiasite`, etc.) and Saturday `Master Ball`s (`awardlevel=4`).
3. **[HIGH EXPLOIT] Client-Callable Reward Events (`0056.luau`):** `BeatenOgre` (2 Master Balls despite disabled event), `BeatCyn` (`gyaradosite`), `GivenCubchoo` (Lv.5 Cubchoo), `BeatenAniva` (`soothebell`), `GivenRCoffee`, `GSBallObtained` (`powerweight`), `Eevee2Awarded` (group check only client-side), `BoatIntro` (HM03 Surf), `GetCut` (HM01 Cut — badge check commented out) are all bare `function`s instead of `{manual=true}`.
4. **[HIGH ARCHITECTURAL CONFLICT] `DoorAndCameraController` vs PBB Systems (`0734.luau` L86–153):** Decoupled from `Plugins.Chunk`, `MasterControl`, `MusicManager`, `Hoverboard`, and `Battle`; `RenderStepped` forces `Scriptable` camera while `activeAnchor ~= nil`, conflicting with PBB battles/cutscenes.
5. **[MEDIUM BUGS] Story / World Defects:**
   - `TessAfterGym` missing from `indexToEvent` (`0056.luau` L276 vs `0061.luau` L3613–3720) → cutscene replays every session.
   - `onLoad_chunk43` commented out (`0647.luau` L12375–12700) → Route 14 Jake-Eclipse betrayal arc skipped.
   - `onLoad_chunk52` (`0647.luau` L13402): checks `vPortDecca` instead of `vPortDe`.
   - `onBeforeEnter_ShipTickets` (`0647.luau` L13601, L13646, L13652): typo `ShipTicketss` replays cutscene; lowercase `salesperson:say` + wrong table key `interact[salesperson]` crash/fail.
   - `onLoad_chunk53` (`0647.luau` L13661–13662) + `0105.luau` L1328: Swamp fog reassigns local variables instead of `lighting.FogStart`/`FogEnd`, and `Color3.fromHSV(26,54,40)` is out of `[0,1]` range.
   - `onLoad_chunk55` (`0647.luau` L13815): BoatMan `interact` nested inside `if d and d.viaBoat then`, stranding players who Fly/load into Crescent Town.
   - `onBeforeEnter_SawMill` (`0647.luau` L3089): Defaultio interact overwritten even on defeat.
   - `InanimateInteract.ReleaseMew` (`0621.luau` L1407, L1420): `Vector3.new(model.Main.Position)` evaluates to `(0,0,0)`; neon orb leaks.
   - `AnimationOverload` (`0696.luau` L358): checks `"http://www.roblox.com/asset/?id=180426354"` instead of `"rbxassetid://180426354"`, breaking R6 walk animation speed scaling.
   - `Data.Chunks` (`0105.luau`): `'Ninetails'` (`L1184`), `'Frilish'` (`L1375`), `chunk49`/`chunk50` `OldRodList` 4-arg bug (`L1265–1297`), `chunk57` capital `CanFly = false` inside region (`L1397`).

### 7.2 Complete Per-Script Summary Table (All 63 Assigned D3 Scripts) [`VERIFIED`]

| # | File | Lines | Full Path | Status | Verification | Role & Key Findings |
|---:|---|---:|---|---|---|---|
| 1 | `0030.luau` | 24 | `ReplicatedStorage.Animation` | **ACTIVE** | `VERIFIED` | Singleton bridging `KeyframeReached` callbacks (`BindKeyframeReachedEvent`) between `AnimationOverload` & `WalkEvents` (sand footprints) |
| 2 | `0031.luau` | 1 | `ReplicatedStorage.Models.NPCs.JakeDad.Interact` | **ACTIVE** | `VERIFIED` | Static 2-line NPC dialogue table for Jake's Dad |
| 3 | `0032.luau` | 1 | `ReplicatedStorage.Models.NPCs.OldLady.Interact` | **ACTIVE** | `VERIFIED` | Static 1-line NPC dialogue string for Old Lady |
| 4 | `0033.luau` | 1 | `ReplicatedStorage.Models.NPCs.OldMan.Interact` | **ACTIVE** | `VERIFIED` | Static 3-line NPC dialogue table for Old Man |
| 5 | `0056.luau` | 330 | `ServerScriptService.ServerModules.PlayerEvents` | **ACTIVE** | `VERIFIED` | All **116** server quest/event definitions (21 starters, HMs, rewards, `GiveAurSArceus` exploit, missing `TessAfterGym` save index) |
| 6 | `0619.luau` | 254 | `ServerStorage.Plugins.Fishing` | **ACTIVE** | `VERIFIED` | Old Rod casting, bobber animation, `Suction Cups` 100% vs 80% bite, ~0.75s `'!'` window, chain-fishing walk-break hook (Good/Super Rod disabled) |
| 7 | `0620.luau` | 583 | `ServerStorage.Plugins.NPCChat` | **ACTIVE** | `VERIFIED` | Click/hover cursor targeting, distances (`6.5`/`8.5`/`10`/`17`), Avenir bitmap dialogue renderer, `[y/n]`, `[ma]`, `:choose()` |
| 8 | `0621.luau` | 1475 | `ServerStorage.Plugins.NPCChat.InanimateInteract` | **ACTIVE** | `VERIFIED` | **43** world interactable handlers (**41 active**, **2 commented-out**: `ManaphyEgg`, `SantaClaus`): Cut/Dig/Headbutt/Rock Smash/Rock Climb/Fishing/puzzles/legendaries/`ReleaseMew` |
| 9 | `0622.luau` | 994 | `ServerStorage.Plugins.Intro` | **ACTIVE** | `VERIFIED` | Splash/credits, Hoopa title screen, Continue/New Game flow, custom Mitis aerial tour (`136838428842871`), R6/R15 alarm-clock sequence, Trainer Card naming |
| 10 | `0623.luau` | 223 | `ServerStorage.Plugins.Particles` | **ACTIVE** | `VERIFIED` | 3D `BillboardGui` ballistic particle engine (`InitialPosition + v*t + 0.5*a*t^2`, `TimedProperty`, `RotVelocity`) |
| 11 | `0625.luau` | 600 | `ServerStorage.Plugins.NPC` | **ACTIVE** | `VERIFIED` | NPC rigging/animation/pathfinding/following + Trainer line-of-sight (`30` studs, `15°` cone, custom `eyesMeetPool` OSTs) |
| 12 | `0626.luau` | 412 | `ServerStorage.Plugins.Region` | **ACTIVE** | `VERIFIED` | AxisAngle Rotated Region3 math library used for chunk region detection (`CastPoint`, `FromPart`, `BoxCollision`) |
| 13 | `0628.luau` | 141 | `ServerStorage.Plugins.MusicManager` | **ACTIVE** | `VERIFIED` | Named LIFO music stack (`OUTDOOR_MAX_VOLUME=0.45`, `INDOOR_VOLUME_MULTIPLIER=0.55`), playlist looping & crossfades |
| 14 | `0632.luau` | 177 | `ServerStorage.Plugins.RunningShoes` | **ACTIVE** | `VERIFIED` | Walk (`16`) / Run (`26`) studs/s, composable `speedMultipliers`, `LeftShift`/`ButtonB`/Touch 3-state cycle (Walk→Run→Hover), R6/R15 run tracks |
| 15 | `0647.luau` | 14320 | `ServerStorage.Plugins.Events` | **ACTIVE** | `VERIFIED` | Entire client story/cutscene/shop/gym/legendary engine: **3** top-level listeners (`PickUpManaphyEgg.PlaySound`, `eggFound`, `SkipToBridge`) + **150** handlers (**146 active**, **4 commented-out**) |
| 16 | `0648.luau` | 215 | `ServerStorage.Plugins.WalkEvents` | **ACTIVE** | `VERIFIED` | `Heartbeat` step loop: trainer check, 2-stud grass raycast, 12% default wild enc, 8-step grace, Repel countdown, 512-grass-step egg cycle, sand footprints |
| 17 | `0649.luau` | 866 | `ServerStorage.Plugins.Chunk` | **ACTIVE** | `VERIFIED` | Dynamic chunk/room manager: `indoorCamFunc` (40° pitch, 18 studs), `setDay`, 0.5s region polling + signboards, sub-room +100Y stacking, Doors, `CaveDoor:*`, `#Item` |
| 18 | `0650.luau` | 135 | `ServerStorage.Plugins.Chunk.Door` | **ACTIVE** | `VERIFIED` | 4 door animation controllers: Hinged (±80° + double `SubDoor`), Directional Slide (`0.9*Size`), PokéCenter 2-stage slide, Curtain `drape` |
| 19 | `0651.luau` | 118 | `ServerStorage.Plugins.Chunk.Room` | **ACTIVE** | `VERIFIED` | Interior room wrapper: `999×1×999` `BlackPlate`, `indoorCamMinX/MaxX` (±10), hooks `InsideDoor`/`SubRoom`/`#Item`/NPCs/`CaveDoor:*` |
| 20 | `0664.luau` | 114 | `ServerStorage.Plugins.Rain` | **ACTIVE** | `VERIFIED` | Screen-space tiled 2D weather overlay: Rain (`337973384`), Sandstorm (`389508322`), Hail (`389514941`) |
| 21 | `0669.luau` | 320 | `ServerStorage.Plugins.Hoverboard` | **ACTIVE** | `VERIFIED` | `R`-key hoverboard physics (`BodyPosition`/`Gyro`/`Velocity`/`AngularVelocity`), Basic `36` / Deluxe `40` studs/s, slope raycasts, `Follow` cam (7–15 studs) |
| 22 | `0694.luau` | 18 | `StarterGui.WalkThroughPlayers` | **ACTIVE** | `VERIFIED` | Redundant No-Collide #1: `RunService.Stepped` sets `CanCollide=false` on all other players (R6 & R15) |
| 23 | `0695.luau` | 37 | `StarterPack.NoJump/Reset` | **ACTIVE** | `VERIFIED` | `MaxSlopeAngle=75`, disables jump/sit/auto-jump, kicks if `WalkSpeed > 30` (PBB dev UserId whitelist) |
| 24 | `0696.luau` | 553 | `StarterPack.AnimationOverload` | **ACTIVE** | `VERIFIED` | Renames Humanoid `'PleaseDoNotReset'`, R6 custom animator + `Animation` keyframe bridge (exits early on R15; `L358` walk speed URL bug) |
| 25 | `0697.luau` | 1 | `StarterPlayer.StarterCharacterScripts.Health` | **ACTIVE** | `VERIFIED` | Empty override suppressing Roblox default character health regeneration |
| 26 | `0698.luau` | 227 | `StarterPlayer.StarterPlayerScripts.CameraScript` | **DISABLED (Legacy)** | `INFERRED` | Legacy 2014–2016 Roblox CameraScript (`Invisicam` commented out; Studio `.Disabled` not in `.luau`, superseded by `PlayerModule` per `0725.luau` L1) |
| 27 | `0699.luau` | 1433 | `...CameraScript.ClickToMove` | **DISABLED (Legacy)** | `INFERRED` | Legacy Roblox ClickToMove submodule under `CameraScript` |
| 28 | `0700.luau` | 205 | `...CameraScript.PopperCam` | **DISABLED (Legacy)** | `PARTIALLY VERIFIED` | Legacy PopperCam with **VERIFIED** PBB custom `isTree` occlusion bypass (`L48–50,62`, `UnionOperation` Grass `17.914×15.394×17.914`) |
| 29 | `0701.luau` | 760 | `...CameraScript.RootCamera` | **DISABLED (Legacy)** | `PARTIALLY VERIFIED` | Legacy RootCamera with **VERIFIED** PBB default zoom `12.5` & `GetCameraActualZoom()` (`L138, 709`) |
| 30 | `0702.luau` | 64 | `...RootCamera.AttachCamera` | **DISABLED (Legacy)** | `INFERRED` | Legacy Roblox AttachCamera mode |
| 31 | `0703.luau` | 163 | `...RootCamera.ClassicCamera` | **DISABLED (Legacy)** | `INFERRED` | Legacy Roblox ClassicCamera mode |
| 32 | `0704.luau` | 38 | `...RootCamera.FixedCamera` | **DISABLED (Legacy)** | `INFERRED` | Legacy Roblox FixedCamera mode |
| 33 | `0705.luau` | 159 | `...RootCamera.FollowCamera` | **DISABLED (Legacy)** | `INFERRED` | Legacy Roblox FollowCamera mode |
| 34 | `0706.luau` | 14 | `...RootCamera.ScriptableCamera` | **DISABLED (Legacy)** | `INFERRED` | Legacy Roblox ScriptableCamera mode |
| 35 | `0707.luau` | 40 | `...RootCamera.TrackCamera` | **DISABLED (Legacy)** | `INFERRED` | Legacy Roblox TrackCamera mode |
| 36 | `0708.luau` | 60 | `...RootCamera.WatchCamera` | **DISABLED (Legacy)** | `INFERRED` | Legacy Roblox WatchCamera mode |
| 37 | `0709.luau` | 207 | `...CameraScript.ShiftLockController` | **DISABLED (Legacy)** | `INFERRED` | Legacy Roblox MouseLock/ShiftLock controller |
| 38 | `0710.luau` | 187 | `...CameraScript.TransparencyController` | **DISABLED (Legacy)** | `INFERRED` | Legacy Roblox first-person character transparency controller |
| 39 | `0711.luau` | 88 | `StarterPlayerScripts.DisableCharacterCollision` | **ACTIVE (Redundant)** | `VERIFIED` | Redundant No-Collide #2: Osyris/tbradm 2015 hack setting other players' `RigType=R6` + `'BREAK'` rename |
| 40 | `0712.luau` | 7 | `StarterPlayerScripts.Lunch` | **ACTIVE** | `VERIFIED` | PBB client bootstrapper: invokes `Remote.Launch`, requires `Driver`, self-destructs |
| 41 | `0713.luau` | 37 | `StarterPlayerScripts.R15 NoCollide` | **ACTIVE (Redundant)** | `VERIFIED` | Redundant No-Collide #3: duplicate hack setting other players' `RigType=R6` + `'Break'` rename |
| 42 | `0714.luau` | 3 | `StarterPlayerScripts.HD Icon Remover` | **ACTIVE** | `VERIFIED` | Calls `HDAdminSetup` API `SetTopbarEnabled(false)` to hide HD Admin topbar button |
| 43 | `0715.luau` | 8 | `StarterPlayerScripts.[READ ME, OPEN ME] OLDMASTERCONTROL` | **INACTIVE (Archive)** | `VERIFIED` | Empty ModuleScript container archiving legacy 2015 `ControlScript` (README notes obsolete Hoverboard swap) |
| 44 | `0716.luau` | 321 | `...OLDMASTERCONTROL.ControlScript` | **INACTIVE (Archive)** | `VERIFIED` | Archived legacy 2015–2016 Roblox `ControlScript` |
| 45 | `0717.luau` | 236 | `...OLDMASTERCONTROL.ControlScript.MasterControl` | **INACTIVE (Archive)** | `VERIFIED` | Archived legacy PBB `MasterControl` (pre-PlayerModule bridge) |
| 46 | `0718.luau` | 163 | `...OLDMASTERCONTROL...DPad` | **INACTIVE (Archive)** | `VERIFIED` | Archived legacy DPad input (byte-identical to `0727.luau`) |
| 47 | `0719.luau` | 163 | `...OLDMASTERCONTROL...Gamepad` | **INACTIVE (Archive)** | `VERIFIED` | Archived legacy Gamepad input (byte-identical to `0728.luau`) |
| 48 | `0720.luau` | 220 | `...OLDMASTERCONTROL...KeyboardMovement` | **INACTIVE (Archive)** | `VERIFIED` | Archived legacy KeyboardMovement with PBB `IsIndoors` arrow strafing (byte-identical to `0729.luau`) |
| 49 | `0721.luau` | 217 | `...OLDMASTERCONTROL...Thumbpad` | **INACTIVE (Archive)** | `VERIFIED` | Archived legacy Thumbpad input (byte-identical to `0730.luau`) |
| 50 | `0722.luau` | 167 | `...OLDMASTERCONTROL...Thumbstick` | **INACTIVE (Archive)** | `VERIFIED` | Archived legacy Thumbstick input (byte-identical to `0731.luau`) |
| 51 | `0723.luau` | 82 | `...OLDMASTERCONTROL...TouchJump` | **INACTIVE (Archive)** | `VERIFIED` | Archived legacy TouchJump input (byte-identical to `0732.luau`) |
| 52 | `0724.luau` | 139 | `...OLDMASTERCONTROL...VehicleController` | **INACTIVE (Archive)** | `VERIFIED` | Archived legacy VehicleController (byte-identical to `0733.luau`) |
| 53 | `0725.luau` | 7 | `StarterPlayerScripts.ControlScript` | **ACTIVE** | `VERIFIED` | Modern 6-line wrapper initializing `MasterControl` while deferring core input/camera to Roblox `PlayerModule` |
| 54 | `0726.luau` | 258 | `StarterPlayerScripts.ControlScript.MasterControl` | **ACTIVE** | `VERIFIED` | Modernized PBB `MasterControl` bridging `PlayerModule:GetControls()`, custom Hoverboard `moveFunc`, R15 `JumpHeight`, `WalkTo`/`LookAt`/`SetWalkEnabled` |
| 55 | `0727.luau` | 163 | `...ControlScript.MasterControl.DPad` | **DEAD (Unrequired)** | `VERIFIED` | Unrequired legacy clone (SHA-256 identical to `0718.luau`) |
| 56 | `0728.luau` | 163 | `...ControlScript.MasterControl.Gamepad` | **DEAD (Unrequired)** | `VERIFIED` | Unrequired legacy clone (SHA-256 identical to `0719.luau`) |
| 57 | `0729.luau` | 220 | `...ControlScript.MasterControl.KeyboardMovement` | **DEAD (Unrequired)** | `VERIFIED` | Unrequired legacy clone (SHA-256 identical to `0720.luau`; indoor arrow strafing dead) |
| 58 | `0730.luau` | 217 | `...ControlScript.MasterControl.Thumbpad` | **DEAD (Unrequired)** | `VERIFIED` | Unrequired legacy clone (SHA-256 identical to `0721.luau`) |
| 59 | `0731.luau` | 167 | `...ControlScript.MasterControl.Thumbstick` | **DEAD (Unrequired)** | `VERIFIED` | Unrequired legacy clone (SHA-256 identical to `0722.luau`) |
| 60 | `0732.luau` | 82 | `...ControlScript.MasterControl.TouchJump` | **DEAD (Unrequired)** | `VERIFIED` | Unrequired legacy clone (SHA-256 identical to `0723.luau`) |
| 61 | `0733.luau` | 139 | `...ControlScript.MasterControl.VehicleController` | **DEAD (Unrequired)** | `VERIFIED` | Unrequired legacy clone (SHA-256 identical to `0724.luau`) |
| 62 | `0734.luau` | 158 | `StarterPlayerScripts.DoorAndCameraController` | **ACTIVE (Custom Overhaul)** | `VERIFIED` | Custom Mitis/Route 1 SkyPod door/stair fade-teleporter (`MitisDoorFadeGui`) & clamped `PBB_IndoorCamAnchor` cutaway camera; **decoupled from PBB Chunk/Battle/Music systems** |
| 63 | `0735.luau` | 42 | `StarterPlayerScripts.AmbientWorldMotion` | **ACTIVE (Custom Overhaul)** | `VERIFIED` | Custom Mitis/Route 1 `RenderStepped` animator for `SM_Windmill_Blades` (18°/s), `SM_Fountain_Water`, and `SM_River_Water_Tile` |
