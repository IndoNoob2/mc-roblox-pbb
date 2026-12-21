# MAP-TO-GAMEPLAY DEPENDENCY REPORT (PHASE 9)

> **Verification Status:** `VERIFIED` — Cross-referenced `ServerStorage.Data.Chunks` (71 chunk definitions, 64 EncounterLists), `470` `.Interact` NPC scripts across `63` zones, `51` `ObtainableItems`, `217` `Trainers`, and Mitis SkyPod trigger attributes.

## 1. Map-Dependent Gameplay Triggers

| Trigger Type | Mechanism in Roblox | Evidence Source | Map Coupling Severity |
|---|---|---|---|
| **Wild Encounters (Grass / Water / Cave / Trees)** | Stepping in named `Region` / `Grass` / `Water` / `Cave` parts triggers `Plugins.WalkEvents` -> `Data.Chunks` `EncounterList` lookup (`Grass`: 42 lists, `OldRod`: 13, `MiscEncounter`: 2, `PalmTree`: 1, `PineTree`: 1, plus `GoodRod`/`SuperRod`/`Surf`/`roamingEncounter`) | `ServerStorage.Data.Chunks`, `Plugins.WalkEvents`, `Plugins.Region` | **CRITICAL** — Requires region/biome/block-type zone mapping in Bedrock |
| **Door & Room Transitions (PBB Chunks)** | Named door models + `Room` models in `ServerStorage.Indoors` loaded/unloaded dynamically by `Plugins.Chunk.Door` & `Chunk.Room` | `Plugins.Chunk`, `Chunk.Door`, `Chunk.Room` | **HIGH** — Maps to Bedrock dimension/coordinate teleports |
| **Mitis SkyPod Door & Camera System (Custom v12.11)** | `Part` triggers with Attributes (`TriggerKind="Door"/"Stairs"/"ZoneMarker"`, `TargetPodName`, `IsIndoor`, `PBB_IndoorCamAnchor`) handled by `DoorAndCameraController` | `Workspace.World_Mitis_Route1.06_Exterior_Triggers`, `World_Interiors_SkyPods` | **HIGH** — Parallel door system that must be unified with PBB doors when porting |
| **Chunk Streaming & Region Gates** | Moving across chunk boundary parts loads adjacent chunks (`DataService:getChunk`) and gates locked areas behind story `completedEvents` / Gym Badges / HM moves | `Plugins.Chunk`, `DataService`, `Plugins.Events` | **CRITICAL** — Story progression & soft-lock prevention depend on gates |
| **NPCs, Trainers & Line-of-Sight Battles** | `Humanoid` models inside `MapChunks.*`/`Indoors.*` with `.Interact` ModuleScripts (`470` across `63` zones) and Trainer battle IDs (`217` trainers in `Data.Trainers`) | `Plugins.NPC`, `Plugins.NPCChat`, `Data.Trainers` | **CRITICAL** — Core RPG loop (battles, shops, healing, quests, tutors) |
| **Overworld Pickup Pokéballs** | `51` indexed `ObtainableItems` placed as physical Pokéball models in chunks, saved by bit-index (`#1`..`#51`) | `ServerStorage.Data.ObtainableItems`, `InanimateInteract` | **MEDIUM** — Preserve exact 1..51 bit IDs for save parity |
| **Gym Puzzles & Special World Mechanics** | Physical puzzle geometries inside `gym3`, `gym5`, `gym6`, `gym8a..k`, `chunk52`, `PuzzleJ`, `SubContexts.Resort.WorldModel.Hatch` | `RuntimeModules.Gym3Puzzle/Gym5/Gym6/PuzzleJ`, `MapChunks` | **HIGH** — Custom puzzle geometry tightly coupled to Roblox CFrames/parts |
| **Weather, Lighting & Music Zones** | Per-chunk `Music` (56 tracks), `Raining`, `IsDark` (Flash/cave darkness), `NoFly`, `BlackOutTo` return coordinates | `ServerStorage.Data.Chunks`, `Plugins.Rain`, `Plugins.MusicManager` | **MEDIUM** — Cleanly mappable to Bedrock biome/zone state |
| **Fishing & Surf Spots** | Water parts / shoreline raycasts checked by `Plugins.Fishing` & `MovesOutsideBattle` | `Plugins.Fishing`, `Data.Chunks` | **MEDIUM** — Mappable to water block proximity in Bedrock |
| **Location-Based Evolutions** | `Data.Evolution` `location_id` column (e.g., Moss Rock / Ice Rock / Magnetic Field chunks) | `ServerStorage.Data.Evolution`, `ServerPokemon` | **MEDIUM** — Requires zone ID mapping |

## 2. All 71 Configured Chunks in `ServerStorage.Data.Chunks`

