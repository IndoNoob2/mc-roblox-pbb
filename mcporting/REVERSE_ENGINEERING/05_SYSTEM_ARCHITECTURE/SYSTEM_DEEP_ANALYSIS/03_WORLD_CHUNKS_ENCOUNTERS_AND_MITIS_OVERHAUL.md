# SYSTEM DEEP ANALYSIS 03: WORLD, CHUNKS, ENCOUNTERS & MITIS v12.11 OVERHAUL

## A. Purpose
Stream Roria overworld map chunks and interiors on demand, drive wild grass/cave/tree/water encounters, NPCs, weather, music, and movement vehicles — while coexisting with the custom `v12.11` Mitis Town & Route 1 3D rework and SkyPod interior system.

## B. Entry Point
- **PBB Streaming:** `Driver` -> `Plugins.DataManager:loadChunk(chunkId)` (`SCR_0613`) & `Plugins.Chunk` (`SCR_0649`) + `Plugins.WalkEvents:beginLoop()` (`SCR_0648`).
- **Mitis v12.11 Rework:** `StarterPlayerScripts.DoorAndCameraController` (`SCR_0734`) & `AmbientWorldMotion` (`SCR_0735`) start automatically on character join.

## C. Dependencies
`ServerStorage.MapChunks` (73), `ServerStorage.Indoors` (27), `Workspace.World_Mitis_Route1`, `Workspace.World_Interiors_SkyPods`, `ServerModules.DataService`, `Data.Chunks`, `Plugins.{Chunk,Region,WalkEvents,Fishing,NPC,NPCChat,RunningShoes,Hoverboard,Rain,Particles,MusicManager}`, `StarterPlayerScripts.{ControlScript,MasterControl,DoorAndCameraController,AmbientWorldMotion}`, `StarterPack.{NoJump/Reset,AnimationOverload}`.

## D. Data Flow
1. Client requests `DataRequest({'Chunk', chunkId, isMobile})` -> server validates Badge-6 gates (`chunk40/41/44`), injects dynamic spawns (legendaries, elemental monkey), clones chunk into `PlayerGui`, returns chunk data (`Data.Chunks`).
2. Client `Chunk` installs `Door`s, `Room`s, `NPC`s (`.Interact` modules), trainer LOS triggers, obtainable Pokéball items, lighting, `Rain`, and `MusicManager`.
3. `WalkEvents` accumulates 2-stud steps, decrements 8-step grace and Repel, rolls 12% encounters, and fires `PDS:completedEggCycle` every 512 steps.
4. Separately, `DoorAndCameraController` listens to `.Touched` on `06_Exterior_Triggers` and `World_Interiors_SkyPods` parts with custom Attributes (`TriggerKind`, `TargetPodName`, `IsIndoor`, `PBB_IndoorCamAnchor`).

## E. Logic Flow
- **Movement:** Modernized `ControlScript`/`MasterControl` bridges Roblox's built-in `PlayerModule`. `RunningShoes` boosts speed `16 -> 26` studs/s (`RunningShoesGiven`); `Hoverboard` welds board model (`Basic 36` / `Deluxe 40` studs/s); `NoJump/Reset` disables jumping/resetting.
- **Fishing (`Plugins.Fishing`):** Old Rod only (Good/Super Rod & Surf unimplemented); 80% bite (`100%` Suction Cups); chain streak scales shiny denominator down to `102`.
- **Mitis SkyPods (`DoorAndCameraController`):** Fades `MitisDoorFadeGui`, teleports character into floating SkyPod interior, locks camera to `PBB_IndoorCamAnchor` (`ClampX=4, ClampZ=2, FOV=45`) on `BindToRenderStep`.
- **Ambient Motion (`AmbientWorldMotion`):** Rotates `SM_Windmill_Blades` at `18°/s` and animates `SM_Fountain_Water` / `SM_River_Water_Tile`.

## F. State Management
- Client `DataManager.currentChunk` holds active `Chunk` & room stack (`Room` inside `LocalIndoorsOrigin` 5×5 grid `(x*200, 400, y*200)`).
- Server `PlayerData.currentChunk` and `currentObtainableItems` track active chunk and one-time pickup UIDs.
- `DoorAndCameraController` keeps local `activeAnchor` completely isolated from `_p`.

## G. Event Flow
Chunk boundary touch -> `Chunk:load` -> `Events.onLoad_<chunkId>`; Door touch -> `Events.onBeforeEnter_<room>` -> `Room:new`; Grass step -> `BattleFunction('new')`; Water click -> `PDS:getWtrOp` -> `Fishing`; NPC click / trainer LOS -> `NPCChat` / `BattleFunction`.

## H. Validation
- Server enforces Badge 6 on legendary chunks (`chunk40/41/44`), one-time pickup UIDs (`obtainItem`), and egg-cycle timing (`30s/20s/15s`).
- **Confirmed Architectural Conflict & Bugs:** `DoorAndCameraController` is decoupled from PBB's `Battle`, `MasterControl`, `Hoverboard`, and `MusicManager`, causing a `RenderStepped` camera fight if a battle/cutscene fires indoors; 3 redundant player no-collide scripts (`WalkThroughPlayers`, `DisableCharacterCollision`, `R15 NoCollide`); `Data.Chunks` typos (`Ninetails`, `Frilish`, 4-arg `OldRodList` on `chunk49/50`, `CanFly` on `chunk57`); `AnimationOverload:L358` broken legacy URL.

## I. Failure Handling
- `DataManager` retries chunk clones and server cleans up orphaned `PlayerGui` clones after 30s TTL.
- Unstuck option (`Menu.Options`) recovers trapped players (180s cooldown); `PlayerData:loadEtc` catches `gym5` Y<80 fall-through and `mining` spawn recovery.

## J. Persistence
Current chunk ID, indoor room stack, relative CFrame, repel steps, and `obtainedItems` bitfield persist in `PlayerDataV1` (`mainData` Sec 1, 3, 4).

## K. Output
Streamed 3D environments, encounter triggers, audio ambience, weather VFX, and room transitions.

## L. Related Systems
`BattleEngine`, `PlayerEvents`, `Plugins.Events`, `Plugins.Menu` (Map/Fly, Bag/Repel), `DataService`.