`chunk1`, `chunk2`, `chunk3`, `chunk4`, `chunk5`, `chunk6`, `chunk7`, `chunk8`, `chunk9`, `chunk10`, `chunk11`, `chunk12`, `chunk13`, `chunk14`, `chunk15`, `chunk16`, `chunk17`, `chunk18`, `chunk19`, `chunk20`, `chunk21`, `chunk22`, `chunk23`, `chunk24`, `chunk25`, `chunk26`, `chunk27`, `chunk28`, `chunk29`, `chunk30`, `chunk31`, `chunk32`, `chunk33`, `chunk34`, `gym5`, `chunk35`, `chunk36`, `chunk37`, `chunk38`, `chunk39`, `gym6`, `chunk40`, `chunk41`, `chunk42`, `chunk43`, `chunk44`, `chunk47`, `chunk48`, `chunk49`, `chunk50`, `chunk51`, `chunk52`, `chunk53`, `chunk54`, `chunk55`, `gym8a`, `gym8b`, `gym8c`, `gym8d`, `gym8e`, `gym8f`, `gym8g`, `gym8h`, `gym8i`, `gym8j`, `gym8k`, `chunk57`, `mining`, `colosseum`, `resort`, `roamingEncounter`

## 3. Zones Containing Physical `.Interact` NPC Scripts (63 Zones, 470 Scripts)

| Zone Container | `.Interact` Count | Sample NPCs |
|---|---:|---|
| `ServerStorage.MapChunks.Mobile` | 94 | `yoitsryan`, `selfietime`, `toughgym`, `snorlaxjammies`, `mustbeonbreak`, `chunkychunk` (+88 more) |
| `ServerStorage.Indoors.world` | 32 | `info`, `dude`, `info`, `harry`, `info`, `kunstrukchin` (+26 more) |
| `ServerStorage.MapChunks.chunk19` | 23 | `EclipseGrunt1`, `allidoiswin`, `arceuslegend`, `arthater`, `brokenow`, `dreamon` (+17 more) |
| `ServerStorage.MapChunks.chunk25` | 19 | `NPC4`, `NPC8`, `NPC16`, `NPC6`, `NPC18`, `NPC15` (+13 more) |
| `ServerStorage.Indoors.chunk20` | 17 | `noguestspls`, `wherethemeat`, `pikapizza`, `elrumorsloco`, `iproposeyoupay`, `restroompls` (+11 more) |
| `ServerStorage.MapChunks.chunk11` | 17 | `tourist`, `scavengarrr`, `swiftswimref`, `welcomeyall`, `windinmyface`, `dudewavesdude` (+11 more) |
| `ServerStorage.MapChunks.chunk20` | 17 | `heftyheftyhefty`, `youcanbattleifyouwannoo`, `sushigross`, `dasacow4shur`, `hipperhipster`, `ilikeballshowboutyou` (+11 more) |
| `ServerStorage.Indoors.chunk19` | 15 | `poorsoul`, `greenthumb`, `indecisive`, `luggagememories`, `casinolover`, `schmancy` (+9 more) |
| `ServerStorage.MapChunks.chunk55` | 13 | `TEBlocker1`, `EclipseGrunt2`, `NPC2`, `NPC1`, `TEBlocker2`, `TEBlocker3` (+7 more) |
| `ServerStorage.MapChunks.chunk21` | 12 | `yoitsryan`, `selfietime`, `toughgym`, `snorlaxjammies`, `mustbeonbreak`, `chunkychunk` (+6 more) |
| `ServerStorage.MapChunks.chunk39` | 12 | `npc10`, `npc1`, `npc3`, `npc12`, `npc5`, `npc4` (+6 more) |
| `ServerStorage.MapChunks.chunk52` | 12 | `NPC2`, `NPC11`, `NPC8`, `NPC1`, `NPC7`, `NPC6` (+6 more) |
| `ServerStorage.Indoors.chunk39` | 11 | `oldman`, `oldlady`, `npc`, `hipsternpc`, `skeptic`, `grassguy` (+5 more) |
| `ServerStorage.MapChunks.chunk22` | 9 | `isthisagoodidea`, `whatawasteofbread`, `studentlearningtypes`, `soyoungsohigh`, `walkindawgz`, `keeponawaitin` (+3 more) |
| `ServerStorage.Indoors.chunk11` | 8 | `docwatcher`, `sandwichmaker`, `battlepier`, `missmysis`, `cranky`, `wife` (+2 more) |
| `ServerStorage.Indoors.chunk2` | 8 | `granddaughter`, `gramps`, `dude`, `thirsty`, `lass`, `richie` (+2 more) |
| `ServerStorage.MapChunks.chunk2` | 7 | `becky`, `britney`, `fancypants`, `rockclimbinfo`, `WorkerBob`, `fancyshorts` (+1 more) |
| `ServerStorage.MapChunks.chunk3` | 7 | `pokemonshelterer`, `laz_e_boy`, `curiouscat`, `soyoungsohigh`, `hater`, `highspirits` (+1 more) |
| `ServerStorage.MapChunks.chunk5` | 7 | `GymClosed`, `natures`, `ConstructionWorker`, `buggersmmmmmm`, `hikefordays`, `shadedude` (+1 more) |
| `ServerStorage._LEGACY_MAP_BACKUP.MapChunks_chunk2` | 7 | `becky`, `britney`, `fancypants`, `rockclimbinfo`, `WorkerBob`, `fancyshorts` (+1 more) |
| `ServerStorage.Indoors.chunk1` | 6 | `Old Lady`, `Old Dude`, `nerd`, `jakeypops`, `shoo gurl`, `i-fedor-ya` |
| `ServerStorage.Indoors.chunk25` | 6 | `NPC26`, `NPC22`, `NPC23`, `NPC24`, `NPC25`, `NPC21` |
| `ServerStorage.MapChunks.chunk14` | 6 | `noway`, `bragging`, `stap`, `pokes`, `talking`, `telling` |
| `ServerStorage.MapChunks.chunk53` | 6 | `NPC1`, `Camper`, `NPC2`, `NPC4`, `NPC5`, `NPC3` |
| `ServerStorage._LEGACY_MAP_BACKUP.Indoors_chunk1` | 6 | `Old Lady`, `Old Dude`, `nerd`, `jakeypops`, `shoo gurl`, `i-fedor-ya` |
| `ServerStorage.Indoors.chunk3` | 5 | `gramaeevee`, `artsyfartsy`, `itsybitsy`, `hinthint`, `naysayer` |
| `ServerStorage.MapChunks.chunk1` | 5 | `nutty`, `purp`, `EclipseGrunt1`, `EclipseGrunt2`, `cmpr` |
| `ServerStorage.MapChunks.chunk15` | 5 | `windinfo`, `generousrepel`, `windmusic`, `explainwindmills`, `adventurer` |
| `ServerStorage.MapChunks.chunk49` | 5 | `stalks`, `noswim`, `houses`, `watering`, `trees` |
| `ServerStorage._LEGACY_MAP_BACKUP.MapChunks_chunk1` | 5 | `nutty`, `purp`, `EclipseGrunt1`, `EclipseGrunt2`, `cmpr` |
| `ServerStorage.Indoors.chunk49` | 4 | `cooking`, `luvmysis`, `pondlover`, `familyman` |
| `ServerStorage.Indoors.chunk5` | 4 | `researchstudent`, `widow`, `HelpfulInfo`, `whatthefanshavetosay` |
| `ServerStorage.Indoors.chunk52` | 4 | `NPC13`, `NPC15`, `NPC14`, `NPC16` |
| `ServerStorage.MapChunks.chunk23` | 4 | `mukfisher`, `observingjohn`, `gonofurther`, `aboutwaste` |
| `ServerStorage.MapChunks.chunk45` | 4 | `EclipseGrunt4`, `EclipseGrunt1`, `EclipseGrunt2`, `EclipseGrunt3` |
| `ServerStorage.Indoors.chunk46` | 3 | `salt`, `richman`, `hiigh` |
| `ServerStorage.MapChunks.chunk12` | 3 | `treehistory`, `loner`, `Worker` |
| `ServerStorage.MapChunks.chunk42` | 3 | `lostnpc`, `ruinhistory`, `stuckwithoutrockclimb` |
| `ServerStorage.MapChunks.chunk46` | 3 | `laz`, `sad`, `EclipseGrunt` |
| `ServerStorage.Indoors.chunk15` | 2 | `caretaker`, `info` |
| `ServerStorage.Indoors.chunk21` | 2 | `Greeter`, `justcheckin` |
| `ServerStorage.Indoors.chunk36` | 2 | `TBD`, `Cassel` |
| `ServerStorage.Indoors.chunk9` | 2 | `1`, `3` |
| `ServerStorage.MapChunks.chunk16` | 2 | `stuckincave`, `carefulyall` |
| `ServerStorage.MapChunks.chunk18` | 2 | `notCutOut`, `taleOfEntei` |
| `ServerStorage.MapChunks.chunk24` | 2 | `thestruggle`, `carefulwhereyouwalk` |
| `ServerStorage.MapChunks.chunk27` | 2 | `NPC1`, `NPC2` |
| `ServerStorage.MapChunks.chunk38` | 2 | `iainafraidanobridge`, `talkboutplantlight` |
| `ServerStorage.MapChunks.chunk50` | 2 | `NPC1`, `NPC2` |
| `ServerStorage.MapChunks.chunk9` | 2 | `supdoge`, `uhimeanerosion` |
| `ServerStorage.MapChunks.gym5` | 2 | `Miner`, `Greeter` |
| `ServerStorage.Indoors.chunk14` | 1 | `unbeliever` |
| `ServerStorage.Indoors.chunk18` | 1 | `info` |
| `ServerStorage.Indoors.chunk24` | 1 | `info` |
| `ServerStorage.Indoors.chunk45` | 1 | `cabinman` |
| `ServerStorage.MapChunks.chunk17` | 1 | `flowersniffer` |
| `ServerStorage.MapChunks.chunk28` | 1 | `Jones` |
| `ServerStorage.MapChunks.chunk57` | 1 | `ScienceDude` |
| `ServerStorage.MapChunks.chunk6` | 1 | `profInfo` |
| `ServerStorage.MapChunks.chunk8` | 1 | `CaveInfo` |
| `ServerStorage.MapChunks.gym6` | 1 | `Clyde` |
| `ServerStorage.MapChunks.gym7` | 1 | `info` |
| `ServerStorage.MapChunks.gym8a` | 1 | `InfoGuide` |