# PROJECT HIERARCHY (PHASE 1)

> **Coverage:** 100.00% of all 21 inspected DataModel services (259,214 descendants + 21 roots = 259,235/259,235 nodes).  
> Structural nodes (Services, Folders, Models, Scripts, Remotes, GUIs, ValueObjects, SpawnLocations, Configurations, Sounds, ClickDetectors, Seats, Lighting Effects) are shown explicitly; leaf primitive geometry inside Models/MapChunks is summarized by class count (full per-instance listing is in `PROJECT_OBJECT_INVENTORY.csv`).

```text
DataModel (Place1 / Pengujian Beta — placeId: 96084932696793)
├── Workspace (Workspace, desc=3996, scripts=26)
│   ├── Terrain (Terrain)
│   ├── Camera (Camera)
│   ├── UnionMeshPreload (Model, desc=37)
│   │   ├── Bite (UnionOperation)
│   │   ├── SlashEffect (UnionOperation)
│   │   ├── Flying (Model, desc=5)
│   │   │   ├── Union (UnionOperation)
│   │   │   ├── Union (UnionOperation)
│   │   │   ├── Union (UnionOperation)
│   │   │   ├── Union (UnionOperation)
│   │   │   └── Union (UnionOperation)
│   │   ├── WildBattle (Model, desc=13)
│   │   │   └── [13 leaf primitives: 13 UnionOperation]
│   │   └── MegaPreload (Model, desc=14)
│   │       ├── Egg (Model, desc=11)
│   │       │   ├── Union (UnionOperation)
│   │       │   ├── Union (UnionOperation)
│   │       │   ├── Union (UnionOperation)
│   │       │   ├── Union (UnionOperation)
│   │       │   ├── Union (UnionOperation)
│   │       │   ├── Union (UnionOperation)
│   │       │   ├── Union (UnionOperation)
│   │       │   ├── Union (UnionOperation)
│   │       │   ├── Union (UnionOperation)
│   │       │   ├── Union (UnionOperation)
│   │       │   └── Union (UnionOperation)
│   │       └── EnergyPart (Part, desc=1)
│   │           └── Mesh (SpecialMesh)
│   ├── SpawnBox (Model, desc=21)
│   │   ├── SpawnLocation (SpawnLocation)
│   │   ├── SpawnLocation (SpawnLocation)
│   │   ├── SpawnLocation (SpawnLocation)
│   │   ├── SpawnLocation (SpawnLocation)
│   │   ├── SpawnLocation (SpawnLocation)
│   │   ├── SpawnLocation (SpawnLocation)
│   │   ├── SpawnLocation (SpawnLocation)
│   │   ├── SpawnLocation (SpawnLocation)
│   │   ├── SpawnLocation (SpawnLocation)
│   │   ├── SpawnLocation (SpawnLocation)
│   │   ├── SpawnLocation (SpawnLocation)
│   │   ├── SpawnLocation (SpawnLocation)
│   │   ├── SpawnLocation (SpawnLocation)
│   │   ├── SpawnLocation (SpawnLocation)
│   │   ├── SpawnLocation (SpawnLocation)
│   │   ├── SpawnLocation (SpawnLocation)
│   │   └── [5 leaf primitives: 5 Part]
│   ├── AdminPanel (Script, desc=136)
│   │   ├── AdminModule (ModuleScript)
│   │   ├── Admins (Folder, desc=1)
│   │   │   └── Admin (StringValue)
│   │   ├── Configuration (Configuration, desc=1)
│   │   │   └── AdminsCanBanAdmins (BoolValue)
│   │   ├── DatastoreModule (ModuleScript)
│   │   └── AdminPanel (ScreenGui, desc=129, scripts=14)
│   │       ├── AdminPanel (ImageLabel, desc=122, scripts=12)
│   │       │   ├── DropShadow (ImageLabel)
│   │       │   ├── BanMenu (Frame, desc=22, scripts=1)
│   │       │   │   ├── Ban (ImageLabel, desc=3, scripts=1)
│   │       │   │   │   ├── BanPlayer (TextButton, desc=1, scripts=1)
│   │       │   │   │   │   └── FireEvent (LocalScript)
│   │       │   │   │   └── DropShadow (ImageLabel)
│   │       │   │   ├── Title (TextLabel)
│   │       │   │   ├── BanPlayer (ImageLabel, desc=6)
│   │       │   │   │   ├── DropShadow (ImageLabel)
│   │       │   │   │   ├── PlayerName (TextBox, desc=1)
│   │       │   │   │   │   └── [1 geometry/asset children: 1 ImageLabel]
│   │       │   │   │   ├── PlayerNameTitle (TextLabel)
│   │       │   │   │   └── Reason (TextBox, desc=1)
│   │       │   │   │       └── [1 geometry/asset children: 1 ImageLabel]
│   │       │   │   ├── ServerbanLabel (TextLabel)
│   │       │   │   ├── GamebanLabel (TextLabel)
│   │       │   │   ├── BackButton (TextButton)
│   │       │   │   ├── ServerbanValue (BoolValue)
│   │       │   │   └── Switcher (Folder, desc=5)
│   │       │   │       ├── Gameban (TextButton, desc=1)
│   │       │   │       │   └── [1 geometry/asset children: 1 BoolValue]
│   │       │   │       ├── Serverban (TextButton, desc=1)
│   │       │   │       │   └── [1 geometry/asset children: 1 BoolValue]
│   │       │   │       └── Ergebnis (ObjectValue)
│   │       │   ├── UnbanMenu (Frame, desc=11, scripts=1)
│   │       │   │   ├── Unban (ImageLabel, desc=3, scripts=1)
│   │       │   │   │   ├── Unban (TextButton, desc=1, scripts=1)
│   │       │   │   │   │   └── LocalScript (LocalScript)
│   │       │   │   │   └── DropShadow (ImageLabel)
│   │       │   │   ├── Title (TextLabel)
│   │       │   │   ├── UnbanPlayer (ImageLabel, desc=4)
│   │       │   │   │   ├── DropShadow (ImageLabel)
│   │       │   │   │   ├── PlayerName (TextBox, desc=1)
│   │       │   │   │   │   └── [1 geometry/asset children: 1 ImageLabel]
│   │       │   │   │   └── PlayerNameTitle (TextLabel)
│   │       │   │   └── BackButton (TextButton)
│   │       │   ├── BackButton (LocalScript)
│   │       │   ├── KickMenu (Frame, desc=13, scripts=1)
│   │       │   │   ├── Kick (ImageLabel, desc=3, scripts=1)
│   │       │   │   │   ├── KickPlayer (TextButton, desc=1, scripts=1)
│   │       │   │   │   │   └── FireEvent (LocalScript)
│   │       │   │   │   └── DropShadow (ImageLabel)
│   │       │   │   ├── Title (TextLabel)
│   │       │   │   ├── KickPlayer (ImageLabel, desc=6)
│   │       │   │   │   ├── DropShadow (ImageLabel)
│   │       │   │   │   ├── PlayerName (TextBox, desc=1)
│   │       │   │   │   │   └── [1 geometry/asset children: 1 ImageLabel]
│   │       │   │   │   ├── PlayerNameTitle (TextLabel)
│   │       │   │   │   └── Reason (TextBox, desc=1)
│   │       │   │   │       └── [1 geometry/asset children: 1 ImageLabel]
│   │       │   │   └── BackButton (TextButton)
│   │       │   ├── ShutdownMenu (Frame, desc=20, scripts=1)
│   │       │   │   ├── ShutdownServer (ImageLabel, desc=3, scripts=1)
│   │       │   │   │   ├── ShutdownServer (TextButton, desc=1, scripts=1)
│   │       │   │   │   │   └── FireEvent (LocalScript)
│   │       │   │   │   └── DropShadow (ImageLabel)
│   │       │   │   ├── Title (TextLabel)
│   │       │   │   ├── Shutdown (ImageLabel, desc=4)
│   │       │   │   │   ├── DropShadow (ImageLabel)
│   │       │   │   │   ├── PlayerNameTitle (TextLabel)
│   │       │   │   │   └── Reason (TextBox, desc=1)
│   │       │   │   │       └── [1 geometry/asset children: 1 ImageLabel]
│   │       │   │   ├── Server shutdown (TextLabel)
│   │       │   │   ├── Game shutdown (TextLabel)
│   │       │   │   ├── BackButton (TextButton)
│   │       │   │   ├── ServershutdownValue (BoolValue)
│   │       │   │   └── Switcher (Folder, desc=5)
│   │       │   │       ├── Gameshutdown (TextButton, desc=1)
│   │       │   │       │   └── [1 geometry/asset children: 1 BoolValue]
│   │       │   │       ├── Servershutdown (TextButton, desc=1)
│   │       │   │       │   └── [1 geometry/asset children: 1 BoolValue]
│   │       │   │       └── Ergebnis (ObjectValue)
│   │       │   ├── MainMenuFrame (ScrollingFrame, desc=16)
│   │       │   │   ├── Ban (ImageLabel, desc=2)
│   │       │   │   │   ├── BanMenu (TextButton)
│   │       │   │   │   └── DropShadow (ImageLabel)
│   │       │   │   ├── Unban (ImageLabel, desc=2)
│   │       │   │   │   ├── UnbanMenu (TextButton)
│   │       │   │   │   └── DropShadow (ImageLabel)
│   │       │   │   ├── Kick (ImageLabel, desc=2)
│   │       │   │   │   ├── KickMenu (TextButton)
│   │       │   │   │   └── DropShadow (ImageLabel)
│   │       │   │   ├── Shutdown (ImageLabel, desc=2)
│   │       │   │   │   ├── ShutdownMenu (TextButton)
│   │       │   │   │   └── DropShadow (ImageLabel)
│   │       │   │   ├── Title (TextLabel)
│   │       │   │   └── Datastores (ImageLabel, desc=2)
│   │       │   │       ├── DatastoreMenu (TextButton)
│   │       │   │       └── DropShadow (ImageLabel)
│   │       │   ├── OpenCategorie (LocalScript)
│   │       │   ├── Switcher (LocalScript)
│   │       │   └── DatastoreMenu (Frame, desc=30, scripts=5)
│   │       │       ├── Change (ImageLabel, desc=3, scripts=1)
│   │       │       │   ├── ChangeDatastore (TextButton, desc=1, scripts=1)
│   │       │       │   │   └── SetAsync (LocalScript)
│   │       │       │   └── DropShadow (ImageLabel)
│   │       │       ├── Title (TextLabel)
│   │       │       ├── GetDatastoreInformation (ImageLabel, desc=6)
│   │       │       │   ├── DropShadow (ImageLabel)
│   │       │       │   ├── Datastore (TextBox, desc=1)
│   │       │       │   │   └── [1 geometry/asset children: 1 ImageLabel]
│   │       │       │   ├── InformationTitle (TextLabel)
│   │       │       │   └── Key (TextBox, desc=1)
│   │       │       │       └── [1 geometry/asset children: 1 ImageLabel]
│   │       │       ├── BackButton (TextButton)
│   │       │       ├── Datas (ScrollingFrame, desc=1)
│   │       │       │   └── UIListLayout (UIListLayout)
│   │       │       ├── Vorlage (TextButton, desc=1)
│   │       │       │   └── Delete (ImageButton)
│   │       │       ├── EditDatastore (ImageLabel, desc=6, scripts=1)
│   │       │       │   ├── DropShadow (ImageLabel)
│   │       │       │   ├── Value (TextBox, desc=1)
│   │       │       │   │   └── [1 geometry/asset children: 1 ImageLabel]
│   │       │       │   ├── InformationTitle (TextLabel)
│   │       │       │   └── BackToDatastoreInformation (TextButton, desc=1, scripts=1)
│   │       │       │       └── BackScript (LocalScript)
│   │       │       ├── Adder (LocalScript)
│   │       │       ├── Edit (ImageLabel, desc=3, scripts=1)
│   │       │       │   ├── EditDatastore (TextButton, desc=1, scripts=1)
│   │       │       │   │   └── GetAsync (LocalScript)
│   │       │       │   └── DropShadow (ImageLabel)
│   │       │       └── Trashcane (LocalScript)
│   │       ├── AdminPanelEffect (BlurEffect)
│   │       ├── OpenAdminPanel (ImageButton, desc=3, scripts=1)
│   │       │   ├── Text (TextLabel)
│   │       │   ├── DropShadow (ImageLabel)
│   │       │   └── OpenAndCloseScript (LocalScript)
│   │       └── Disabler (LocalScript)
│   ├── READ ME VERY IMPORTANT  [DOCUMENTATION] (Script)
│   ├── TODOLIST (Script)
│   ├── HD Admin (Folder, desc=29, scripts=7)
│   │   ├── About (Script)
│   │   ├── Settings (ModuleScript, desc=1)
│   │   │   └── Loader (Script)
│   │   ├── CustomFeatures (Configuration, desc=19, scripts=3)
│   │   │   ├── Server (Folder, desc=5, scripts=1)
│   │   │   │   ├── Assets (Folder)
│   │   │   │   ├── Modules (Folder, desc=1, scripts=1)
│   │   │   │   │   └── Commands (ModuleScript)
│   │   │   │   ├── Morphs (Folder)
│   │   │   │   └── Tools (Folder)
│   │   │   └── Client (Folder, desc=12, scripts=2)
│   │   │       ├── StarterKit (Folder)
│   │   │       ├── Assets (Folder)
│   │   │       ├── Audio (Folder)
│   │   │       ├── Modules (Folder, desc=1, scripts=1)
│   │   │       │   └── ClientCommands (ModuleScript)
│   │   │       ├── SharedModules (Folder, desc=1, scripts=1)
│   │   │       │   └── Events (ModuleScript)
│   │   │       └── Signals (Folder, desc=4)
│   │   │           ├── ExampleRemoteEvent (RemoteEvent)
│   │   │           ├── ExampleBindableEvent (BindableEvent)
│   │   │           ├── ExampleRemoteFunction (RemoteFunction)
│   │   │           └── ExampleBindableFunction (BindableFunction)
│   │   └── ThumbnailCamera (Camera, desc=5, scripts=1)
│   │       ├── LocalScript (LocalScript) [DISABLED]
│   │       └── Part (Part, desc=3)
│   │           ├── PointLight (PointLight)
│   │           ├── LoaderIcon5 (Decal)
│   │           └── LoaderIcon5 (Decal)
│   ├── World_Mitis_Route1 (Folder, desc=3351)
│   │   ├── 01_Exterior_Terrain_Paths (Folder, desc=1814)
│   │   │   └── [920 leaf primitives: 894 MeshPart, 26 Part]
│   │   ├── 02_Exterior_Structures (Folder, desc=26)
│   │   │   └── [13 leaf primitives: 13 MeshPart]
│   │   ├── 03_Exterior_Foliage (Folder, desc=334)
│   │   │   └── [167 leaf primitives: 167 MeshPart]
│   │   ├── 04_Exterior_Props (Folder, desc=92)
│   │   │   └── [46 leaf primitives: 46 MeshPart]
│   │   ├── 05_Exterior_Boundaries (Folder, desc=1068)
│   │   │   └── [534 leaf primitives: 534 MeshPart]
│   │   ├── 06_Exterior_Triggers (Folder, desc=10)
│   │   │   └── [10 leaf primitives: 10 Part]
│   │   └── MitisReworkSpawn (SpawnLocation)
│   ├── World_Interiors_SkyPods (Folder, desc=410)
│   │   ├── Pod_Lab_Windmill (Folder, desc=34)
│   │   │   ├── PBB_DarkVoidStudioBox (Model, desc=6)
│   │   │   │   └── [6 geometry/asset children: 6 Part]
│   │   │   └── [14 leaf primitives: 11 MeshPart, 3 Part]
│   │   ├── Pod_House_Red_1F (Folder, desc=39)
│   │   │   ├── PBB_DarkVoidStudioBox (Model, desc=6)
│   │   │   │   └── [6 geometry/asset children: 6 Part]
│   │   │   └── [17 leaf primitives: 13 MeshPart, 4 Part]
│   │   ├── Pod_House_Red_2F (Folder, desc=26)
│   │   │   ├── PBB_DarkVoidStudioBox (Model, desc=6)
│   │   │   │   └── [6 geometry/asset children: 6 Part]
│   │   │   └── [10 leaf primitives: 7 MeshPart, 3 Part]
│   │   ├── Pod_House_Blue_1F (Folder, desc=35)
│   │   │   ├── PBB_DarkVoidStudioBox (Model, desc=6)
│   │   │   │   └── [6 geometry/asset children: 6 Part]
│   │   │   └── [15 leaf primitives: 11 MeshPart, 4 Part]
│   │   ├── Pod_House_Blue_2F (Folder, desc=26)
│   │   │   ├── PBB_DarkVoidStudioBox (Model, desc=6)
│   │   │   │   └── [6 geometry/asset children: 6 Part]
│   │   │   └── [10 leaf primitives: 7 MeshPart, 3 Part]
│   │   ├── Pod_House_Yellow_1F (Folder, desc=40)
│   │   │   ├── PBB_DarkVoidStudioBox (Model, desc=6)
│   │   │   │   └── [6 geometry/asset children: 6 Part]
│   │   │   └── [17 leaf primitives: 14 MeshPart, 3 Part]
│   │   ├── Pod_House_SE_Red_1F (Folder, desc=41)
│   │   │   ├── PBB_DarkVoidStudioBox (Model, desc=6)
│   │   │   │   └── [6 geometry/asset children: 6 Part]
│   │   │   └── [18 leaf primitives: 14 MeshPart, 4 Part]
│   │   ├── Pod_House_SE_Red_2F (Folder, desc=30)
│   │   │   ├── PBB_DarkVoidStudioBox (Model, desc=6)
│   │   │   │   └── [6 geometry/asset children: 6 Part]
│   │   │   └── [12 leaf primitives: 9 MeshPart, 3 Part]
│   │   ├── Pod_House_SW_Blue_1F (Folder, desc=46)
│   │   │   ├── PBB_DarkVoidStudioBox (Model, desc=6)
│   │   │   │   └── [6 geometry/asset children: 6 Part]
│   │   │   └── [20 leaf primitives: 17 MeshPart, 3 Part]
│   │   ├── Pod_House_EastHill_Yellow_1F (Folder, desc=40)
│   │   │   ├── PBB_DarkVoidStudioBox (Model, desc=6)
│   │   │   │   └── [6 geometry/asset children: 6 Part]
│   │   │   └── [17 leaf primitives: 14 MeshPart, 3 Part]
│   │   └── Pod_House_River_Blue_1F (Folder, desc=42)
│   │       ├── PBB_DarkVoidStudioBox (Model, desc=6)
│   │       │   └── [6 geometry/asset children: 6 Part]
│   │       └── [18 leaf primitives: 15 MeshPart, 3 Part]
│   └── JumpShelf_LowerLedge (MeshPart, desc=1)
│       └── SA_Atlas_Nature_Terrain (SurfaceAppearance)
├── Players (Players)
├── Lighting (Lighting, desc=1006, scripts=1)
│   ├── ColorCorrection (ColorCorrectionEffect)
│   ├── SunRays (SunRaysEffect)
│   ├── oof (Model, desc=831, scripts=1)
│   │   ├── Model (Model, desc=36)
│   │   │   └── [26 leaf primitives: 13 WedgePart, 12 Part, 1 CornerWedgePart]
│   │   ├── Blockade2 (Model, desc=17)
│   │   │   └── [15 leaf primitives: 15 Part]
│   │   ├── Model (Model, desc=6)
│   │   │   └── [5 leaf primitives: 5 Part]
│   │   ├── Bouncer (Model, desc=24)
│   │   │   ├── Torso (Part, desc=6)
│   │   │   │   └── [6 geometry/asset children: 5 Motor6D, 1 Decal]
│   │   │   ├── #Battle (NumberValue)
│   │   │   └── [10 leaf primitives: 7 Part, 1 Pants, 1 Shirt, 1 Humanoid]
│   │   ├── Bouncer (Model, desc=15)
│   │   │   ├── #Battle (NumberValue)
│   │   │   └── [11 leaf primitives: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
│   │   ├── Puzzle2 (Model, desc=15)
│   │   │   └── [15 leaf primitives: 15 Part]
│   │   ├── Badge1 (Model, desc=53)
│   │   │   └── [28 leaf primitives: 14 Part, 10 WedgePart, 4 UnionOperation]
│   │   ├── Blockade1 (Model, desc=17)
│   │   │   └── [15 leaf primitives: 15 Part]
│   │   ├── Model (Model, desc=6)
│   │   │   └── [5 leaf primitives: 5 Part]
│   │   ├── Puzzle1 (Model, desc=10)
│   │   │   └── [10 leaf primitives: 10 Part]
│   │   ├── InfoGuide (Model, desc=25)
│   │   │   ├── Torso (Part, desc=6)
│   │   │   │   └── [6 geometry/asset children: 5 Motor6D, 1 Decal]
│   │   │   └── [12 leaf primitives: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
│   │   ├── Model (Model, desc=70)
│   │   │   └── [50 leaf primitives: 26 WedgePart, 24 Part]
│   │   ├── Model (Model, desc=36)
│   │   │   └── [26 leaf primitives: 13 WedgePart, 12 Part, 1 CornerWedgePart]
│   │   ├── GrannyDancer (Model, desc=23)
│   │   │   ├── Torso (Part, desc=6)
│   │   │   │   └── [6 geometry/asset children: 5 Motor6D, 1 Decal]
│   │   │   └── [11 leaf primitives: 7 Part, 1 Humanoid, 1 BodyColors, 1 Pants, 1 Shirt]
│   │   ├── PerkyDancer (Model, desc=22)
│   │   │   ├── Torso (Part, desc=6)
│   │   │   │   └── [6 geometry/asset children: 5 Motor6D, 1 Decal]
│   │   │   └── [9 leaf primitives: 7 Part, 1 Pants, 1 Humanoid]
│   │   ├── Lasers (Model, desc=30)
│   │   │   ├── Laser (Model, desc=4)
│   │   │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
│   │   │   ├── Laser (Model, desc=4)
│   │   │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
│   │   │   ├── Laser (Model, desc=4)
│   │   │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
│   │   │   ├── Laser (Model, desc=4)
│   │   │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
│   │   │   ├── Laser (Model, desc=4)
│   │   │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
│   │   │   └── Laser (Model, desc=4)
│   │   │       └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
│   │   ├── EpicDancer (Model, desc=23)
│   │   │   ├── Torso (Part, desc=6)
│   │   │   │   └── [6 geometry/asset children: 5 Motor6D, 1 Decal]
│   │   │   └── [10 leaf primitives: 7 Part, 1 Pants, 1 Shirt, 1 Humanoid]
│   │   ├── GymStatue (Model, desc=10)
│   │   │   └── [10 leaf primitives: 6 CornerWedgePart, 3 WedgePart, 1 UnionOperation]
│   │   ├── HipDancer (Model, desc=16)
│   │   │   └── [12 leaf primitives: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
│   │   ├── HorseDancer (Model, desc=23)
│   │   │   ├── Torso (Part, desc=6)
│   │   │   │   └── [6 geometry/asset children: 5 Motor6D, 1 Decal]
│   │   │   └── [10 leaf primitives: 7 Part, 1 Pants, 1 Shirt, 1 Humanoid]
│   │   ├── naysayer (Model, desc=15, scripts=1)
│   │   │   ├── Interact (ModuleScript)
│   │   │   └── [11 leaf primitives: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
│   │   ├── Leader (Model, desc=18)
│   │   │   └── [13 leaf primitives: 10 Part, 1 Pants, 1 Shirt, 1 Humanoid]
│   │   └── [298 leaf primitives: 239 Part, 52 WedgePart, 6 CornerWedgePart, 1 UnionOperation]
│   ├── Mountain Lady (Model, desc=17)
│   │   ├── #Battle (NumberValue)
│   │   └── [12 leaf primitives: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
│   ├── Mountain Lady (Model, desc=17)
│   │   ├── #Battle (NumberValue)
│   │   └── [12 leaf primitives: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
│   ├── Mountain Lady (Model, desc=17)
│   │   ├── #Battle (NumberValue)
│   │   └── [12 leaf primitives: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
│   ├── Mountain Man (Model, desc=15)
│   │   ├── #Battle (NumberValue)
│   │   └── [11 leaf primitives: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
│   ├── Mountain Man (Model, desc=15)
│   │   ├── #Battle (NumberValue)
│   │   └── [11 leaf primitives: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
│   ├── Mountain Man (Model, desc=15)
│   │   ├── #Battle (NumberValue)
│   │   └── [11 leaf primitives: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
│   ├── Fixing (Model, desc=65)
│   │   ├── Grunt1 (Model, desc=14)
│   │   │   └── [11 leaf primitives: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
│   │   ├── Grunt2 (Model, desc=14)
│   │   │   └── [11 leaf primitives: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
│   │   ├── Jake (Model, desc=16)
│   │   │   └── [12 leaf primitives: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
│   │   ├── Tess (Model, desc=16)
│   │   │   └── [12 leaf primitives: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
│   │   └── [1 leaf primitives: 1 Part]
│   ├── ImageLabel (ImageLabel)
│   ├── ColorGrading (ColorGradingEffect)
│   ├── Bloom (BloomEffect)
│   └── MitisAtmosphere (Atmosphere)
├── ReplicatedFirst (ReplicatedFirst, desc=4, scripts=2)
│   ├── Pre-preload (Folder, desc=1)
│   │   └── Intro (Sound)
│   ├── Loading (LocalScript)
│   └── Chat (LocalScript)
├── ReplicatedStorage (ReplicatedStorage, desc=1136, scripts=4)
│   ├── Animation (ModuleScript)
│   ├── Remote (Folder, desc=33)
│   │   ├── TradeEvent (RemoteEvent)
│   │   ├── DataRequest (RemoteFunction)
│   │   ├── TradeFunction (RemoteFunction)
│   │   ├── PVPGroupEvent (RemoteEvent)
│   │   ├── SaveData (RemoteFunction)
│   │   ├── LoadData (RemoteFunction)
│   │   ├── LoadPermanentData (RemoteFunction)
│   │   ├── SavePermanentData (RemoteEvent)
│   │   ├── PurchaseCompleted (RemoteEvent)
│   │   ├── UpdatePlayerlist (RemoteEvent)
│   │   ├── StarterChosen (RemoteEvent)
│   │   ├── AwardBadge (RemoteEvent)
│   │   ├── SendNotification (RemoteEvent)
│   │   ├── ShuttingDownSoon (RemoteEvent)
│   │   ├── BattleRequest (RemoteEvent)
│   │   ├── UpdateTitle (RemoteEvent)
│   │   ├── GetPlayerPlaceInstanceAsync (RemoteFunction)
│   │   ├── AwardBP (RemoteEvent)
│   │   ├── BattleFunction (RemoteFunction)
│   │   ├── BattleEvent (RemoteEvent)
│   │   ├── TradeRequest (RemoteEvent)
│   │   ├── ToggleSubmarine (RemoteFunction)
│   │   ├── PromptPurchaseFinished (RemoteEvent)
│   │   ├── Doc (RemoteEvent)
│   │   ├── Launch (RemoteFunction)
│   │   ├── ROPowerSave (RemoteFunction)
│   │   ├── WBag (RemoteFunction)
│   │   ├── PickUpManaphyEgg (RemoteFunction, desc=1)
│   │   │   └── PlaySound (RemoteEvent)
│   │   ├── GetWorldTime (RemoteFunction)
│   │   ├── PVPGroupFunction (RemoteFunction)
│   │   ├── SetPVPRank (RemoteEvent)
│   │   └── ShuttingDownEvent (RemoteEvent)
│   ├── Preload (Folder, desc=3)
│   │   ├── ContinueMenu (Sound)
│   │   ├── NewGame (Sound)
│   │   └── Alarm (Sound)
│   ├── Models (Folder, desc=942, scripts=3)
│   │   ├── NPCs (Folder, desc=419, scripts=3)
│   │   │   ├── Mom (Model, desc=16)
│   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
│   │   │   ├── Dad (Model, desc=16)
│   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
│   │   │   ├── LeaderSebastian (Model, desc=16)
│   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
│   │   │   ├── Tess (Model, desc=14)
│   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
│   │   │   ├── Nurse (Model, desc=16)
│   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
│   │   │   ├── Camper (Model, desc=16)
│   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
│   │   │   ├── Bug Catcher (Model, desc=16)
│   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
│   │   │   ├── Picnicker (Model, desc=16)
│   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
│   │   │   ├── Rich Boy (Model, desc=14)
│   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
│   │   │   ├── JakeMom (Model, desc=22)
│   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
│   │   │   ├── JakeDad (Model, desc=23, scripts=1)
│   │   │   │   ├── Interact (ModuleScript)
│   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
│   │   │   ├── OldLady (Model, desc=22, scripts=1)
│   │   │   │   ├── Interact (ModuleScript)
│   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
│   │   │   ├── OldMan (Model, desc=23, scripts=1)
│   │   │   │   ├── Interact (ModuleScript)
│   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
│   │   │   ├── Linda (Model, desc=22)
│   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
│   │   │   ├── Student (Model, desc=17)
│   │   │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
│   │   │   ├── Lass (Model, desc=14)
│   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
│   │   │   ├── Jake (Model, desc=14)
│   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
│   │   │   ├── MartGuy (Model, desc=23)
│   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
│   │   │   ├── EclipseAdmin (Model, desc=17)
│   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
│   │   │   ├── LeaderChad (Model, desc=26)
│   │   │   │   └── [13 geometry/asset children: 10 Part, 1 Pants, 1 Shirt, 1 Humanoid]
│   │   │   ├── Professor (Model, desc=16)
│   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
│   │   │   └── LeaderQuentin (Model, desc=18)
│   │   │       └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Pants, 1 Shirt]
│   │   ├── Misc (Folder, desc=61)
│   │   │   ├── KidnapScene (Model, desc=30)
│   │   │   │   └── [5 geometry/asset children: 5 Model]
│   │   │   ├── Mega (Model, desc=23)
│   │   │   │   └── [5 geometry/asset children: 3 Model, 2 Part]
│   │   │   ├── Bite (Model, desc=3)
│   │   │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
│   │   │   └── [2 leaf primitives: 2 UnionOperation]
│   │   ├── OldRod (Model, desc=18)
│   │   │   └── [13 leaf primitives: 7 Part, 6 UnionOperation]
│   │   ├── RodBobber (Model, desc=4)
│   │   │   └── [3 leaf primitives: 2 UnionOperation, 1 Part]
│   │   ├── R15Rig (Model, desc=79)
│   │   │   ├── LeftUpperArm (MeshPart, desc=4)
│   │   │   │   └── [4 geometry/asset children: 3 Attachment, 1 Motor6D]
│   │   │   ├── LowerTorso (MeshPart, desc=8)
│   │   │   │   └── [8 geometry/asset children: 7 Attachment, 1 Motor6D]
│   │   │   ├── RightUpperArm (MeshPart, desc=4)
│   │   │   │   └── [4 geometry/asset children: 3 Attachment, 1 Motor6D]
│   │   │   ├── UpperTorso (MeshPart, desc=9)
│   │   │   │   └── [9 geometry/asset children: 8 Attachment, 1 Motor6D]
│   │   │   ├── Head (Part, desc=9)
│   │   │   │   └── [9 geometry/asset children: 6 Attachment, 1 Motor6D, 1 SpecialMesh, 1 Decal]
│   │   │   └── [11 leaf primitives: 10 MeshPart, 1 Part]
│   │   ├── pokeball (Model, desc=9)
│   │   │   ├── bottom (Model, desc=2)
│   │   │   │   └── [2 geometry/asset children: 1 UnionOperation, 1 Part]
│   │   │   ├── top (Model, desc=2)
│   │   │   │   └── [2 geometry/asset children: 1 Part, 1 UnionOperation]
│   │   │   └── [2 leaf primitives: 2 Part]
│   │   ├── GenericFly (Model, desc=5)
│   │   │   └── [5 leaf primitives: 5 UnionOperation]
│   │   ├── Pokeballs (Folder, desc=335)
│   │   │   ├── greatball (Model, desc=9)
│   │   │   │   └── [4 geometry/asset children: 2 Part, 2 Model]
│   │   │   ├── ultraball (Model, desc=9)
│   │   │   │   └── [4 geometry/asset children: 2 Part, 2 Model]
│   │   │   ├── masterball (Model, desc=19)
│   │   │   │   └── [4 geometry/asset children: 2 Part, 2 Model]
│   │   │   ├── quickball (Model, desc=10)
│   │   │   │   └── [4 geometry/asset children: 2 Part, 2 Model]
│   │   │   ├── premierball (Model, desc=9)
│   │   │   │   └── [4 geometry/asset children: 2 Part, 2 Model]
│   │   │   ├── luxuryball (Model, desc=10)
│   │   │   │   └── [4 geometry/asset children: 2 Part, 2 Model]
│   │   │   ├── netball (Model, desc=9)
│   │   │   │   └── [4 geometry/asset children: 2 Part, 2 Model]
│   │   │   ├── zapball (Model, desc=12)
│   │   │   │   └── [4 geometry/asset children: 2 Model, 2 Part]
│   │   │   ├── duskball (Model, desc=9)
│   │   │   │   └── [4 geometry/asset children: 2 Part, 2 Model]
│   │   │   ├── colorlessball (Model, desc=13)
│   │   │   │   └── [4 geometry/asset children: 2 Part, 2 Model]
│   │   │   ├── dracoball (Model, desc=11)
│   │   │   │   └── [4 geometry/asset children: 2 Part, 2 Model]
│   │   │   ├── dreadball (Model, desc=12)
│   │   │   │   └── [4 geometry/asset children: 2 Model, 2 Part]
│   │   │   ├── earthball (Model, desc=12)
│   │   │   │   └── [4 geometry/asset children: 2 Part, 2 Model]
│   │   │   ├── fistball (Model, desc=11)
│   │   │   │   └── [4 geometry/asset children: 2 Model, 2 Part]
│   │   │   ├── flameball (Model, desc=14)
│   │   │   │   └── [4 geometry/asset children: 2 Model, 2 Part]
│   │   │   ├── icicleball (Model, desc=13)
│   │   │   │   └── [4 geometry/asset children: 2 Part, 2 Model]
│   │   │   ├── insectball (Model, desc=11)
│   │   │   │   └── [4 geometry/asset children: 2 Part, 2 Model]
│   │   │   ├── meadowball (Model, desc=13)
│   │   │   │   └── [4 geometry/asset children: 2 Part, 2 Model]
│   │   │   ├── mindball (Model, desc=11)
│   │   │   │   └── [4 geometry/asset children: 2 Part, 2 Model]
│   │   │   ├── pixieball (Model, desc=11)
│   │   │   │   └── [4 geometry/asset children: 2 Part, 2 Model]
│   │   │   ├── skyball (Model, desc=10)
│   │   │   │   └── [4 geometry/asset children: 2 Part, 2 Model]
│   │   │   ├── splashball (Model, desc=13)
│   │   │   │   └── [4 geometry/asset children: 2 Model, 2 Part]
│   │   │   ├── spookyball (Model, desc=12)
│   │   │   │   └── [4 geometry/asset children: 2 Model, 2 Part]
│   │   │   ├── steelball (Model, desc=14)
│   │   │   │   └── [4 geometry/asset children: 2 Part, 2 Model]
│   │   │   ├── stoneball (Model, desc=11)
│   │   │   │   └── [4 geometry/asset children: 2 Part, 2 Model]
│   │   │   ├── toxicball (Model, desc=10)
│   │   │   │   └── [4 geometry/asset children: 2 Model, 2 Part]
│   │   │   └── pumpkinball (Model, desc=10)
│   │   │       └── [4 geometry/asset children: 2 Model, 2 Part]
│   │   └── [2 leaf primitives: 2 Part]
│   ├── Version (StringValue)
│   ├── _MitisAssetTemplates (Folder, desc=148)
│   │   └── [74 leaf primitives: 74 MeshPart]
│   └── _MitisSurfaceAppearances (Folder, desc=3)
│       ├── SA_Atlas_Exterior_Arch (SurfaceAppearance)
│       ├── SA_Atlas_Interiors_Props (SurfaceAppearance)
│       └── SA_Atlas_Nature_Terrain (SurfaceAppearance)
├── ServerScriptService (ServerScriptService, desc=307, scripts=56)
│   ├── Test (Folder, desc=251, scripts=3)
│   │   ├── TestFunction (ModuleScript)
│   │   ├── TestPlayerData (ModuleScript)
│   │   ├── PlaySoloAssistant (ModuleScript)
│   │   └── TestAnimations (Folder, desc=247)
│   │       ├── Backward (KeyframeSequence, desc=24)
│   │       │   ├── Keyframe (Keyframe, desc=7)
│   │       │   │   └── HumanoidRootPart (Pose, desc=6)
│   │       │   │       └── Torso (Pose, desc=5)
│   │       │   │           └── [5 geometry/asset children: 5 Pose]
│   │       │   ├── Keyframe (Keyframe, desc=7)
│   │       │   │   └── HumanoidRootPart (Pose, desc=6)
│   │       │   │       └── Torso (Pose, desc=5)
│   │       │   │           └── [5 geometry/asset children: 5 Pose]
│   │       │   └── KF2 (Keyframe, desc=7)
│   │       │       └── HumanoidRootPart (Pose, desc=6)
│   │       │           └── Torso (Pose, desc=5)
│   │       │               └── [5 geometry/asset children: 5 Pose]
│   │       ├── HoboBoardMount (KeyframeSequence, desc=31)
│   │       │   ├── Keyframe (Keyframe, desc=7)
│   │       │   │   └── HumanoidRootPart (Pose, desc=6)
│   │       │   │       └── Torso (Pose, desc=5)
│   │       │   │           └── [5 geometry/asset children: 5 Pose]
│   │       │   ├── Keyframe (Keyframe)
│   │       │   ├── Keyframe (Keyframe)
│   │       │   ├── Keyframe (Keyframe, desc=7)
│   │       │   │   └── HumanoidRootPart (Pose, desc=6)
│   │       │   │       └── Torso (Pose, desc=5)
│   │       │   │           └── [5 geometry/asset children: 5 Pose]
│   │       │   ├── Keyframe (Keyframe, desc=5)
│   │       │   │   └── Torso (Pose, desc=4)
│   │       │   │       ├── Left Leg (Pose)
│   │       │   │       ├── Right Leg (Pose)
│   │       │   │       ├── Left Arm (Pose)
│   │       │   │       └── Right Arm (Pose)
│   │       │   ├── Keyframe (Keyframe)
│   │       │   └── Keyframe (Keyframe, desc=5)
│   │       │       └── Torso (Pose, desc=4)
│   │       │           ├── Left Leg (Pose)
│   │       │           ├── Right Leg (Pose)
│   │       │           ├── Left Arm (Pose)
│   │       │           └── Right Arm (Pose)
│   │       ├── Idle1 (KeyframeSequence, desc=24)
│   │       │   ├── Keyframe (Keyframe, desc=7)
│   │       │   │   └── HumanoidRootPart (Pose, desc=6)
│   │       │   │       └── Torso (Pose, desc=5)
│   │       │   │           └── [5 geometry/asset children: 5 Pose]
│   │       │   ├── Keyframe (Keyframe, desc=7)
│   │       │   │   └── HumanoidRootPart (Pose, desc=6)
│   │       │   │       └── Torso (Pose, desc=5)
│   │       │   │           └── [5 geometry/asset children: 5 Pose]
│   │       │   └── KF1 (Keyframe, desc=7)
│   │       │       └── HumanoidRootPart (Pose, desc=6)
│   │       │           └── Torso (Pose, desc=5)
│   │       │               └── [5 geometry/asset children: 5 Pose]
│   │       ├── Idle2 (KeyframeSequence, desc=24)
│   │       │   ├── Keyframe (Keyframe, desc=7)
│   │       │   │   └── HumanoidRootPart (Pose, desc=6)
│   │       │   │       └── Torso (Pose, desc=5)
│   │       │   │           └── [5 geometry/asset children: 5 Pose]
│   │       │   ├── Keyframe (Keyframe, desc=7)
│   │       │   │   └── HumanoidRootPart (Pose, desc=6)
│   │       │   │       └── Torso (Pose, desc=5)
│   │       │   │           └── [5 geometry/asset children: 5 Pose]
│   │       │   └── KF2 (Keyframe, desc=7)
│   │       │       └── HumanoidRootPart (Pose, desc=6)
│   │       │           └── Torso (Pose, desc=5)
│   │       │               └── [5 geometry/asset children: 5 Pose]
│   │       ├── LeftTurn (KeyframeSequence, desc=24)
│   │       │   ├── Keyframe (Keyframe, desc=7)
│   │       │   │   └── HumanoidRootPart (Pose, desc=6)
│   │       │   │       └── Torso (Pose, desc=5)
│   │       │   │           └── [5 geometry/asset children: 5 Pose]
│   │       │   ├── Keyframe (Keyframe, desc=7)
│   │       │   │   └── HumanoidRootPart (Pose, desc=6)
│   │       │   │       └── Torso (Pose, desc=5)
│   │       │   │           └── [5 geometry/asset children: 5 Pose]
│   │       │   └── Keyframe (Keyframe, desc=7)
│   │       │       └── HumanoidRootPart (Pose, desc=6)
│   │       │           └── Torso (Pose, desc=5)
│   │       │               └── [5 geometry/asset children: 5 Pose]
│   │       ├── Mount (KeyframeSequence, desc=64)
│   │       │   ├── Keyframe (Keyframe, desc=7)
│   │       │   │   └── HumanoidRootPart (Pose, desc=6)
│   │       │   │       └── Torso (Pose, desc=5)
│   │       │   │           └── [5 geometry/asset children: 5 Pose]
│   │       │   ├── Keyframe (Keyframe, desc=3)
│   │       │   │   └── HumanoidRootPart (Pose, desc=2)
│   │       │   │       └── Torso (Pose, desc=1)
│   │       │   │           └── [1 geometry/asset children: 1 Pose]
│   │       │   ├── Keyframe (Keyframe, desc=7)
│   │       │   │   └── HumanoidRootPart (Pose, desc=6)
│   │       │   │       └── Torso (Pose, desc=5)
│   │       │   │           └── [5 geometry/asset children: 5 Pose]
│   │       │   ├── Keyframe (Keyframe, desc=7)
│   │       │   │   └── HumanoidRootPart (Pose, desc=6)
│   │       │   │       └── Torso (Pose, desc=5)
│   │       │   │           └── [5 geometry/asset children: 5 Pose]
│   │       │   ├── Keyframe (Keyframe, desc=7)
│   │       │   │   └── HumanoidRootPart (Pose, desc=6)
│   │       │   │       └── Torso (Pose, desc=5)
│   │       │   │           └── [5 geometry/asset children: 5 Pose]
│   │       │   ├── Keyframe (Keyframe, desc=2)
│   │       │   │   └── Torso (Pose, desc=1)
│   │       │   │       └── Right Leg (Pose)
│   │       │   ├── Keyframe (Keyframe, desc=4)
│   │       │   │   └── Torso (Pose, desc=3)
│   │       │   │       ├── Left Leg (Pose)
│   │       │   │       ├── Right Leg (Pose)
│   │       │   │       └── Head (Pose)
│   │       │   ├── Keyframe (Keyframe, desc=3)
│   │       │   │   └── Torso (Pose, desc=2)
│   │       │   │       ├── Left Arm (Pose)
│   │       │   │       └── Right Arm (Pose)
│   │       │   ├── KF1 (Keyframe, desc=7)
│   │       │   │   └── HumanoidRootPart (Pose, desc=6)
│   │       │   │       └── Torso (Pose, desc=5)
│   │       │   │           └── [5 geometry/asset children: 5 Pose]
│   │       │   └── KF0.8 (Keyframe, desc=7)
│   │       │       └── HumanoidRootPart (Pose, desc=6)
│   │       │           └── Torso (Pose, desc=5)
│   │       │               └── [5 geometry/asset children: 5 Pose]
│   │       ├── Moving (KeyframeSequence, desc=24)
│   │       │   ├── Keyframe (Keyframe, desc=7)
│   │       │   │   └── HumanoidRootPart (Pose, desc=6)
│   │       │   │       └── Torso (Pose, desc=5)
│   │       │   │           └── [5 geometry/asset children: 5 Pose]
│   │       │   ├── Keyframe (Keyframe, desc=7)
│   │       │   │   └── HumanoidRootPart (Pose, desc=6)
│   │       │   │       └── Torso (Pose, desc=5)
│   │       │   │           └── [5 geometry/asset children: 5 Pose]
│   │       │   └── KF2 (Keyframe, desc=7)
│   │       │       └── HumanoidRootPart (Pose, desc=6)
│   │       │           └── Torso (Pose, desc=5)
│   │       │               └── [5 geometry/asset children: 5 Pose]
│   │       └── RightTurn (KeyframeSequence, desc=24)
│   │           ├── Keyframe (Keyframe, desc=7)
│   │           │   └── HumanoidRootPart (Pose, desc=6)
│   │           │       └── Torso (Pose, desc=5)
│   │           │           └── [5 geometry/asset children: 5 Pose]
│   │           ├── Keyframe (Keyframe, desc=7)
│   │           │   └── HumanoidRootPart (Pose, desc=6)
│   │           │       └── Torso (Pose, desc=5)
│   │           │           └── [5 geometry/asset children: 5 Pose]
│   │           └── Keyframe (Keyframe, desc=7)
│   │               └── HumanoidRootPart (Pose, desc=6)
│   │                   └── Torso (Pose, desc=5)
│   │                       └── [5 geometry/asset children: 5 Pose]
│   ├── ServerModules (Folder, desc=47, scripts=46)
│   │   ├── Notification (ModuleScript, desc=1)
│   │   │   └── DataShard (ModuleScript)
│   │   ├── DataPersistence (ModuleScript)
│   │   ├── Marketplace (ModuleScript)
│   │   ├── BattleEngine (ModuleScript, desc=7)
│   │   │   ├── Extension (ModuleScript)
│   │   │   ├── Data (ModuleScript)
│   │   │   ├── BattlePokemon (ModuleScript)
│   │   │   ├── BattleSide (ModuleScript)
│   │   │   ├── Notes (ModuleScript)
│   │   │   ├── TwoPlayerSide (ModuleScript)
│   │   │   └── BattleEloManager (ModuleScript)
│   │   ├── TradeManager (ModuleScript)
│   │   ├── DataService (ModuleScript)
│   │   ├── Date (ModuleScript)
│   │   ├── Network (ModuleScript)
│   │   ├── Elo (ModuleScript)
│   │   ├── Misc (ModuleScript)
│   │   ├── PCService (ModuleScript)
│   │   ├── PlayerEvents (ModuleScript)
│   │   ├── Snitchbot (ModuleScript)
│   │   ├── MiningService (ModuleScript, desc=1)
│   │   │   └── Items (ModuleScript)
│   │   ├── ServerPokemon (ModuleScript)
│   │   ├── PlayerDataService (ModuleScript, desc=1)
│   │   │   └── GetShop (ModuleScript)
│   │   ├── Context (ModuleScript, desc=2)
│   │   │   ├── 2v2Board (ModuleScript)
│   │   │   └── SpectateBoard (ModuleScript)
│   │   └── OwnerAdmin (ModuleScript, desc=17)
│   │       ├── Commands (Folder, desc=8, scripts=8)
│   │       │   ├── Pokemon (ModuleScript)
│   │       │   ├── Moves (ModuleScript)
│   │       │   ├── Items (ModuleScript)
│   │       │   ├── Economy (ModuleScript)
│   │       │   ├── Quests (ModuleScript)
│   │       │   ├── Player (ModuleScript)
│   │       │   ├── World (ModuleScript)
│   │       │   └── Extras (ModuleScript)
│   │       ├── Config (ModuleScript)
│   │       ├── Permissions (ModuleScript)
│   │       ├── AuditLog (ModuleScript)
│   │       ├── Validator (ModuleScript)
│   │       ├── Helpers (ModuleScript)
│   │       ├── Registry (ModuleScript)
│   │       ├── Catalog (ModuleScript)
│   │       └── ClientUI (ModuleScript)
│   ├── OverhaulNotes (ModuleScript, desc=1)
│   │   └── Structure notes (ModuleScript)
│   ├── SDriver (Script, desc=1)
│   │   └── SFramework (ModuleScript)
│   ├── JoinBadgeScript (Script)
│   ├── MetOwnerBadgeScript (Script)
│   └── ShutdownWarning (Script) [DISABLED]
├── StarterGui (StarterGui, desc=10, scripts=2)
│   ├── ScreenGui (ScreenGui, desc=6, scripts=1)
│   │   └── Frame (Frame, desc=5, scripts=1)
│   │       ├── TextLabel1 (TextLabel)
│   │       ├── TextLabel2 (TextLabel)
│   │       ├── TextLabel3 (TextLabel)
│   │       ├── Work (LocalScript)
│   │       └── Reason (TextLabel)
│   ├── ScreenGui (ScreenGui, desc=1)
│   │   └── TextLabel (TextLabel)
│   └── WalkThroughPlayers (LocalScript)
├── StarterPack (StarterPack, desc=2, scripts=2)
│   ├── NoJump/Reset (LocalScript)
│   └── AnimationOverload (LocalScript)
├── StarterPlayer (StarterPlayer, desc=41, scripts=39)
│   ├── StarterCharacterScripts (StarterCharacterScripts, desc=1, scripts=1)
│   │   └── Health (LocalScript)
│   └── StarterPlayerScripts (StarterPlayerScripts, desc=38, scripts=38)
│       ├── CameraScript (LocalScript, desc=12) [DISABLED]
│       │   ├── ClickToMove (ModuleScript)
│       │   ├── PopperCam (ModuleScript)
│       │   ├── RootCamera (ModuleScript, desc=7)
│       │   │   ├── AttachCamera (ModuleScript)
│       │   │   ├── ClassicCamera (ModuleScript)
│       │   │   ├── FixedCamera (ModuleScript)
│       │   │   ├── FollowCamera (ModuleScript)
│       │   │   ├── ScriptableCamera (ModuleScript)
│       │   │   ├── TrackCamera (ModuleScript)
│       │   │   └── WatchCamera (ModuleScript)
│       │   ├── ShiftLockController (ModuleScript)
│       │   └── TransparencyController (ModuleScript)
│       ├── DisableCharacterCollision (LocalScript) [DISABLED]
│       ├── Lunch (LocalScript)
│       ├── R15 NoCollide (LocalScript) [DISABLED]
│       ├── HD Icon Remover (LocalScript)
│       ├── [READ ME, OPEN ME] OLDMASTERCONTROL (ModuleScript, desc=9)
│       │   └── ControlScript (LocalScript, desc=8) [DISABLED]
│       │       └── MasterControl (ModuleScript, desc=7)
│       │           ├── DPad (ModuleScript)
│       │           ├── Gamepad (ModuleScript)
│       │           ├── KeyboardMovement (ModuleScript)
│       │           ├── Thumbpad (ModuleScript)
│       │           ├── Thumbstick (ModuleScript)
│       │           ├── TouchJump (ModuleScript)
│       │           └── VehicleController (ModuleScript)
│       ├── ControlScript (LocalScript, desc=8)
│       │   └── MasterControl (ModuleScript, desc=7)
│       │       ├── DPad (ModuleScript)
│       │       ├── Gamepad (ModuleScript)
│       │       ├── KeyboardMovement (ModuleScript)
│       │       ├── Thumbpad (ModuleScript)
│       │       ├── Thumbstick (ModuleScript)
│       │       ├── TouchJump (ModuleScript)
│       │       └── VehicleController (ModuleScript)
│       ├── DoorAndCameraController (LocalScript)
│       └── AmbientWorldMotion (LocalScript)
├── Teams (Teams)
├── SoundService (SoundService)
├── TextChatService (TextChatService, desc=4)
│   ├── ChatWindowConfiguration (ChatWindowConfiguration)
│   ├── ChatInputBarConfiguration (ChatInputBarConfiguration)
│   ├── BubbleChatConfiguration (BubbleChatConfiguration)
│   └── ChannelTabsConfiguration (ChannelTabsConfiguration)
├── InsertService (InsertService, desc=1)
│   └── InsertionHash (StringValue)
└── ServerStorage (ServerStorage, desc=252707, scripts=603)
    ├── Utilities (ModuleScript, desc=7)
    │   ├── Ascii85 (ModuleScript)
    │   ├── Timing (ModuleScript)
    │   ├── FontDisplayService (ModuleScript, desc=2)
    │   │   └── FontCreator (ModuleScript, desc=1)
    │   │       └── Avenir (ModuleScript)
    │   ├── CFrameInterpolator (ModuleScript)
    │   └── RC4 (ModuleScript)
    ├── BattleData (Folder, desc=6, scripts=6)
    │   ├── Abilities (ModuleScript)
    │   ├── Pokedex (ModuleScript)
    │   ├── Statuses (ModuleScript)
    │   ├── TypeChart (ModuleScript)
    │   ├── Movedex (ModuleScript)
    │   └── Items (ModuleScript)
    ├── Data (Folder, desc=15, scripts=15)
    │   ├── Evolution (ModuleScript)
    │   ├── Chunks (ModuleScript)
    │   ├── PokedexMisc (ModuleScript)
    │   ├── CSV (ModuleScript)
    │   ├── Experience (ModuleScript)
    │   ├── MoveDesc (ModuleScript)
    │   ├── TMs (ModuleScript)
    │   ├── ObtainableItems (ModuleScript)
    │   ├── Cries (ModuleScript, desc=1)
    │   │   └── AltCries (ModuleScript)
    │   ├── LearnedMovesLiteral (ModuleScript)
    │   ├── IllegalPokemon (ModuleScript)
    │   ├── Trainers (ModuleScript)
    │   ├── ItemMeta (ModuleScript)
    │   └── GifData (ModuleScript)
    ├── RuntimeModules (Folder, desc=13, scripts=13)
    │   ├── AnchoredRig (ModuleScript)
    │   ├── Gym3Puzzle (ModuleScript)
    │   ├── RotomGBC (ModuleScript, desc=4)
    │   │   ├── Gen1Font (ModuleScript)
    │   │   ├── Interaction (ModuleScript, desc=1)
    │   │   │   └── DPad (ModuleScript)
    │   │   └── TownCollision (ModuleScript)
    │   ├── Mining (ModuleScript)
    │   ├── Gym5 (ModuleScript)
    │   ├── PuzzleJ (ModuleScript)
    │   ├── Gym6 (ModuleScript)
    │   └── PBStamps (ModuleScript, desc=1)
    │       └── StampData (ModuleScript)
    ├── Stuff (Folder, desc=609, scripts=10)
    │   ├── PlayerList (ModuleScript)
    │   ├── PlayerChat (ModuleScript)
    │   ├── BubbleChat (ModuleScript)
    │   ├── Lava v2 (Part, desc=7, scripts=1)
    │   │   ├── Tex (Texture)
    │   │   ├── Script (Script) [DISABLED]
    │   │   ├── Tex (Texture)
    │   │   ├── Tex (Texture)
    │   │   ├── Tex (Texture)
    │   │   ├── Tex (Texture)
    │   │   └── Tex (Texture)
    │   ├── UMVModel (Model, desc=90)
    │   │   ├── Propellor (Model, desc=6)
    │   │   │   ├── Part (Part, desc=1)
    │   │   │   │   └── Mesh (SpecialMesh)
    │   │   │   ├── Motor (Part, desc=1)
    │   │   │   │   └── Mesh (CylinderMesh)
    │   │   │   └── Part (Part, desc=1)
    │   │   │       └── Mesh (SpecialMesh)
    │   │   └── [50 leaf primitives: 47 Part, 3 UnionOperation]
    │   ├── Eternal Flower (Model, desc=88)
    │   │   └── [44 leaf primitives: 44 Part]
    │   ├── #Battle (NumberValue)
    │   ├── #Item (Model, desc=5)
    │   │   ├── Hinge (Part)
    │   │   ├── Top (UnionOperation)
    │   │   ├── ObtainableItemNumber (IntValue)
    │   │   └── Model (Model, desc=1)
    │   │       └── Union (UnionOperation)
    │   ├── #Item (Model, desc=5)
    │   │   ├── Hinge (Part)
    │   │   ├── Top (UnionOperation)
    │   │   ├── TM (IntValue)
    │   │   └── Model (Model, desc=1)
    │   │       └── Union (UnionOperation)
    │   ├── Exclude (Folder, desc=1, scripts=1)
    │   │   └── ManaphyEvent (ModuleScript)
    │   ├── #InanimateInteract (StringValue)
    │   ├── Door (Model, desc=12)
    │   │   ├── id (StringValue)
    │   │   ├── HingeCW (Part)
    │   │   ├── Board (Part)
    │   │   ├── Part (Part)
    │   │   ├── Part (Part)
    │   │   ├── Part (Part)
    │   │   ├── Part (Part)
    │   │   ├── Part (Part)
    │   │   ├── Part (Part)
    │   │   ├── Part (Part, desc=1)
    │   │   │   └── Mesh (CylinderMesh)
    │   │   └── Main (Part)
    │   ├── BattleCamera (Camera)
    │   ├── RockClimb (Model, desc=90)
    │   │   ├── #InanimateInteract (StringValue)
    │   │   └── [45 leaf primitives: 45 Part]
    │   ├── ModelProtection (ModuleScript)
    │   ├── Black Door (Model, desc=12)
    │   │   ├── id (StringValue)
    │   │   ├── HingeCW (Part)
    │   │   ├── Board (Part)
    │   │   ├── Part (Part)
    │   │   ├── Part (Part)
    │   │   ├── Part (Part)
    │   │   ├── Part (Part)
    │   │   ├── Part (Part)
    │   │   ├── Part (Part)
    │   │   ├── Part (Part, desc=1)
    │   │   │   └── Mesh (CylinderMesh)
    │   │   └── Main (Part)
    │   ├── SingingWorker (Model, desc=16)
    │   │   ├── Head (Part, desc=2)
    │   │   │   ├── Mesh (SpecialMesh)
    │   │   │   └── face (Decal)
    │   │   ├── Torso (Part)
    │   │   ├── Right Arm (Part)
    │   │   ├── Left Arm (Part)
    │   │   ├── Right Leg (Part)
    │   │   ├── Left Leg (Part)
    │   │   ├── Humanoid (Humanoid)
    │   │   ├── HumanoidRootPart (Part)
    │   │   ├── Clothing (Shirt)
    │   │   ├── Clothing (Pants)
    │   │   ├── Part (Part, desc=1)
    │   │   │   └── Mesh (SpecialMesh)
    │   │   └── Handle (Part, desc=1)
    │   │       └── Mesh (SpecialMesh)
    │   ├── DataManagerPluginAccess (ModuleScript)
    │   ├── VoltorbFlip (ScreenGui, desc=223, scripts=2)
    │   │   ├── Game (Frame, desc=194)
    │   │   │   ├── RowIndicators (Folder, desc=35)
    │   │   │   │   ├── 1 (Frame, desc=6)
    │   │   │   │   │   ├── Frame (Frame)
    │   │   │   │   │   ├── Points (Frame, desc=1)
    │   │   │   │   │   │   └── [1 geometry/asset children: 1 TextLabel]
    │   │   │   │   │   ├── Voltorb (Frame, desc=1)
    │   │   │   │   │   │   └── [1 geometry/asset children: 1 TextLabel]
    │   │   │   │   │   └── ImageLabel (ImageLabel)
    │   │   │   │   ├── 2 (Frame, desc=6)
    │   │   │   │   │   ├── Frame (Frame)
    │   │   │   │   │   ├── Points (Frame, desc=1)
    │   │   │   │   │   │   └── [1 geometry/asset children: 1 TextLabel]
    │   │   │   │   │   ├── Voltorb (Frame, desc=1)
    │   │   │   │   │   │   └── [1 geometry/asset children: 1 TextLabel]
    │   │   │   │   │   └── ImageLabel (ImageLabel)
    │   │   │   │   ├── 3 (Frame, desc=6)
    │   │   │   │   │   ├── Frame (Frame)
    │   │   │   │   │   ├── Points (Frame, desc=1)
    │   │   │   │   │   │   └── [1 geometry/asset children: 1 TextLabel]
    │   │   │   │   │   ├── Voltorb (Frame, desc=1)
    │   │   │   │   │   │   └── [1 geometry/asset children: 1 TextLabel]
    │   │   │   │   │   └── ImageLabel (ImageLabel)
    │   │   │   │   ├── 4 (Frame, desc=6)
    │   │   │   │   │   ├── Frame (Frame)
    │   │   │   │   │   ├── Points (Frame, desc=1)
    │   │   │   │   │   │   └── [1 geometry/asset children: 1 TextLabel]
    │   │   │   │   │   ├── Voltorb (Frame, desc=1)
    │   │   │   │   │   │   └── [1 geometry/asset children: 1 TextLabel]
    │   │   │   │   │   └── ImageLabel (ImageLabel)
    │   │   │   │   └── 5 (Frame, desc=6)
    │   │   │   │       ├── Frame (Frame)
    │   │   │   │       ├── Points (Frame, desc=1)
    │   │   │   │       │   └── [1 geometry/asset children: 1 TextLabel]
    │   │   │   │       ├── Voltorb (Frame, desc=1)
    │   │   │   │       │   └── [1 geometry/asset children: 1 TextLabel]
    │   │   │   │       └── ImageLabel (ImageLabel)
    │   │   │   ├── Background (Folder, desc=95)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Box (Frame, desc=1)
    │   │   │   │   │   └── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Frame (Frame)
    │   │   │   │   ├── Line (Frame, desc=1)
    │   │   │   │   │   └── Line (Frame)
    │   │   │   │   ├── Line (Frame, desc=1)
    │   │   │   │   │   └── Line (Frame)
    │   │   │   │   ├── Line (Frame, desc=1)
    │   │   │   │   │   └── Line (Frame)
    │   │   │   │   ├── Line (Frame, desc=1)
    │   │   │   │   │   └── Line (Frame)
    │   │   │   │   ├── Line (Frame, desc=1)
    │   │   │   │   │   └── Line (Frame)
    │   │   │   │   ├── Line (Frame, desc=1)
    │   │   │   │   │   └── Line (Frame)
    │   │   │   │   ├── Line (Frame, desc=1)
    │   │   │   │   │   └── Line (Frame)
    │   │   │   │   ├── Line (Frame, desc=1)
    │   │   │   │   │   └── Line (Frame)
    │   │   │   │   ├── Line (Frame, desc=1)
    │   │   │   │   │   └── Line (Frame)
    │   │   │   │   └── Line (Frame, desc=1)
    │   │   │   │       └── Line (Frame)
    │   │   │   ├── ColumnIndicators (Folder, desc=35)
    │   │   │   │   ├── 1 (Frame, desc=6)
    │   │   │   │   │   ├── Frame (Frame)
    │   │   │   │   │   ├── Points (Frame, desc=1)
    │   │   │   │   │   │   └── [1 geometry/asset children: 1 TextLabel]
    │   │   │   │   │   ├── Voltorb (Frame, desc=1)
    │   │   │   │   │   │   └── [1 geometry/asset children: 1 TextLabel]
    │   │   │   │   │   └── ImageLabel (ImageLabel)
    │   │   │   │   ├── 2 (Frame, desc=6)
    │   │   │   │   │   ├── Frame (Frame)
    │   │   │   │   │   ├── Points (Frame, desc=1)
    │   │   │   │   │   │   └── [1 geometry/asset children: 1 TextLabel]
    │   │   │   │   │   ├── Voltorb (Frame, desc=1)
    │   │   │   │   │   │   └── [1 geometry/asset children: 1 TextLabel]
    │   │   │   │   │   └── ImageLabel (ImageLabel)
    │   │   │   │   ├── 3 (Frame, desc=6)
    │   │   │   │   │   ├── Frame (Frame)
    │   │   │   │   │   ├── Points (Frame, desc=1)
    │   │   │   │   │   │   └── [1 geometry/asset children: 1 TextLabel]
    │   │   │   │   │   ├── Voltorb (Frame, desc=1)
    │   │   │   │   │   │   └── [1 geometry/asset children: 1 TextLabel]
    │   │   │   │   │   └── ImageLabel (ImageLabel)
    │   │   │   │   ├── 4 (Frame, desc=6)
    │   │   │   │   │   ├── Frame (Frame)
    │   │   │   │   │   ├── Points (Frame, desc=1)
    │   │   │   │   │   │   └── [1 geometry/asset children: 1 TextLabel]
    │   │   │   │   │   ├── Voltorb (Frame, desc=1)
    │   │   │   │   │   │   └── [1 geometry/asset children: 1 TextLabel]
    │   │   │   │   │   └── ImageLabel (ImageLabel)
    │   │   │   │   └── 5 (Frame, desc=6)
    │   │   │   │       ├── Frame (Frame)
    │   │   │   │       ├── Points (Frame, desc=1)
    │   │   │   │       │   └── [1 geometry/asset children: 1 TextLabel]
    │   │   │   │       ├── Voltorb (Frame, desc=1)
    │   │   │   │       │   └── [1 geometry/asset children: 1 TextLabel]
    │   │   │   │       └── ImageLabel (ImageLabel)
    │   │   │   └── Containers (Folder, desc=25)
    │   │   │       ├── 11 (ImageButton)
    │   │   │       ├── 12 (ImageButton)
    │   │   │       ├── 13 (ImageButton)
    │   │   │       ├── 14 (ImageButton)
    │   │   │       ├── 15 (ImageButton)
    │   │   │       ├── 21 (ImageButton)
    │   │   │       ├── 22 (ImageButton)
    │   │   │       ├── 23 (ImageButton)
    │   │   │       ├── 24 (ImageButton)
    │   │   │       ├── 25 (ImageButton)
    │   │   │       ├── 31 (ImageButton)
    │   │   │       ├── 32 (ImageButton)
    │   │   │       ├── 33 (ImageButton)
    │   │   │       ├── 34 (ImageButton)
    │   │   │       ├── 35 (ImageButton)
    │   │   │       ├── 41 (ImageButton)
    │   │   │       ├── 42 (ImageButton)
    │   │   │       ├── 43 (ImageButton)
    │   │   │       ├── 44 (ImageButton)
    │   │   │       ├── 45 (ImageButton)
    │   │   │       ├── 51 (ImageButton)
    │   │   │       ├── 52 (ImageButton)
    │   │   │       ├── 53 (ImageButton)
    │   │   │       ├── 54 (ImageButton)
    │   │   │       └── 55 (ImageButton)
    │   │   ├── Quit (Frame, desc=5)
    │   │   │   ├── Frame (Frame)
    │   │   │   ├── Frame (Frame, desc=2)
    │   │   │   │   └── Frame (Frame, desc=1)
    │   │   │   │       └── Frame (Frame)
    │   │   │   └── Button (TextButton)
    │   │   ├── Score (Frame, desc=5)
    │   │   │   ├── Frame (Frame)
    │   │   │   ├── Frame (Frame, desc=1)
    │   │   │   │   └── Frame (Frame)
    │   │   │   ├── TextLabel (TextLabel)
    │   │   │   └── Score (TextLabel)
    │   │   ├── TotalScore (Frame, desc=5)
    │   │   │   ├── Frame (Frame)
    │   │   │   ├── Frame (Frame, desc=1)
    │   │   │   │   └── Frame (Frame)
    │   │   │   ├── TextLabel (TextLabel)
    │   │   │   └── Score (TextLabel)
    │   │   ├── TextBox (Frame, desc=6)
    │   │   │   ├── Frame (Frame)
    │   │   │   ├── Frame (Frame)
    │   │   │   ├── Line1 (TextLabel)
    │   │   │   ├── Line2 (TextLabel)
    │   │   │   ├── Button (TextButton)
    │   │   │   └── Dot (TextLabel)
    │   │   ├── Shader (Frame)
    │   │   └── GameScript (Script, desc=1)
    │   │       └── VoltorbFlip (ModuleScript)
    │   ├── icosahedron (Script) [DISABLED]
    │   └── Rods (Model, desc=39)
    │       └── [28 leaf primitives: 15 UnionOperation, 13 Part]
    ├── ThirdParty (Folder, desc=134, scripts=4)
    │   └── RorianBraviary (ModuleScript, desc=133)
    │       └── RBModule (ModuleScript, desc=132)
    │           ├── RorianBraviary (ScreenGui, desc=66, scripts=1)
    │           │   ├── Relay (RemoteFunction)
    │           │   ├── Transmitter (LocalScript) [DISABLED]
    │           │   ├── Blank (ImageLabel, desc=3)
    │           │   │   ├── Display (ImageButton)
    │           │   │   ├── Title (TextButton)
    │           │   │   └── Info (TextButton)
    │           │   ├── Catalog (ImageLabel, desc=37)
    │           │   │   ├── Area (ScrollingFrame, desc=1)
    │           │   │   │   └── [1 geometry/asset children: 1 ImageLabel]
    │           │   │   ├── Search (TextBox, desc=1)
    │           │   │   │   └── [1 geometry/asset children: 1 ImageLabel]
    │           │   │   ├── Go (ImageButton, desc=1)
    │           │   │   │   └── [1 geometry/asset children: 1 ImageLabel]
    │           │   │   ├── Loading (ImageLabel)
    │           │   │   ├── ClickBlock (TextButton)
    │           │   │   ├── Page (TextLabel, desc=1)
    │           │   │   │   └── [1 geometry/asset children: 1 ImageLabel]
    │           │   │   ├── Backward (TextButton, desc=1)
    │           │   │   │   └── [1 geometry/asset children: 1 ImageLabel]
    │           │   │   ├── Forward (TextButton, desc=1)
    │           │   │   │   └── [1 geometry/asset children: 1 ImageLabel]
    │           │   │   ├── PerPage (TextBox, desc=1)
    │           │   │   │   └── [1 geometry/asset children: 1 ImageLabel]
    │           │   │   ├── PerPageLab (TextLabel, desc=1)
    │           │   │   │   └── [1 geometry/asset children: 1 ImageLabel]
    │           │   │   ├── TypeList (Frame, desc=9)
    │           │   │   │   └── [5 geometry/asset children: 4 TextButton, 1 ImageLabel]
    │           │   │   ├── LoadingTxt (TextLabel)
    │           │   │   ├── Type (TextButton, desc=1)
    │           │   │   │   └── [1 geometry/asset children: 1 ImageLabel]
    │           │   │   ├── Noone (ImageLabel, desc=2)
    │           │   │   │   └── [2 geometry/asset children: 2 TextLabel]
    │           │   │   ├── Logo (ImageLabel)
    │           │   │   └── Close (TextButton, desc=1)
    │           │   │       └── [1 geometry/asset children: 1 ImageLabel]
    │           │   └── MoreInfo (ImageLabel, desc=21)
    │           │       ├── Display (ImageLabel)
    │           │       ├── Title (TextLabel, desc=1)
    │           │       │   └── [1 geometry/asset children: 1 ImageLabel]
    │           │       ├── Info (TextLabel, desc=1)
    │           │       │   └── [1 geometry/asset children: 1 ImageLabel]
    │           │       ├── Robux (TextButton, desc=1)
    │           │       │   └── [1 geometry/asset children: 1 ImageLabel]
    │           │       ├── Tickets (TextButton, desc=1)
    │           │       │   └── [1 geometry/asset children: 1 ImageLabel]
    │           │       ├── Take (TextButton, desc=1)
    │           │       │   └── [1 geometry/asset children: 1 ImageLabel]
    │           │       ├── Close (TextButton, desc=1)
    │           │       │   └── [1 geometry/asset children: 1 ImageLabel]
    │           │       ├── Sales (TextLabel, desc=1)
    │           │       │   └── [1 geometry/asset children: 1 ImageLabel]
    │           │       ├── Type (TextLabel, desc=1)
    │           │       │   └── [1 geometry/asset children: 1 ImageLabel]
    │           │       ├── Favorited (TextLabel, desc=1)
    │           │       │   └── [1 geometry/asset children: 1 ImageLabel]
    │           │       └── Wear (TextButton, desc=1)
    │           │           └── [1 geometry/asset children: 1 ImageLabel]
    │           └── SRorianBraviary (SurfaceGui, desc=64, scripts=1)
    │               ├── Relay (RemoteFunction)
    │               ├── Transmitter (LocalScript) [DISABLED]
    │               ├── Blank (ImageLabel, desc=3)
    │               │   ├── Display (ImageButton)
    │               │   ├── Title (TextButton)
    │               │   └── Info (TextButton)
    │               ├── Catalog (ImageLabel, desc=35)
    │               │   ├── Area (ScrollingFrame, desc=1)
    │               │   │   └── [1 geometry/asset children: 1 ImageLabel]
    │               │   ├── Search (TextBox, desc=1)
    │               │   │   └── [1 geometry/asset children: 1 ImageLabel]
    │               │   ├── Go (ImageButton, desc=1)
    │               │   │   └── [1 geometry/asset children: 1 ImageLabel]
    │               │   ├── Loading (ImageLabel)
    │               │   ├── ClickBlock (TextButton)
    │               │   ├── Page (TextLabel, desc=1)
    │               │   │   └── [1 geometry/asset children: 1 ImageLabel]
    │               │   ├── Backward (TextButton, desc=1)
    │               │   │   └── [1 geometry/asset children: 1 ImageLabel]
    │               │   ├── Forward (TextButton, desc=1)
    │               │   │   └── [1 geometry/asset children: 1 ImageLabel]
    │               │   ├── PerPage (TextBox, desc=1)
    │               │   │   └── [1 geometry/asset children: 1 ImageLabel]
    │               │   ├── PerPageLab (TextLabel, desc=1)
    │               │   │   └── [1 geometry/asset children: 1 ImageLabel]
    │               │   ├── TypeList (Frame, desc=9)
    │               │   │   └── [5 geometry/asset children: 4 TextButton, 1 ImageLabel]
    │               │   ├── LoadingTxt (TextLabel)
    │               │   ├── Type (TextButton, desc=1)
    │               │   │   └── [1 geometry/asset children: 1 ImageLabel]
    │               │   ├── Noone (ImageLabel, desc=2)
    │               │   │   └── [2 geometry/asset children: 2 TextLabel]
    │               │   └── Logo (ImageLabel)
    │               └── MoreInfo (ImageLabel, desc=21)
    │                   ├── Display (ImageLabel)
    │                   ├── Title (TextLabel, desc=1)
    │                   │   └── [1 geometry/asset children: 1 ImageLabel]
    │                   ├── Info (TextLabel, desc=1)
    │                   │   └── [1 geometry/asset children: 1 ImageLabel]
    │                   ├── Robux (TextButton, desc=1)
    │                   │   └── [1 geometry/asset children: 1 ImageLabel]
    │                   ├── Tickets (TextButton, desc=1)
    │                   │   └── [1 geometry/asset children: 1 ImageLabel]
    │                   ├── Take (TextButton, desc=1)
    │                   │   └── [1 geometry/asset children: 1 ImageLabel]
    │                   ├── Close (TextButton, desc=1)
    │                   │   └── [1 geometry/asset children: 1 ImageLabel]
    │                   ├── Sales (TextLabel, desc=1)
    │                   │   └── [1 geometry/asset children: 1 ImageLabel]
    │                   ├── Type (TextLabel, desc=1)
    │                   │   └── [1 geometry/asset children: 1 ImageLabel]
    │                   ├── Favorited (TextLabel, desc=1)
    │                   │   └── [1 geometry/asset children: 1 ImageLabel]
    │                   └── Wear (TextButton, desc=1)
    │                       └── [1 geometry/asset children: 1 ImageLabel]
    ├── Todo (Folder, desc=3, scripts=3)
    │   ├── Menu Bugs (ModuleScript)
    │   ├── Credits (ModuleScript)
    │   └── UpdateLog (ModuleScript)
    ├── src (Folder, desc=4, scripts=4)
    │   ├── BattleUtilities (ModuleScript)
    │   ├── UsableItemsServer (ModuleScript)
    │   ├── UsableItemsClient (ModuleScript)
    │   └── Assets (ModuleScript)
    ├── Driver (ModuleScript)
    ├── Plugins (ModuleScript, desc=58)
    │   ├── PlayerData (ModuleScript)
    │   ├── DataManager (ModuleScript)
    │   ├── BitBuffer (ModuleScript)
    │   ├── AnimatedSprite (ModuleScript)
    │   ├── BattleGui (ModuleScript, desc=2)
    │   │   ├── MoveAnimations (ModuleScript)
    │   │   └── RemainingPartyGui (ModuleScript)
    │   ├── Fishing (ModuleScript)
    │   ├── NPCChat (ModuleScript, desc=1)
    │   │   └── InanimateInteract (ModuleScript)
    │   ├── Intro (ModuleScript)
    │   ├── Particles (ModuleScript)
    │   ├── RoundedFrame (ModuleScript)
    │   ├── NPC (ModuleScript)
    │   ├── Region (ModuleScript)
    │   ├── Trade (ModuleScript)
    │   ├── MusicManager (ModuleScript)
    │   ├── MarketClient (ModuleScript)
    │   ├── PlayerList (ModuleScript)
    │   ├── PVP (ModuleScript)
    │   ├── RunningShoes (ModuleScript)
    │   ├── Menu (ModuleScript, desc=12)
    │   │   ├── BPShop (ModuleScript)
    │   │   ├── Bag (ModuleScript)
    │   │   ├── Options (ModuleScript, desc=1)
    │   │   │   └── WearableBag (ModuleScript)
    │   │   ├── PC (ModuleScript)
    │   │   ├── Pokedex (ModuleScript)
    │   │   ├── RTD (ModuleScript)
    │   │   ├── RoPowers (ModuleScript)
    │   │   ├── TrainerCard (ModuleScript)
    │   │   ├── Map (ModuleScript)
    │   │   ├── MovesOutsideBattle (ModuleScript)
    │   │   └── Shop (ModuleScript)
    │   ├── TradeMatching (ModuleScript)
    │   ├── Events (ModuleScript)
    │   ├── WalkEvents (ModuleScript)
    │   ├── Chunk (ModuleScript, desc=2)
    │   │   ├── Door (ModuleScript)
    │   │   └── Room (ModuleScript)
    │   ├── ToggleButton (ModuleScript)
    │   ├── Autosave (ModuleScript)
    │   ├── Battle (ModuleScript, desc=9)
    │   │   ├── BattleStartAnims (ModuleScript)
    │   │   ├── Extras (ModuleScript)
    │   │   ├── Pokemon (ModuleScript)
    │   │   ├── Side (ModuleScript)
    │   │   ├── TeamPreview (ModuleScript)
    │   │   ├── Tools (ModuleScript)
    │   │   ├── Sprite (ModuleScript)
    │   │   ├── Actions (ModuleScript)
    │   │   └── Side (ModuleScript)
    │   ├── Rain (ModuleScript)
    │   ├── Dragger (ModuleScript)
    │   ├── TradeGui (ModuleScript)
    │   ├── Pokemon (ModuleScript)
    │   ├── Date (ModuleScript)
    │   └── Hoverboard (ModuleScript)
    ├── OwnerAdmin_Backups (Folder, desc=6, scripts=5)
    │   ├── README (StringValue)
    │   ├── PlayerDataService__ORIGINAL (ModuleScript, desc=1)
    │   │   └── GetShop (ModuleScript)
    │   ├── Misc__ORIGINAL (ModuleScript)
    │   └── Menu_Options__ORIGINAL (ModuleScript, desc=1)
    │       └── WearableBag (ModuleScript)
    ├── Models (Folder, desc=19216, scripts=1)
    │   ├── Kyogre (Model, desc=94)
    │   │   ├── Body (Model, desc=42)
    │   │   │   └── [35 geometry/asset children: 17 Part, 16 UnionOperation, 2 WedgePart]
    │   │   ├── RightArm (Model, desc=19)
    │   │   │   └── [19 geometry/asset children: 17 Part, 2 UnionOperation]
    │   │   ├── LowerJaw (Model, desc=9)
    │   │   │   └── [9 geometry/asset children: 8 UnionOperation, 1 Part]
    │   │   ├── LeftArm (Model, desc=19)
    │   │   │   └── [19 geometry/asset children: 17 Part, 2 UnionOperation]
    │   │   └── [1 leaf primitives: 1 Part]
    │   ├── Rotom (Model, desc=31)
    │   │   └── [17 leaf primitives: 14 Part, 3 UnionOperation]
    │   ├── WearableBags (Folder, desc=34)
    │   │   └── Satchel1.0Right (Model, desc=33)
    │   │       └── [15 geometry/asset children: 13 UnionOperation, 1 Part, 1 Model]
    │   ├── ManaphyEgg (Model, desc=20)
    │   │   └── [10 leaf primitives: 10 Part]
    │   ├── HoneyTeddiursa (Model, desc=67)
    │   │   ├── Right Arm (Model, desc=8)
    │   │   │   └── [4 geometry/asset children: 4 Part]
    │   │   ├── Right Leg (Model, desc=6)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Left Arm (Model, desc=8)
    │   │   │   └── [4 geometry/asset children: 4 Part]
    │   │   ├── Left Leg (Model, desc=6)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Head (Model, desc=30)
    │   │   │   └── [9 geometry/asset children: 4 Model, 3 Part, 2 UnionOperation]
    │   │   └── [2 leaf primitives: 2 Part]
    │   ├── EclipseShip (Model, desc=539)
    │   │   └── [411 leaf primitives: 229 WedgePart, 166 Part, 16 UnionOperation]
    │   ├── DialgaPalkia (Model, desc=704)
    │   │   ├── Dialga (Model, desc=396)
    │   │   │   └── [14 geometry/asset children: 12 Model, 1 Part, 1 AnimationController]
    │   │   ├── Palkia (Model, desc=302)
    │   │   │   └── [14 geometry/asset children: 12 Model, 1 AnimationController, 1 Part]
    │   │   └── Portal (Model, desc=3)
    │   │       └── [2 geometry/asset children: 2 Part]
    │   ├── Shaymin (Model, desc=144)
    │   │   ├── Model-M (Model, desc=8)
    │   │   │   └── [4 geometry/asset children: 4 Part]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [2 geometry/asset children: 2 Part]
    │   │   ├── Model (Model, desc=8)
    │   │   │   └── [8 geometry/asset children: 8 UnionOperation]
    │   │   ├── Model (Model, desc=35)
    │   │   │   └── [2 geometry/asset children: 1 Model, 1 UnionOperation]
    │   │   ├── Model (Model, desc=35)
    │   │   │   └── [2 geometry/asset children: 1 Model, 1 UnionOperation]
    │   │   ├── #InanimateInteract (StringValue)
    │   │   └── [30 leaf primitives: 18 Part, 12 UnionOperation]
    │   ├── BrokenRock (Model, desc=5)
    │   │   └── [5 leaf primitives: 4 UnionOperation, 1 Part]
    │   ├── Snorlax (Model, desc=70)
    │   │   ├── #InanimateInteract (StringValue)
    │   │   └── [37 leaf primitives: 33 Part, 4 UnionOperation]
    │   ├── Thundurus (Model, desc=65)
    │   │   ├── Tail (Model, desc=20)
    │   │   │   └── [20 geometry/asset children: 20 UnionOperation]
    │   │   ├── Right Arm (Model, desc=12)
    │   │   │   └── [2 geometry/asset children: 2 Model]
    │   │   ├── Torso (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 4 UnionOperation]
    │   │   ├── Left Arm (Model, desc=12)
    │   │   │   └── [2 geometry/asset children: 2 Model]
    │   │   ├── Head (Model, desc=11)
    │   │   │   └── [10 geometry/asset children: 7 UnionOperation, 2 MeshPart, 1 Part]
    │   │   └── [1 leaf primitives: 1 MeshPart]
    │   ├── Tornadus (Model, desc=62)
    │   │   ├── Right Arm (Model, desc=12)
    │   │   │   └── [2 geometry/asset children: 2 Model]
    │   │   ├── Left Arm (Model, desc=12)
    │   │   │   └── [2 geometry/asset children: 2 Model]
    │   │   ├── Head (Model, desc=13)
    │   │   │   └── [11 geometry/asset children: 7 UnionOperation, 2 MeshPart, 2 Part]
    │   │   ├── Tail (Model, desc=15)
    │   │   │   └── [14 geometry/asset children: 13 UnionOperation, 1 Part]
    │   │   ├── Torso (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 4 UnionOperation]
    │   │   └── [1 leaf primitives: 1 MeshPart]
    │   ├── BattleScenes (Folder, desc=16020, scripts=1)
    │   │   ├── Gym2 (Model, desc=209)
    │   │   │   └── [111 geometry/asset children: 101 Part, 5 UnionOperation, 3 WedgePart, 2 MeshPart]
    │   │   ├── CliffsDay (Model, desc=77)
    │   │   │   └── [54 geometry/asset children: 25 Part, 15 MeshPart, 14 UnionOperation]
    │   │   ├── EclipseParkDay (Model, desc=967)
    │   │   │   └── [563 geometry/asset children: 303 Part, 229 WedgePart, 31 UnionOperation]
    │   │   ├── FishingNight (Model, desc=92)
    │   │   │   └── [56 geometry/asset children: 40 Part, 13 UnionOperation, 3 MeshPart]
    │   │   ├── HauntedMansion (Model, desc=154)
    │   │   │   └── [89 geometry/asset children: 80 Part, 7 WedgePart, 2 UnionOperation]
    │   │   ├── BeachDay (Model, desc=168)
    │   │   │   └── [129 geometry/asset children: 95 Part, 32 UnionOperation, 2 MeshPart]
    │   │   ├── DesertNight (Model, desc=60)
    │   │   │   └── [43 geometry/asset children: 21 Part, 14 MeshPart, 8 UnionOperation]
    │   │   ├── Graveyard (Model, desc=73)
    │   │   │   └── [54 geometry/asset children: 43 Part, 9 UnionOperation, 2 WedgePart]
    │   │   ├── SewerDouble (Model, desc=148)
    │   │   │   └── [88 geometry/asset children: 77 Part, 8 WedgePart, 3 UnionOperation]
    │   │   ├── Porygon (Model, desc=90)
    │   │   │   └── [47 geometry/asset children: 43 Part, 2 MeshPart, 2 UnionOperation]
    │   │   ├── FishingDay (Model, desc=84)
    │   │   │   └── [52 geometry/asset children: 36 Part, 13 UnionOperation, 3 MeshPart]
    │   │   ├── DoubleNight (Model, desc=134)
    │   │   │   └── [85 geometry/asset children: 50 Part, 18 MeshPart, 17 UnionOperation]
    │   │   ├── NatureDen (Model, desc=294)
    │   │   │   └── [215 geometry/asset children: 130 Part, 75 WedgePart, 6 UnionOperation, 4 MeshPart]
    │   │   ├── SawMill (Model, desc=85)
    │   │   │   └── [58 geometry/asset children: 52 Part, 6 UnionOperation]
    │   │   ├── LavaCave (Model, desc=58)
    │   │   │   └── [34 geometry/asset children: 26 Part, 8 UnionOperation]
    │   │   ├── SafariDay (Model, desc=54)
    │   │   │   └── [39 geometry/asset children: 37 Part, 2 UnionOperation]
    │   │   ├── SpiritombWell (Model, desc=76)
    │   │   │   └── [50 geometry/asset children: 35 Part, 10 MeshPart, 3 UnionOperation, 2 WedgePart]
    │   │   ├── DoubleTest (Model, desc=21)
    │   │   │   └── [11 geometry/asset children: 10 Part, 1 UnionOperation]
    │   │   ├── FlowersNight (Model, desc=312)
    │   │   │   └── [214 geometry/asset children: 115 Part, 99 UnionOperation]
    │   │   ├── CoreRoom (Model, desc=226)
    │   │   │   └── [172 geometry/asset children: 160 Part, 8 UnionOperation, 4 WedgePart]
    │   │   ├── EclipseParkNight (Model, desc=967)
    │   │   │   └── [563 geometry/asset children: 303 Part, 229 WedgePart, 31 UnionOperation]
    │   │   ├── Forest1 (Model, desc=40)
    │   │   │   └── [28 geometry/asset children: 20 Part, 8 UnionOperation]
    │   │   ├── Gym3 (Model, desc=101)
    │   │   │   └── [66 geometry/asset children: 61 Part, 5 UnionOperation]
    │   │   ├── Rt14Ice (Model, desc=102)
    │   │   │   └── [96 geometry/asset children: 82 Part, 12 UnionOperation, 2 WedgePart]
    │   │   ├── WorkDay (Model, desc=1151)
    │   │   │   └── [23 geometry/asset children: 15 Part, 4 Model, 2 TrussPart, 2 UnionOperation]
    │   │   ├── DrifWindmill (Model, desc=72)
    │   │   │   └── [67 geometry/asset children: 64 Part, 3 UnionOperation]
    │   │   ├── FlowersDay (Model, desc=308)
    │   │   │   └── [211 geometry/asset children: 113 Part, 98 UnionOperation]
    │   │   ├── TrashNight (Model, desc=388)
    │   │   │   └── [256 geometry/asset children: 207 Part, 29 WedgePart, 20 UnionOperation]
    │   │   ├── TrashDay (Model, desc=384)
    │   │   │   └── [253 geometry/asset children: 203 Part, 29 WedgePart, 20 UnionOperation, 1 Humanoid]
    │   │   ├── CragonosMines (Model, desc=225)
    │   │   │   └── [157 geometry/asset children: 139 Part, 8 CornerWedgePart, 8 WedgePart, 2 UnionOperation]
    │   │   ├── Lab (Model, desc=170)
    │   │   │   └── [123 geometry/asset children: 121 Part, 2 UnionOperation]
    │   │   ├── Gym4 (Model, desc=572)
    │   │   │   └── [322 geometry/asset children: 252 Part, 40 WedgePart, 30 UnionOperation]
    │   │   ├── Sewer (Model, desc=124)
    │   │   │   └── [76 geometry/asset children: 65 Part, 8 WedgePart, 3 UnionOperation]
    │   │   ├── SwampNight (Model, desc=127)
    │   │   │   └── [49 geometry/asset children: 31 Part, 12 MeshPart, 3 Model, 3 UnionOperation]
    │   │   ├── RouteNight (Model, desc=104)
    │   │   │   └── [71 geometry/asset children: 44 Part, 15 UnionOperation, 12 MeshPart]
    │   │   ├── SwampDay (Model, desc=116)
    │   │   │   └── [45 geometry/asset children: 27 Part, 12 MeshPart, 3 Model, 3 UnionOperation]
    │   │   ├── Rt14Ruins (Model, desc=656)
    │   │   │   └── [393 geometry/asset children: 306 Part, 58 WedgePart, 24 UnionOperation, 3 MeshPart, 2 NumberValue]
    │   │   ├── SnowDay (Model, desc=79)
    │   │   │   └── [49 geometry/asset children: 24 WedgePart, 14 Part, 8 Model, 3 UnionOperation]
    │   │   ├── CliffsNight (Model, desc=83)
    │   │   │   └── [58 geometry/asset children: 29 Part, 15 MeshPart, 14 UnionOperation]
    │   │   ├── VicBattle (Model, desc=775)
    │   │   │   └── [432 geometry/asset children: 399 Part, 16 UnionOperation, 13 MeshPart, 4 WedgePart]
    │   │   ├── DesertCastleRuins (Model, desc=59)
    │   │   │   └── [49 geometry/asset children: 30 Part, 10 UnionOperation, 9 MeshPart]
    │   │   ├── Gym5 (Model, desc=82)
    │   │   │   └── [58 geometry/asset children: 55 Part, 3 UnionOperation]
    │   │   ├── BeachNight (Model, desc=177)
    │   │   │   └── [134 geometry/asset children: 100 Part, 32 UnionOperation, 2 MeshPart]
    │   │   ├── ArediaDay (Model, desc=454)
    │   │   │   └── [284 geometry/asset children: 233 Part, 37 MeshPart, 14 UnionOperation]
    │   │   ├── ArediaNight (Model, desc=455)
    │   │   │   └── [285 geometry/asset children: 234 Part, 37 MeshPart, 14 UnionOperation]
    │   │   ├── UnownRuins (Model, desc=192)
    │   │   │   └── [142 geometry/asset children: 107 Part, 24 WedgePart, 11 UnionOperation]
    │   │   ├── DoubleDay (Model, desc=132)
    │   │   │   └── [84 geometry/asset children: 50 Part, 18 MeshPart, 16 UnionOperation]
    │   │   ├── BioCave (Model, desc=85)
    │   │   │   └── [59 geometry/asset children: 35 Part, 18 UnionOperation, 6 MeshPart]
    │   │   ├── SafariNight (Model, desc=55)
    │   │   │   └── [40 geometry/asset children: 38 Part, 2 UnionOperation]
    │   │   ├── CrystalCave (Model, desc=65)
    │   │   │   └── [48 geometry/asset children: 21 Part, 17 UnionOperation, 9 MeshPart, 1 WedgePart]
    │   │   ├── WorkNight (Model, desc=1152)
    │   │   │   └── [24 geometry/asset children: 16 Part, 4 Model, 2 UnionOperation, 2 TrussPart]
    │   │   ├── RouteDay (Model, desc=97)
    │   │   │   └── [67 geometry/asset children: 40 Part, 15 UnionOperation, 12 MeshPart]
    │   │   ├── Jirachi (Model, desc=201)
    │   │   │   └── [135 geometry/asset children: 92 Part, 41 WedgePart, 2 UnionOperation]
    │   │   ├── SnowNight (Model, desc=82)
    │   │   │   └── [51 geometry/asset children: 24 WedgePart, 16 Part, 8 Model, 3 UnionOperation]
    │   │   ├── Gym6 (Model, desc=253)
    │   │   │   └── [219 geometry/asset children: 206 Part, 12 UnionOperation, 1 MeshPart]
    │   │   ├── Gym7 (Model, desc=36)
    │   │   │   └── [21 geometry/asset children: 12 UnionOperation, 8 Part, 1 Model]
    │   │   ├── TECave (Model, desc=15)
    │   │   │   └── [9 geometry/asset children: 8 Part, 1 UnionOperation]
    │   │   ├── DesertDay (Model, desc=57)
    │   │   │   └── [41 geometry/asset children: 19 Part, 14 MeshPart, 8 UnionOperation]
    │   │   ├── Bridge (Model, desc=1536)
    │   │   │   └── [767 geometry/asset children: 737 Part, 20 Model, 8 WedgePart, 2 UnionOperation]
    │   │   ├── Gym8 (Model, desc=166)
    │   │   │   └── [34 geometry/asset children: 21 Part, 8 UnionOperation, 5 Model]
    │   │   ├── SecretLab (Model, desc=639)
    │   │   │   └── [194 geometry/asset children: 137 Part, 33 Model, 22 TrussPart, 2 UnionOperation]
    │   │   └── Gym1 (Model, desc=42, scripts=1)
    │   │       ├── Union (UnionOperation, desc=1, scripts=1)
    │   │       │   └── Script (Script)
    │   │       └── [34 geometry/asset children: 31 Part, 3 UnionOperation]
    │   ├── Diancie (Model, desc=55)
    │   │   ├── #InanimateInteract (StringValue)
    │   │   └── [37 leaf primitives: 17 Part, 13 UnionOperation, 7 MeshPart]
    │   ├── Raikou (Model, desc=273)
    │   │   ├── BackLegtLeg (Model, desc=11)
    │   │   │   └── [5 geometry/asset children: 4 UnionOperation, 1 Part]
    │   │   ├── FrontRightLeg (Model, desc=14)
    │   │   │   └── [7 geometry/asset children: 7 UnionOperation]
    │   │   ├── Tail (Model, desc=37)
    │   │   │   └── [13 geometry/asset children: 12 Part, 1 MeshPart]
    │   │   ├── BackRightLeg (Model, desc=14)
    │   │   │   └── [6 geometry/asset children: 4 UnionOperation, 2 Part]
    │   │   ├── Torso (Model, desc=25)
    │   │   │   └── [10 geometry/asset children: 8 UnionOperation, 2 MeshPart]
    │   │   ├── Head (Model, desc=90)
    │   │   │   └── [36 geometry/asset children: 19 Part, 15 UnionOperation, 2 MeshPart]
    │   │   ├── FrontLeftLeg (Model, desc=14)
    │   │   │   └── [7 geometry/asset children: 7 UnionOperation]
    │   │   ├── FrontRightPaw (Model, desc=7)
    │   │   │   └── [4 geometry/asset children: 4 UnionOperation]
    │   │   ├── FrontLeftPaw (Model, desc=7)
    │   │   │   └── [4 geometry/asset children: 4 UnionOperation]
    │   │   ├── BackRightPaw (Model, desc=7)
    │   │   │   └── [4 geometry/asset children: 4 UnionOperation]
    │   │   ├── BackLeftPaw (Model, desc=7)
    │   │   │   └── [4 geometry/asset children: 4 UnionOperation]
    │   │   ├── FrontRightArm (Model, desc=5)
    │   │   │   └── [2 geometry/asset children: 1 Part, 1 UnionOperation]
    │   │   ├── FrontLeftArm (Model, desc=5)
    │   │   │   └── [2 geometry/asset children: 1 Part, 1 UnionOperation]
    │   │   ├── BackRightArm (Model, desc=6)
    │   │   │   └── [2 geometry/asset children: 2 Part]
    │   │   ├── BackLeftArm (Model, desc=6)
    │   │   │   └── [2 geometry/asset children: 2 Part]
    │   │   ├── AnimationController (AnimationController)
    │   │   └── [1 leaf primitives: 1 Part]
    │   ├── Entei (Model, desc=105)
    │   │   ├── FrontLeftThigh (Model, desc=4)
    │   │   │   └── [2 geometry/asset children: 2 UnionOperation]
    │   │   ├── BackLeftThigh (Model, desc=4)
    │   │   │   └── [2 geometry/asset children: 2 UnionOperation]
    │   │   ├── Torso (Model, desc=14)
    │   │   │   └── [5 geometry/asset children: 3 UnionOperation, 2 MeshPart]
    │   │   ├── FrontLeftLeg (Model, desc=6)
    │   │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 MeshPart]
    │   │   ├── BackRightThigh (Model, desc=4)
    │   │   │   └── [2 geometry/asset children: 2 UnionOperation]
    │   │   ├── FrontRightThigh (Model, desc=4)
    │   │   │   └── [2 geometry/asset children: 2 UnionOperation]
    │   │   ├── BackLeftPaw (Model, desc=3)
    │   │   │   └── [2 geometry/asset children: 2 UnionOperation]
    │   │   ├── FrontRightLeg (Model, desc=6)
    │   │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 MeshPart]
    │   │   ├── BackRightPaw (Model, desc=3)
    │   │   │   └── [2 geometry/asset children: 2 UnionOperation]
    │   │   ├── BackLeftLeg (Model, desc=4)
    │   │   │   └── [2 geometry/asset children: 1 UnionOperation, 1 MeshPart]
    │   │   ├── BackRightLeg (Model, desc=4)
    │   │   │   └── [2 geometry/asset children: 1 UnionOperation, 1 MeshPart]
    │   │   ├── Head (Model, desc=26)
    │   │   │   └── [11 geometry/asset children: 6 UnionOperation, 4 MeshPart, 1 Model]
    │   │   ├── FrontRightPaw (Model, desc=3)
    │   │   │   └── [2 geometry/asset children: 2 UnionOperation]
    │   │   ├── FrontLeftPaw (Model, desc=3)
    │   │   │   └── [2 geometry/asset children: 2 UnionOperation]
    │   │   ├── AnimationController (AnimationController)
    │   │   └── [1 leaf primitives: 1 Part]
    │   ├── Suicune (Model, desc=183)
    │   │   ├── FrontRightThigh (Model, desc=2)
    │   │   │   └── [1 geometry/asset children: 1 UnionOperation]
    │   │   ├── FrontRightPaw (Model, desc=1)
    │   │   │   └── [1 geometry/asset children: 1 UnionOperation]
    │   │   ├── FrontRightLeg (Model, desc=4)
    │   │   │   └── [2 geometry/asset children: 2 UnionOperation]
    │   │   ├── FrontLeftThigh (Model, desc=2)
    │   │   │   └── [1 geometry/asset children: 1 UnionOperation]
    │   │   ├── FrontLeftPaw (Model, desc=1)
    │   │   │   └── [1 geometry/asset children: 1 UnionOperation]
    │   │   ├── FrontLeftLeg (Model, desc=4)
    │   │   │   └── [2 geometry/asset children: 2 UnionOperation]
    │   │   ├── Tail (Model, desc=98)
    │   │   │   └── [33 geometry/asset children: 33 Part]
    │   │   ├── Torso (Model, desc=25)
    │   │   │   └── [8 geometry/asset children: 3 UnionOperation, 3 Part, 2 MeshPart]
    │   │   ├── BackRightPaw (Model, desc=1)
    │   │   │   └── [1 geometry/asset children: 1 UnionOperation]
    │   │   ├── BackRightThigh (Model, desc=4)
    │   │   │   └── [2 geometry/asset children: 2 UnionOperation]
    │   │   ├── BackRightLeg (Model, desc=2)
    │   │   │   └── [1 geometry/asset children: 1 UnionOperation]
    │   │   ├── Head (Model, desc=14)
    │   │   │   └── [6 geometry/asset children: 3 Part, 3 UnionOperation]
    │   │   ├── BackLeftLeg (Model, desc=2)
    │   │   │   └── [1 geometry/asset children: 1 UnionOperation]
    │   │   ├── BackLeftThigh (Model, desc=4)
    │   │   │   └── [2 geometry/asset children: 2 UnionOperation]
    │   │   ├── BackLeftFoot (Model, desc=1)
    │   │   │   └── [1 geometry/asset children: 1 UnionOperation]
    │   │   ├── AnimationController (AnimationController)
    │   │   └── [1 leaf primitives: 1 Part]
    │   ├── Heatran (Model, desc=115)
    │   │   ├── FrontRightLeg (Model, desc=12)
    │   │   │   └── [6 geometry/asset children: 5 UnionOperation, 1 Part]
    │   │   ├── BackLeftLeg (Model, desc=14)
    │   │   │   └── [7 geometry/asset children: 6 UnionOperation, 1 Part]
    │   │   ├── BackRightLeg (Model, desc=12)
    │   │   │   └── [6 geometry/asset children: 5 UnionOperation, 1 Part]
    │   │   ├── FrontLeftLeg (Model, desc=14)
    │   │   │   └── [7 geometry/asset children: 6 UnionOperation, 1 Part]
    │   │   ├── Torso-Head (Model, desc=38)
    │   │   │   └── [17 geometry/asset children: 17 UnionOperation]
    │   │   ├── Jaw (Model, desc=4)
    │   │   │   └── [2 geometry/asset children: 1 UnionOperation, 1 Part]
    │   │   ├── BackLeftArm (Model, desc=2)
    │   │   │   └── [1 geometry/asset children: 1 UnionOperation]
    │   │   ├── BackRightArm (Model, desc=2)
    │   │   │   └── [1 geometry/asset children: 1 UnionOperation]
    │   │   ├── FrontLeftArm (Model, desc=2)
    │   │   │   └── [1 geometry/asset children: 1 UnionOperation]
    │   │   ├── FrontRightArm (Model, desc=2)
    │   │   │   └── [1 geometry/asset children: 1 UnionOperation]
    │   │   ├── AnimationController (AnimationController)
    │   │   └── [1 leaf primitives: 1 Part]
    │   ├── Victini (Model, desc=48)
    │   │   ├── Eyes (Model, desc=7)
    │   │   │   └── [5 geometry/asset children: 3 UnionOperation, 2 Part]
    │   │   ├── RightArm (Model, desc=7)
    │   │   │   └── [6 geometry/asset children: 5 UnionOperation, 1 Part]
    │   │   ├── Mouth (Model, desc=6)
    │   │   │   └── [6 geometry/asset children: 6 UnionOperation]
    │   │   ├── LeftArm (Model, desc=7)
    │   │   │   └── [6 geometry/asset children: 5 UnionOperation, 1 Part]
    │   │   └── [13 leaf primitives: 8 UnionOperation, 5 Part]
    │   ├── Landorus (Model, desc=51)
    │   │   ├── #InanimateInteract (StringValue)
    │   │   └── [46 leaf primitives: 39 UnionOperation, 4 Part, 3 MeshPart]
    │   ├── Hoverboards (Folder, desc=402)
    │   │   ├── Basic Black (Model, desc=3)
    │   │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
    │   │   ├── Basic Blue (Model, desc=3)
    │   │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
    │   │   ├── Basic Green (Model, desc=3)
    │   │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
    │   │   ├── Basic Grey (Model, desc=3)
    │   │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
    │   │   ├── Basic Pink (Model, desc=3)
    │   │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
    │   │   ├── Basic Red (Model, desc=3)
    │   │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
    │   │   ├── Basic White (Model, desc=3)
    │   │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
    │   │   ├── Basic Yellow (Model, desc=3)
    │   │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
    │   │   ├── Banana (Model, desc=6)
    │   │   │   └── [4 geometry/asset children: 3 Part, 1 Model]
    │   │   ├── Jetstream (Model, desc=35)
    │   │   │   └── [33 geometry/asset children: 24 Part, 5 UnionOperation, 4 WedgePart]
    │   │   ├── Lavaboard (Model, desc=21)
    │   │   │   └── [21 geometry/asset children: 14 Part, 5 UnionOperation, 2 WedgePart]
    │   │   ├── Noob (Model, desc=12)
    │   │   │   └── [4 geometry/asset children: 3 Part, 1 Model]
    │   │   ├── Dual Blade (Model, desc=38)
    │   │   │   └── [28 geometry/asset children: 16 Part, 8 WedgePart, 4 UnionOperation]
    │   │   ├── Spear (Model, desc=72)
    │   │   │   └── [40 geometry/asset children: 34 Part, 5 UnionOperation, 1 WedgePart]
    │   │   ├── Watermelon (Model, desc=95)
    │   │   │   └── [18 geometry/asset children: 13 Part, 2 WedgePart, 2 Model, 1 UnionOperation]
    │   │   └── Winter Storm (Model, desc=83)
    │   │       └── [22 geometry/asset children: 15 Part, 4 WedgePart, 2 Model, 1 UnionOperation]
    │   ├── Cresselia (Model, desc=46)
    │   │   ├── #InanimateInteract (StringValue)
    │   │   └── [23 leaf primitives: 23 Part]
    │   └── Mew (Model, desc=60)
    │       └── [30 leaf primitives: 30 Part]
    ├── SubContexts (Folder, desc=10813, scripts=3)
    │   ├── Colosseum (Folder, desc=8057, scripts=2)
    │   │   ├── Skybox (Sky)
    │   │   ├── DoubleFields (Folder, desc=2599)
    │   │   │   └── [9 geometry/asset children: 9 Model]
    │   │   ├── SingleFields (Folder, desc=3472)
    │   │   │   └── [14 geometry/asset children: 14 Model]
    │   │   ├── Old2v2Board (Model, desc=18)
    │   │   │   └── [16 geometry/asset children: 16 Part]
    │   │   ├── WorldModel (Model, desc=1868)
    │   │   │   └── [1270 geometry/asset children: 1118 Part, 67 UnionOperation, 59 WedgePart, 26 Model]
    │   │   └── chunk (Model, desc=94, scripts=2)
    │   │       ├── info (Model, desc=15, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │       ├── shop_info (Model, desc=15, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │       └── [4 geometry/asset children: 4 Model]
    │   └── Resort (Folder, desc=2754, scripts=1)
    │       ├── chunk (Model, desc=2)
    │       │   └── [1 geometry/asset children: 1 Model]
    │       ├── Skybox (Sky)
    │       └── WorldModel (Model, desc=2749, scripts=1)
    │           ├── Hatch (Model, desc=10, scripts=1)
    │           │   ├── Control (Script)
    │           │   ├── HatchButtonClicked (RemoteEvent)
    │           │   └── [6 geometry/asset children: 6 Part]
    │           └── [938 geometry/asset children: 791 Part, 84 Model, 50 WedgePart, 7 UnionOperation, 6 CornerWedgePart]
    ├── _LEGACY_MAP_BACKUP (Folder, desc=9303, scripts=18)
    │   ├── MapChunks_chunk1 (Model, desc=2871, scripts=5)
    │   │   ├── TheBronzeBrick (Model, desc=14)
    │   │   │   └── [13 geometry/asset children: 11 UnionOperation, 2 Part]
    │   │   ├── nutty (Model, desc=15, scripts=1)
    │   │   │   ├── Interact (ModuleScript)
    │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   ├── Bug Catcher (Model, desc=17)
    │   │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
    │   │   ├── Camper (Model, desc=17)
    │   │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
    │   │   ├── Picnicker (Model, desc=17)
    │   │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
    │   │   ├── #Item (Model, desc=5)
    │   │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
    │   │   ├── MGrass (Model, desc=8)
    │   │   │   └── [8 geometry/asset children: 8 Part]
    │   │   ├── Lightpost (Model, desc=56)
    │   │   │   └── [13 geometry/asset children: 8 Part, 5 Model]
    │   │   ├── Door (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
    │   │   ├── HealGuy (Model, desc=16)
    │   │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   ├── purp (Model, desc=15, scripts=1)
    │   │   │   ├── Interact (ModuleScript)
    │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   ├── Grass (Model, desc=894)
    │   │   │   └── [447 geometry/asset children: 447 Part]
    │   │   ├── Door (Model, desc=12)
    │   │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
    │   │   ├── Door (Model, desc=12)
    │   │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
    │   │   ├── Door (Model, desc=12)
    │   │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
    │   │   ├── Model (Model, desc=1618)
    │   │   │   └── [393 geometry/asset children: 318 Part, 72 Model, 2 WedgePart, 1 UnionOperation]
    │   │   ├── Door (Model, desc=12)
    │   │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
    │   │   ├── Door (Model, desc=12)
    │   │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
    │   │   ├── HackableShrubbery (Model, desc=10)
    │   │   │   └── [5 geometry/asset children: 2 Part, 1 StringValue, 1 Model, 1 UnionOperation]
    │   │   ├── HackableShrubbery (Model, desc=10)
    │   │   │   └── [5 geometry/asset children: 2 Part, 1 StringValue, 1 Model, 1 UnionOperation]
    │   │   ├── #Item (Model, desc=5)
    │   │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
    │   │   ├── EclipseGrunt1 (Model, desc=15, scripts=1)
    │   │   │   ├── Interact (ModuleScript)
    │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   ├── EclipseGrunt2 (Model, desc=15, scripts=1)
    │   │   │   ├── Interact (ModuleScript)
    │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   ├── cmpr (Model, desc=17, scripts=1)
    │   │   │   ├── Interact (ModuleScript)
    │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   ├── AurS (Model, desc=16)
    │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   └── [2 leaf primitives: 2 Part]
    │   ├── MapChunks_chunk2 (Model, desc=3699, scripts=7)
    │   │   ├── Model (Model, desc=5)
    │   │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
    │   │   ├── Model (Model, desc=9)
    │   │   │   └── [9 geometry/asset children: 9 Part]
    │   │   ├── #Item (Model, desc=5)
    │   │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=5)
    │   │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Gate (Model, desc=144)
    │   │   │   └── [134 geometry/asset children: 113 Part, 20 WedgePart, 1 Model]
    │   │   ├── Door (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=5)
    │   │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=22)
    │   │   │   └── [15 geometry/asset children: 15 Part]
    │   │   ├── Model (Model, desc=5)
    │   │   │   └── [3 geometry/asset children: 3 Part]
    │   │   ├── Model (Model, desc=22)
    │   │   │   └── [15 geometry/asset children: 15 Part]
    │   │   ├── Model (Model, desc=22)
    │   │   │   └── [15 geometry/asset children: 15 Part]
    │   │   ├── Model (Model, desc=22)
    │   │   │   └── [15 geometry/asset children: 15 Part]
    │   │   ├── Model (Model, desc=6)
    │   │   │   └── [3 geometry/asset children: 3 Part]
    │   │   ├── Model (Model, desc=22)
    │   │   │   └── [15 geometry/asset children: 15 Part]
    │   │   ├── Model (Model, desc=22)
    │   │   │   └── [15 geometry/asset children: 15 Part]
    │   │   ├── Lass (Model, desc=15)
    │   │   │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
    │   │   ├── becky (Model, desc=15, scripts=1)
    │   │   │   ├── Interact (ModuleScript)
    │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   ├── Picnicker (Model, desc=17)
    │   │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
    │   │   ├── britney (Model, desc=17, scripts=1)
    │   │   │   ├── Interact (ModuleScript)
    │   │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   ├── Student (Model, desc=17)
    │   │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
    │   │   ├── #Item (Model, desc=5)
    │   │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
    │   │   ├── #Item (Model, desc=5)
    │   │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
    │   │   ├── Model (Model, desc=28)
    │   │   │   └── [28 geometry/asset children: 28 Part]
    │   │   ├── Fences (Model, desc=193)
    │   │   │   └── [193 geometry/asset children: 193 UnionOperation]
    │   │   ├── Model (Model, desc=18)
    │   │   │   └── [9 geometry/asset children: 9 Part]
    │   │   ├── Model (Model, desc=73)
    │   │   │   └── [73 geometry/asset children: 73 Part]
    │   │   ├── Model (Model, desc=18)
    │   │   │   └── [9 geometry/asset children: 9 Part]
    │   │   ├── Model (Model, desc=9)
    │   │   │   └── [9 geometry/asset children: 9 Part]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=5)
    │   │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=22)
    │   │   │   └── [15 geometry/asset children: 15 Part]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Door (Model, desc=11)
    │   │   │   └── [7 geometry/asset children: 6 Part, 1 StringValue]
    │   │   ├── Model (Model, desc=11)
    │   │   │   └── [9 geometry/asset children: 9 Part]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=11)
    │   │   │   └── [9 geometry/asset children: 9 Part]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=11)
    │   │   │   └── [9 geometry/asset children: 9 Part]
    │   │   ├── Door (Model, desc=12)
    │   │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=11)
    │   │   │   └── [9 geometry/asset children: 9 Part]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── fancypants (Model, desc=21, scripts=1)
    │   │   │   ├── Interact (ModuleScript)
    │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   ├── Bug Catcher (Model, desc=17)
    │   │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
    │   │   ├── Construction (Model, desc=37)
    │   │   │   └── [6 geometry/asset children: 4 Part, 2 Model]
    │   │   ├── Camper (Model, desc=17)
    │   │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
    │   │   ├── rockclimbinfo (Model, desc=15, scripts=1)
    │   │   │   ├── Interact (ModuleScript)
    │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   ├── WorkerBob (Model, desc=15, scripts=1)
    │   │   │   ├── Interact (ModuleScript)
    │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   ├── #Item (Model, desc=5)
    │   │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
    │   │   ├── fancyshorts (Model, desc=22, scripts=1)
    │   │   │   ├── Interact (ModuleScript)
    │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
    │   │   ├── Model (Model, desc=57)
    │   │   │   └── [57 geometry/asset children: 36 WedgePart, 21 Part]
    │   │   ├── Model (Model, desc=44)
    │   │   │   └── [44 geometry/asset children: 44 Part]
    │   │   ├── RockClimb (Model, desc=26)
    │   │   │   └── [14 geometry/asset children: 13 Part, 1 StringValue]
    │   │   ├── Model (Model, desc=5)
    │   │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Door (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Grass (Model, desc=1034)
    │   │   │   └── [517 geometry/asset children: 517 Part]
    │   │   ├── Model (Model, desc=17)
    │   │   │   └── [17 geometry/asset children: 17 Part]
    │   │   ├── MGrass (Model, desc=10)
    │   │   │   └── [10 geometry/asset children: 10 Part]
    │   │   ├── Door (Model, desc=12)
    │   │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
    │   │   ├── Model (Model, desc=12)
    │   │   │   └── [12 geometry/asset children: 10 Part, 2 WedgePart]
    │   │   ├── Door (Model, desc=12)
    │   │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
    │   │   ├── pcinfo (Model, desc=24, scripts=1)
    │   │   │   ├── Interact (ModuleScript)
    │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   ├── Model (Model, desc=44)
    │   │   │   └── [44 geometry/asset children: 44 Part]
    │   │   ├── Model (Model, desc=61)
    │   │   │   └── [61 geometry/asset children: 41 WedgePart, 20 Part]
    │   │   ├── Model (Model, desc=5)
    │   │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Pokemon Center (Model, desc=116)
    │   │   │   └── [116 geometry/asset children: 78 Part, 36 WedgePart, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=11)
    │   │   │   └── [9 geometry/asset children: 9 Part]
    │   │   ├── Door (Model, desc=12)
    │   │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=12)
    │   │   │   └── [12 geometry/asset children: 10 Part, 2 WedgePart]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=17)
    │   │   │   └── [17 geometry/asset children: 17 Part]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=11)
    │   │   │   └── [9 geometry/asset children: 9 Part]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Gate (Model, desc=144)
    │   │   │   └── [134 geometry/asset children: 113 Part, 20 WedgePart, 1 Model]
    │   │   ├── Door (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
    │   │   ├── Model (Model, desc=8)
    │   │   │   └── [8 geometry/asset children: 7 Part, 1 WedgePart]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── #Item (Model, desc=5)
    │   │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   ├── Model (Model, desc=4)
    │   │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
    │   │   └── [650 leaf primitives: 605 Part, 44 WedgePart, 1 CornerWedgePart]
    │   └── Indoors_chunk1 (Folder, desc=2730, scripts=6)
    │       ├── randomhome2 (Model, desc=416, scripts=2)
    │       │   ├── Old Lady (Model, desc=23, scripts=1)
    │       │   │   ├── Interact (ModuleScript)
    │       │   │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 BodyColors, 1 Pants, 1 Shirt]
    │       │   ├── Old Dude (Model, desc=24, scripts=1)
    │       │   │   ├── Interact (ModuleScript)
    │       │   │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 BodyColors]
    │       │   └── [41 geometry/asset children: 31 Part, 10 Model]
    │       ├── lab (Model, desc=555, scripts=1)
    │       │   ├── nerd (Model, desc=17, scripts=1)
    │       │   │   ├── Interact (ModuleScript)
    │       │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │       │   └── [59 geometry/asset children: 44 Part, 14 Model, 1 UnionOperation]
    │       ├── friendhomef2 (Model, desc=322)
    │       │   └── [38 geometry/asset children: 29 Part, 9 Model]
    │       ├── yourhomef1 (Model, desc=331)
    │       │   └── [68 geometry/asset children: 57 Part, 9 Model, 2 WedgePart]
    │       ├── friendhomef1 (Model, desc=388, scripts=1)
    │       │   ├── jakeypops (Model, desc=23, scripts=1)
    │       │   │   ├── Interact (ModuleScript)
    │       │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │       │   └── [92 geometry/asset children: 81 Part, 8 Model, 2 WedgePart, 1 UnionOperation]
    │       ├── yourhomef2 (Model, desc=292)
    │       │   └── [15 geometry/asset children: 8 Model, 7 Part]
    │       └── randomhome1 (Model, desc=419, scripts=2)
    │           ├── shoo gurl (Model, desc=15, scripts=1)
    │           │   ├── Interact (ModuleScript)
    │           │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │           ├── i-fedor-ya (Model, desc=17, scripts=1)
    │           │   ├── Interact (ModuleScript)
    │           │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │           └── [25 geometry/asset children: 14 Part, 11 Model]
    ├── Indoors (Folder, desc=46682, scripts=135)
    │   ├── world (Folder, desc=4891, scripts=32)
    │   │   ├── Gate1 (Model, desc=209, scripts=2)
    │   │   │   ├── info (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── dude (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [57 geometry/asset children: 53 Part, 4 Model]
    │   │   ├── Gate3 (Model, desc=218, scripts=2)
    │   │   │   ├── info (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── harry (Model, desc=24, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [57 geometry/asset children: 53 Part, 4 Model]
    │   │   ├── Gate4 (Model, desc=218, scripts=2)
    │   │   │   ├── info (Model, desc=24, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── kunstrukchin (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   └── [57 geometry/asset children: 53 Part, 4 Model]
    │   │   ├── Gate6 (Model, desc=193, scripts=1)
    │   │   │   ├── info (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [57 geometry/asset children: 53 Part, 4 Model]
    │   │   ├── Gate5 (Model, desc=226, scripts=3)
    │   │   │   ├── info (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── gramps (Model, desc=16, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   ├── grannyvacation (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
    │   │   │   └── [57 geometry/asset children: 53 Part, 4 Model]
    │   │   ├── Gate7 (Model, desc=193, scripts=1)
    │   │   │   ├── info (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [57 geometry/asset children: 53 Part, 4 Model]
    │   │   ├── Gate8 (Model, desc=193, scripts=1)
    │   │   │   ├── info (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [57 geometry/asset children: 53 Part, 4 Model]
    │   │   ├── Gate9 (Model, desc=193, scripts=1)
    │   │   │   ├── info (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [57 geometry/asset children: 53 Part, 4 Model]
    │   │   ├── PokeCenter (Model, desc=387)
    │   │   │   └── [146 geometry/asset children: 126 Part, 13 Model, 7 UnionOperation]
    │   │   ├── Gate14 (Model, desc=194, scripts=1)
    │   │   │   ├── info (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [39 geometry/asset children: 34 Part, 5 Model]
    │   │   ├── Gate13 (Model, desc=193, scripts=1)
    │   │   │   ├── info (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [57 geometry/asset children: 53 Part, 4 Model]
    │   │   ├── Gate15 (Model, desc=194, scripts=1)
    │   │   │   ├── info (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [39 geometry/asset children: 34 Part, 5 Model]
    │   │   ├── Gate16 (Model, desc=194, scripts=1)
    │   │   │   ├── info (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [39 geometry/asset children: 34 Part, 5 Model]
    │   │   ├── Gate10 (Model, desc=193, scripts=1)
    │   │   │   ├── info (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [57 geometry/asset children: 53 Part, 4 Model]
    │   │   ├── Gate11 (Model, desc=166)
    │   │   │   └── [61 geometry/asset children: 58 Part, 3 Model]
    │   │   ├── Gate2 (Model, desc=227, scripts=3)
    │   │   │   ├── bruh (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── info (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── karatekid (Model, desc=17, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [57 geometry/asset children: 53 Part, 4 Model]
    │   │   ├── Gate12 (Model, desc=225, scripts=3)
    │   │   │   ├── info (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── bruh (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── niceladies (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   └── [57 geometry/asset children: 53 Part, 4 Model]
    │   │   ├── Gate17 (Model, desc=166, scripts=1)
    │   │   │   ├── info (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [39 geometry/asset children: 34 Part, 3 Model, 2 MeshPart]
    │   │   ├── Gate18 (Model, desc=166, scripts=1)
    │   │   │   ├── info (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [39 geometry/asset children: 34 Part, 3 Model, 2 MeshPart]
    │   │   ├── Gate19 (Model, desc=162, scripts=1)
    │   │   │   ├── info (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [37 geometry/asset children: 34 Part, 3 Model]
    │   │   ├── Gate20 (Model, desc=162, scripts=1)
    │   │   │   ├── info (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [37 geometry/asset children: 34 Part, 3 Model]
    │   │   ├── Gate21 (Model, desc=209, scripts=2)
    │   │   │   ├── dude (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── info (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [57 geometry/asset children: 53 Part, 4 Model]
    │   │   ├── Gate22 (Model, desc=193, scripts=1)
    │   │   │   ├── info (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [57 geometry/asset children: 53 Part, 4 Model]
    │   │   └── Gate23 (Model, desc=193, scripts=1)
    │   │       ├── info (Model, desc=15, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │       └── [57 geometry/asset children: 53 Part, 4 Model]
    │   ├── chunk10 (Folder, desc=349)
    │   │   └── Kresmas (Model, desc=348)
    │   │       └── [36 geometry/asset children: 26 Part, 8 Model, 2 WedgePart]
    │   ├── chunk2 (Folder, desc=1542, scripts=8)
    │   │   ├── SHome2 (Model, desc=296, scripts=2)
    │   │   │   ├── granddaughter (Model, desc=23, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── gramps (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   └── [36 geometry/asset children: 28 Part, 7 Model, 1 UnionOperation]
    │   │   ├── SHome1 (Model, desc=205, scripts=1)
    │   │   │   ├── dude (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [63 geometry/asset children: 56 Part, 7 Model]
    │   │   ├── LindaHome (Model, desc=366)
    │   │   │   └── [35 geometry/asset children: 23 Part, 12 Model]
    │   │   ├── SawsbuckCoffee (Model, desc=279, scripts=3)
    │   │   │   ├── thirsty (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   ├── lass (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   ├── richie (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   └── [169 geometry/asset children: 167 Part, 1 WedgePart, 1 Model]
    │   │   └── LHome1 (Model, desc=391, scripts=2)
    │   │       ├── hubby (Model, desc=24, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │       ├── wifee (Model, desc=25, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │       └── [94 geometry/asset children: 85 Part, 9 Model]
    │   ├── chunk39 (Folder, desc=1782, scripts=11)
    │   │   ├── House1 (Model, desc=230, scripts=2)
    │   │   │   ├── oldman (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   ├── oldlady (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
    │   │   │   └── [41 geometry/asset children: 35 Part, 6 Model]
    │   │   ├── House2 (Model, desc=214, scripts=1)
    │   │   │   ├── npc (Model, desc=17, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   └── [39 geometry/asset children: 33 Part, 6 Model]
    │   │   ├── House4 (Model, desc=212, scripts=1)
    │   │   │   ├── hipsternpc (Model, desc=17, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [45 geometry/asset children: 35 Part, 9 Model, 1 UnionOperation]
    │   │   ├── House5 (Model, desc=233, scripts=1)
    │   │   │   ├── skeptic (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Shirt, 1 Pants, 1 Humanoid]
    │   │   │   └── [78 geometry/asset children: 56 Part, 12 UnionOperation, 6 WedgePart, 4 Model]
    │   │   ├── House6 (Model, desc=228, scripts=1)
    │   │   │   ├── grassguy (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   └── [64 geometry/asset children: 44 Part, 10 UnionOperation, 8 Model, 2 WedgePart]
    │   │   ├── House7 (Model, desc=278, scripts=2)
    │   │   │   ├── wife (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── awwwwww (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [48 geometry/asset children: 33 Part, 9 Model, 6 WedgePart]
    │   │   ├── PBStampShop (Model, desc=156, scripts=1)
    │   │   │   ├── stampinfo (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
    │   │   │   └── [52 geometry/asset children: 48 Part, 4 Model]
    │   │   └── House3 (Model, desc=223, scripts=2)
    │   │       ├── guy (Model, desc=15, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │       ├── gal (Model, desc=17, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │       └── [48 geometry/asset children: 33 Part, 9 Model, 6 WedgePart]
    │   ├── chunk5 (Folder, desc=1324, scripts=4)
    │   │   ├── smallHouse1 (Model, desc=176, scripts=1)
    │   │   │   ├── researchstudent (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   └── [29 geometry/asset children: 21 Part, 8 Model]
    │   │   ├── FriendshipHouse (Model, desc=174)
    │   │   │   └── [21 geometry/asset children: 13 Part, 8 Model]
    │   │   ├── bigHouse1 (Model, desc=333, scripts=1)
    │   │   │   ├── widow (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
    │   │   │   └── [21 geometry/asset children: 13 Part, 8 Model]
    │   │   ├── bigHouse2 (Model, desc=239)
    │   │   │   └── [36 geometry/asset children: 25 Part, 6 UnionOperation, 5 Model]
    │   │   └── Gym2 (Model, desc=397, scripts=2)
    │   │       ├── HelpfulInfo (Model, desc=19, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Pants, 1 Shirt]
    │   │       ├── whatthefanshavetosay (Model, desc=11, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [8 geometry/asset children: 7 Part, 1 Humanoid]
    │   │       └── [133 geometry/asset children: 66 Part, 36 WedgePart, 12 CornerWedgePart, 11 TrussPart, 8 Model]
    │   ├── chunk9 (Folder, desc=1147, scripts=2)
    │   │   ├── DayCare (Model, desc=274)
    │   │   │   └── [44 geometry/asset children: 27 Part, 13 Model, 2 UnionOperation, 2 WedgePart]
    │   │   ├── OldRodHouse (Model, desc=381)
    │   │   │   └── [113 geometry/asset children: 102 Part, 11 Model]
    │   │   └── DomeLab (Model, desc=489, scripts=2)
    │   │       ├── 1 (Model, desc=15, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │       ├── 3 (Model, desc=13, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [10 geometry/asset children: 7 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │       └── [294 geometry/asset children: 282 Part, 6 WedgePart, 4 Model, 2 UnionOperation]
    │   ├── chunk8 (Folder, desc=822)
    │   │   ├── greenhome (Model, desc=575)
    │   │   │   └── [33 geometry/asset children: 18 Part, 15 Model]
    │   │   └── SawMill (Model, desc=245)
    │   │       └── [162 geometry/asset children: 147 Part, 11 UnionOperation, 4 Model]
    │   ├── chunk3 (Folder, desc=2079, scripts=5)
    │   │   ├── EeveeHouse (Model, desc=368, scripts=1)
    │   │   │   ├── gramaeevee (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
    │   │   │   └── [38 geometry/asset children: 24 Part, 14 Model]
    │   │   ├── House4 (Model, desc=130, scripts=1)
    │   │   │   ├── artsyfartsy (Model, desc=17, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [109 geometry/asset children: 66 Part, 38 TrussPart, 5 WedgePart]
    │   │   ├── House3 (Model, desc=285, scripts=1)
    │   │   │   ├── itsybitsy (Model, desc=16, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 9 Part, 1 Pants, 1 Humanoid]
    │   │   │   └── [129 geometry/asset children: 61 Part, 60 WedgePart, 7 Model, 1 UnionOperation]
    │   │   ├── House2 (Model, desc=458, scripts=1)
    │   │   │   ├── hinthint (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [91 geometry/asset children: 73 Part, 11 Model, 5 UnionOperation, 2 WedgePart]
    │   │   └── Gym1 (Model, desc=833, scripts=1)
    │   │       ├── naysayer (Model, desc=15, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │       └── [319 geometry/asset children: 239 Part, 52 WedgePart, 21 Model, 6 CornerWedgePart, 1 UnionOperation]
    │   ├── chunk11 (Folder, desc=2419, scripts=8)
    │   │   ├── house1 (Model, desc=201, scripts=1)
    │   │   │   ├── docwatcher (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Shirt, 1 Pants, 1 Humanoid]
    │   │   │   └── [59 geometry/asset children: 51 Part, 8 Model]
    │   │   ├── house2 (Model, desc=258, scripts=2)
    │   │   │   ├── sandwichmaker (Model, desc=17, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
    │   │   │   ├── battlepier (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Shirt, 1 Pants, 1 Humanoid]
    │   │   │   └── [100 geometry/asset children: 86 Part, 10 UnionOperation, 4 Model]
    │   │   ├── house3 (Model, desc=254, scripts=1)
    │   │   │   ├── missmysis (Model, desc=26, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 9 Part, 1 Pants, 1 Humanoid]
    │   │   │   └── [141 geometry/asset children: 126 Part, 12 UnionOperation, 3 Model]
    │   │   ├── house4 (Model, desc=239, scripts=2)
    │   │   │   ├── cranky (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── wife (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [78 geometry/asset children: 68 Part, 10 Model]
    │   │   ├── lighthouse (Model, desc=176, scripts=1)
    │   │   │   ├── OldDude (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [53 geometry/asset children: 36 Part, 10 UnionOperation, 7 Model]
    │   │   └── Gym3 (Model, desc=1285, scripts=1)
    │   │       ├── instructions (Model, desc=26, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Pants, 1 Shirt]
    │   │       └── [96 geometry/asset children: 61 Part, 33 Model, 2 WedgePart]
    │   ├── chunk13 (Folder, desc=5489)
    │   │   ├── HMBedroom (Model, desc=331)
    │   │   │   └── [85 geometry/asset children: 69 Part, 8 Model, 8 WedgePart]
    │   │   ├── HMStub2 (Model, desc=3)
    │   │   │   └── [3 geometry/asset children: 3 Part]
    │   │   ├── HMBabyRoom (Model, desc=131)
    │   │   │   └── [48 geometry/asset children: 35 Part, 8 WedgePart, 5 Model]
    │   │   ├── HMBadBedroom (Model, desc=304)
    │   │   │   └── [258 geometry/asset children: 200 Part, 55 WedgePart, 3 Model]
    │   │   ├── HMDiningRoom (Model, desc=647)
    │   │   │   └── [174 geometry/asset children: 129 Part, 26 WedgePart, 19 Model]
    │   │   ├── HMLibrary (Model, desc=580)
    │   │   │   └── [222 geometry/asset children: 201 Part, 15 Model, 6 WedgePart]
    │   │   ├── HMStub1 (Model, desc=3)
    │   │   │   └── [3 geometry/asset children: 3 Part]
    │   │   ├── HMFoyer (Model, desc=1102)
    │   │   │   └── [213 geometry/asset children: 172 Part, 25 Model, 15 WedgePart, 1 UnionOperation]
    │   │   ├── HMUpperHall (Model, desc=186)
    │   │   │   └── [31 geometry/asset children: 21 Part, 10 Model]
    │   │   ├── HMMusicRoom (Model, desc=753)
    │   │   │   └── [26 geometry/asset children: 17 Part, 9 Model]
    │   │   ├── HMBathroom (Model, desc=132)
    │   │   │   └── [50 geometry/asset children: 41 Part, 5 Model, 3 WedgePart, 1 UnionOperation]
    │   │   ├── HMMotherLounge (Model, desc=113)
    │   │   │   └── [68 geometry/asset children: 58 Part, 4 WedgePart, 3 UnionOperation, 3 Model]
    │   │   └── HMAttic (Model, desc=1191)
    │   │       └── [285 geometry/asset children: 196 Part, 86 Model, 3 UnionOperation]
    │   ├── chunk14 (Folder, desc=394, scripts=1)
    │   │   └── LeftoversHome (Model, desc=393, scripts=1)
    │   │       ├── unbeliever (Model, desc=15, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │       └── [31 geometry/asset children: 17 Model, 13 Part, 1 UnionOperation]
    │   ├── chunk12 (Folder, desc=156)
    │   │   └── Greenhouse (Model, desc=155)
    │   │       └── [67 geometry/asset children: 56 Part, 9 UnionOperation, 2 Model]
    │   ├── chunk15 (Folder, desc=691, scripts=2)
    │   │   ├── WindmillHouse (Model, desc=280, scripts=1)
    │   │   │   ├── caretaker (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [41 geometry/asset children: 33 Part, 8 Model]
    │   │   ├── DrifloonWindmill (Model, desc=113)
    │   │   │   └── [37 geometry/asset children: 27 Part, 6 UnionOperation, 4 Model]
    │   │   └── CableCars (Model, desc=295, scripts=1)
    │   │       ├── info (Model, desc=15, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │       └── [108 geometry/asset children: 90 Part, 10 WedgePart, 6 Model, 2 UnionOperation]
    │   ├── chunk1 (Folder, desc=2730, scripts=6)
    │   │   ├── randomhome2 (Model, desc=416, scripts=2)
    │   │   │   ├── Old Lady (Model, desc=23, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 BodyColors, 1 Pants, 1 Shirt]
    │   │   │   ├── Old Dude (Model, desc=24, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 BodyColors]
    │   │   │   └── [41 geometry/asset children: 31 Part, 10 Model]
    │   │   ├── lab (Model, desc=555, scripts=1)
    │   │   │   ├── nerd (Model, desc=17, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   └── [59 geometry/asset children: 44 Part, 14 Model, 1 UnionOperation]
    │   │   ├── friendhomef2 (Model, desc=322)
    │   │   │   └── [38 geometry/asset children: 29 Part, 9 Model]
    │   │   ├── yourhomef1 (Model, desc=331)
    │   │   │   └── [68 geometry/asset children: 57 Part, 9 Model, 2 WedgePart]
    │   │   ├── friendhomef1 (Model, desc=388, scripts=1)
    │   │   │   ├── jakeypops (Model, desc=23, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [92 geometry/asset children: 81 Part, 8 Model, 2 WedgePart, 1 UnionOperation]
    │   │   ├── yourhomef2 (Model, desc=292)
    │   │   │   └── [15 geometry/asset children: 8 Model, 7 Part]
    │   │   └── randomhome1 (Model, desc=419, scripts=2)
    │   │       ├── shoo gurl (Model, desc=15, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │       ├── i-fedor-ya (Model, desc=17, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │       └── [25 geometry/asset children: 14 Part, 11 Model]
    │   ├── chunk20 (Folder, desc=6626, scripts=17)
    │   │   ├── LudiLoco (Model, desc=1447, scripts=7)
    │   │   │   ├── noguestspls (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── wherethemeat (Model, desc=18, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
    │   │   │   ├── pikapizza (Model, desc=19, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   ├── elrumorsloco (Model, desc=17, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   ├── iproposeyoupay (Model, desc=16, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── restroompls (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── locoforludicolo (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [560 geometry/asset children: 491 Part, 32 UnionOperation, 30 Model, 7 WedgePart]
    │   │   ├── StoneShop (Model, desc=953, scripts=2)
    │   │   │   ├── megaexpensive (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── stonevalue (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   └── [116 geometry/asset children: 75 Model, 41 Part]
    │   │   ├── ZombiesHardware (Model, desc=1149, scripts=3)
    │   │   │   ├── redorblue (Model, desc=17, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── whatwallspls (Model, desc=18, scripts=2)
    │   │   │   │   ├── Head (Part, desc=3, scripts=1)
    │   │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   │   └── [2 geometry/asset children: 1 SpecialMesh, 1 Decal]
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   └── [141 geometry/asset children: 105 Part, 23 Model, 8 UnionOperation, 5 WedgePart]
    │   │   ├── SixthsFurniture (Model, desc=445)
    │   │   │   └── [104 geometry/asset children: 87 Part, 14 Model, 3 UnionOperation]
    │   │   ├── RorianBraviary (Model, desc=803)
    │   │   │   └── [173 geometry/asset children: 80 Part, 79 Model, 12 WedgePart, 2 UnionOperation]
    │   │   ├── SushiPlace (Model, desc=557, scripts=2)
    │   │   │   ├── purdygurd (Model, desc=18, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
    │   │   │   ├── sushimood (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
    │   │   │   └── [202 geometry/asset children: 132 Part, 50 UnionOperation, 18 Model, 2 MeshPart]
    │   │   ├── HerosHoverboards (Model, desc=627, scripts=2)
    │   │   │   ├── usage (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── deluxeinfo (Model, desc=18, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
    │   │   │   └── [116 geometry/asset children: 103 Part, 7 Model, 6 UnionOperation]
    │   │   ├── RoomTess (Model, desc=14)
    │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
    │   │   ├── RoomJake (Model, desc=14)
    │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   ├── PokeBallShop (Model, desc=503, scripts=1)
    │   │   │   ├── ballfanatic (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   └── [139 geometry/asset children: 107 Part, 24 Model, 8 UnionOperation]
    │   │   └── LottoShop (Model, desc=103)
    │   │       └── [58 geometry/asset children: 53 Part, 3 Model, 2 MeshPart]
    │   ├── chunk19 (Folder, desc=4586, scripts=15)
    │   │   ├── ApartmentLow (Model, desc=206, scripts=1)
    │   │   │   ├── poorsoul (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [89 geometry/asset children: 79 Part, 8 Model, 2 UnionOperation]
    │   │   ├── ApartmentMedium (Model, desc=858, scripts=2)
    │   │   │   ├── greenthumb (Model, desc=19, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   ├── indecisive (Model, desc=19, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [13 geometry/asset children: 10 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [384 geometry/asset children: 355 Part, 19 Model, 10 UnionOperation]
    │   │   ├── ApartmentHigh (Model, desc=1511, scripts=4)
    │   │   │   ├── luggagememories (Model, desc=17, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   ├── casinolover (Model, desc=16, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── schmancy (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   ├── chickendinner (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Shirt, 1 Pants, 1 Humanoid]
    │   │   │   └── [343 geometry/asset children: 259 Part, 50 Model, 34 UnionOperation]
    │   │   └── Museum (Model, desc=2007, scripts=8)
    │   │       ├── pokeballhistory (Model, desc=15, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │       ├── Looker (Model, desc=15, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │       ├── interesnonali (Model, desc=15, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │       ├── fossilwonderer (Model, desc=15, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │       ├── artadmiration (Model, desc=17, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │       ├── LaprasGuy (Model, desc=15, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │       ├── weirdstuff (Model, desc=15, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │       ├── entrancelady (Model, desc=19, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [13 geometry/asset children: 10 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │       └── [393 geometry/asset children: 282 Part, 90 Model, 12 WedgePart, 9 UnionOperation]
    │   ├── chunk23 (Folder, desc=808)
    │   │   └── EnergyCore (Model, desc=807)
    │   │       └── [302 geometry/asset children: 235 Part, 46 WedgePart, 15 Model, 6 UnionOperation]
    │   ├── chunk18 (Folder, desc=331, scripts=1)
    │   │   └── CableCarPeak (Model, desc=330, scripts=1)
    │   │       ├── info (Model, desc=15, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │       └── [142 geometry/asset children: 124 Part, 8 WedgePart, 6 Model, 4 UnionOperation]
    │   ├── chunk24 (Folder, desc=296, scripts=1)
    │   │   └── CableCars (Model, desc=295, scripts=1)
    │   │       ├── info (Model, desc=15, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │       └── [108 geometry/asset children: 90 Part, 10 WedgePart, 6 Model, 2 UnionOperation]
    │   ├── chunk25 (Folder, desc=1619, scripts=6)
    │   │   ├── House4 (Model, desc=173, scripts=1)
    │   │   │   ├── NPC26 (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [127 geometry/asset children: 118 Part, 4 Model, 3 MeshPart, 2 UnionOperation]
    │   │   ├── House2 (Model, desc=197, scripts=2)
    │   │   │   ├── NPC22 (Model, desc=17, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── NPC23 (Model, desc=16, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [102 geometry/asset children: 83 Part, 10 UnionOperation, 6 MeshPart, 3 Model]
    │   │   ├── House3 (Model, desc=180, scripts=2)
    │   │   │   ├── NPC24 (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   ├── NPC25 (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [108 geometry/asset children: 100 Part, 4 Model, 3 MeshPart, 1 UnionOperation]
    │   │   ├── House1 (Model, desc=145, scripts=1)
    │   │   │   ├── NPC21 (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [64 geometry/asset children: 55 Part, 5 Model, 3 MeshPart, 1 UnionOperation]
    │   │   └── Palace (Model, desc=919)
    │   │       └── [105 geometry/asset children: 53 Part, 30 Model, 15 WedgePart, 7 UnionOperation]
    │   ├── chunk36 (Folder, desc=415, scripts=2)
    │   │   ├── House (Model, desc=219, scripts=1)
    │   │   │   ├── TBD (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │   │   └── [165 geometry/asset children: 161 Part, 4 UnionOperation]
    │   │   └── Barn (Model, desc=194, scripts=1)
    │   │       ├── Erik.Cassel (Model, desc=15, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [9 geometry/asset children: 8 Part, 1 Humanoid]
    │   │       └── [55 geometry/asset children: 49 Part, 4 UnionOperation, 2 Model]
    │   ├── chunk21 (Folder, desc=2773, scripts=2)
    │   │   └── Gym4 (Model, desc=2772, scripts=2)
    │   │       ├── Greeter (Model, desc=26, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Pants, 1 Shirt]
    │   │       ├── justcheckin (Model, desc=17, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │       └── [357 geometry/asset children: 288 Part, 69 Model]
    │   ├── chunk22 (Folder, desc=749)
    │   │   └── PowerPlant (Model, desc=748)
    │   │       └── [302 geometry/asset children: 243 Part, 32 Model, 14 MeshPart, 10 TrussPart, 3 UnionOperation]
    │   ├── chunk45 (Folder, desc=166, scripts=1)
    │   │   └── Cabin (Model, desc=165, scripts=1)
    │   │       ├── cabinman (Model, desc=15, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
    │   │       └── [65 geometry/asset children: 60 Part, 5 Model]
    │   ├── chunk46 (Folder, desc=1092, scripts=3)
    │   │   ├── House3 (Model, desc=363, scripts=1)
    │   │   │   ├── salt (Model, desc=17, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Shirt, 1 Pants, 1 Humanoid]
    │   │   │   └── [24 geometry/asset children: 14 Part, 10 Model]
    │   │   ├── House2 (Model, desc=365, scripts=1)
    │   │   │   ├── richman (Model, desc=19, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   └── [24 geometry/asset children: 14 Part, 10 Model]
    │   │   └── House1 (Model, desc=361, scripts=1)
    │   │       ├── hiigh (Model, desc=15, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
    │   │       └── [24 geometry/asset children: 14 Part, 10 Model]
    │   ├── chunk49 (Folder, desc=766, scripts=4)
    │   │   ├── WayneHouse (Model, desc=176)
    │   │   │   └── [141 geometry/asset children: 126 Part, 12 UnionOperation, 3 Model]
    │   │   ├── House3 (Model, desc=204, scripts=2)
    │   │   │   ├── cooking (Model, desc=15, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   ├── luvmysis (Model, desc=17, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   └── [140 geometry/asset children: 126 Part, 12 UnionOperation, 2 Model]
    │   │   ├── House2 (Model, desc=194, scripts=1)
    │   │   │   ├── pondlover (Model, desc=23, scripts=1)
    │   │   │   │   ├── Interact (ModuleScript)
    │   │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │   │   └── [140 geometry/asset children: 126 Part, 12 UnionOperation, 2 Model]
    │   │   └── House1 (Model, desc=188, scripts=1)
    │   │       ├── familyman (Model, desc=17, scripts=1)
    │   │       │   ├── Interact (ModuleScript)
    │   │       │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │   │       └── [140 geometry/asset children: 126 Part, 12 UnionOperation, 2 Model]
    │   └── chunk52 (Folder, desc=613, scripts=4)
    │       ├── House1 (Model, desc=186, scripts=1)
    │       │   ├── NPC13 (Model, desc=15, scripts=1)
    │       │   │   ├── Interact (ModuleScript)
    │       │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │       │   └── [140 geometry/asset children: 126 Part, 12 UnionOperation, 2 Model]
    │       ├── House2 (Model, desc=201, scripts=2)
    │       │   ├── NPC15 (Model, desc=14, scripts=1)
    │       │   │   ├── Interact (ModuleScript)
    │       │   │   └── [10 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants]
    │       │   ├── NPC14 (Model, desc=15, scripts=1)
    │       │   │   ├── Interact (ModuleScript)
    │       │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
    │       │   └── [140 geometry/asset children: 126 Part, 12 UnionOperation, 2 Model]
    │       ├── BPMart (Model, desc=154, scripts=1)
    │       │   ├── NPC16 (Model, desc=15, scripts=1)
    │       │   │   ├── Interact (ModuleScript)
    │       │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
    │       │   └── [40 geometry/asset children: 32 Part, 8 Model]
    │       └── ShipTickets (Model, desc=68)
    │           └── [23 geometry/asset children: 17 Part, 6 Model]
    └── MapChunks (Folder, desc=165822, scripts=318)
        ├── chunk24 (Model, desc=1856, scripts=2)
        │   ├── Ground (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 6 WedgePart, 6 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 8 Part, 7 WedgePart]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 8 Part, 7 WedgePart]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 8 Part, 7 WedgePart]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 6 WedgePart, 6 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 8 Part, 7 WedgePart]
        │   ├── Model (Model, desc=87)
        │   │   └── [87 geometry/asset children: 48 Part, 39 WedgePart]
        │   ├── Model (Model, desc=193)
        │   │   └── [184 geometry/asset children: 104 WedgePart, 43 UnionOperation, 37 Part]
        │   ├── Model (Model, desc=54)
        │   │   └── [54 geometry/asset children: 32 Part, 22 WedgePart]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 6 WedgePart, 6 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 8 Part, 7 WedgePart]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 6 WedgePart, 6 Part]
        │   ├── Model (Model, desc=80)
        │   │   └── [80 geometry/asset children: 75 Part, 4 WedgePart, 1 UnionOperation]
        │   ├── Gate (Model, desc=78)
        │   │   └── [78 geometry/asset children: 66 Part, 12 WedgePart]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 4 CornerWedgePart, 4 WedgePart, 1 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 8 Part, 7 WedgePart]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 8 Part, 7 WedgePart]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 6 WedgePart, 6 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 8 Part, 7 WedgePart]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 8 Part, 7 WedgePart]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 8 Part, 7 WedgePart]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 8 Part, 7 WedgePart]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 8 Part, 7 WedgePart]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 6 WedgePart, 6 Part]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 6 WedgePart, 6 Part]
        │   ├── Model (Model, desc=87)
        │   │   └── [87 geometry/asset children: 48 Part, 39 WedgePart]
        │   ├── Model (Model, desc=54)
        │   │   └── [54 geometry/asset children: 32 Part, 22 WedgePart]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 8 Part, 7 WedgePart]
        │   ├── Model (Model, desc=33)
        │   │   └── [33 geometry/asset children: 33 Part]
        │   ├── thestruggle (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── carefulwhereyouwalk (Model, desc=18, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── RockSmash (Model, desc=3)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 StringValue]
        │   ├── Sand (Model, desc=31)
        │   │   └── [31 geometry/asset children: 31 Part]
        │   ├── Hiker (Model, desc=24)
        │   │   └── [19 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Survivalist (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Paleontologist (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Rising Star (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Punk Guy (Model, desc=19)
        │   │   └── [14 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Adventurer (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid, 1 Shirt, 1 NumberValue]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   └── [663 leaf primitives: 495 Part, 81 UnionOperation, 75 WedgePart, 12 CornerWedgePart]
        ├── Regions (Folder, desc=43)
        │   ├── chunk2 (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── chunk1 (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── chunk3 (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── chunk4 (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── chunk6 (Model, desc=1)
        │   │   └── [1 geometry/asset children: 1 Part]
        │   ├── chunk7 (Model, desc=1)
        │   │   └── [1 geometry/asset children: 1 Part]
        │   ├── chunk5 (Model, desc=1)
        │   │   └── [1 geometry/asset children: 1 Part]
        │   ├── chunk9 (Model, desc=1)
        │   │   └── [1 geometry/asset children: 1 Part]
        │   ├── mining (Model, desc=1)
        │   │   └── [1 geometry/asset children: 1 Part]
        │   ├── chunk8 (Model, desc=1)
        │   │   └── [1 geometry/asset children: 1 Part]
        │   ├── chunk10 (Model, desc=1)
        │   │   └── [1 geometry/asset children: 1 Part]
        │   ├── chunk11 (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── chunk12 (Model, desc=1)
        │   │   └── [1 geometry/asset children: 1 Part]
        │   ├── chunk13 (Model, desc=1)
        │   │   └── [1 geometry/asset children: 1 Part]
        │   ├── chunk14 (Model, desc=1)
        │   │   └── [1 geometry/asset children: 1 Part]
        │   └── chunk15 (Model, desc=1)
        │       └── [1 geometry/asset children: 1 Part]
        ├── Mobile (Folder, desc=23543, scripts=94)
        │   ├── chunk21 (Model, desc=2249, scripts=12)
        │   │   ├── yoitsryan (Model, desc=19, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [13 geometry/asset children: 10 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── selfietime (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   │   ├── toughgym (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   │   ├── snorlaxjammies (Model, desc=17, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   │   ├── mustbeonbreak (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── chunkychunk (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── daddysboy (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── carefulplz (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   │   ├── borrowedvictory (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── whatcouldthismean (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── legendoflace (Model, desc=23, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── aboutbattlefrontier (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   │   └── [423 geometry/asset children: 340 Part, 68 Model, 14 UnionOperation, 1 WedgePart]
        │   ├── chunk39 (Model, desc=3876, scripts=12)
        │   │   ├── npc3 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   │   ├── npc9 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── npc8 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   │   ├── npc5 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   │   ├── npc11 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── npc2 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   │   ├── npc12 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── npc6 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── npc4 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── npc10 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   │   ├── npc1 (Model, desc=17, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── npc7 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid, 1 Shirt]
        │   │   └── [1495 geometry/asset children: 1002 Part, 299 WedgePart, 139 Model, 44 UnionOperation, 11 MeshPart]
        │   ├── chunk25 (Model, desc=4618, scripts=19)
        │   │   ├── NPC17 (Model, desc=17, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── NPC4 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── NPC8 (Model, desc=17, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── NPC5 (Model, desc=21, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [13 geometry/asset children: 10 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── NPC9 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── NPC6 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── NPC12 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── NPC7 (Model, desc=18, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── NPC15 (Model, desc=17, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   │   ├── NPC16 (Model, desc=18, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   │   ├── NPC2 (Model, desc=14, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [10 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid]
        │   │   ├── NPC3 (Model, desc=17, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   │   ├── NPC20 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── NPC19 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── NPC1 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   │   ├── NPC10 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── NPC11 (Model, desc=16, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── NPC14 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── NPC18 (Model, desc=21, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [13 geometry/asset children: 10 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   └── [1665 geometry/asset children: 1370 Part, 161 Model, 97 WedgePart, 36 CornerWedgePart, 1 UnionOperation]
        │   ├── chunk19 (Model, desc=2609, scripts=23)
        │   │   ├── dreamon (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── arceuslegend (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   │   ├── EclipseGrunt2 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── allidoiswin (Model, desc=17, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── brokenow (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Shirt, 1 Pants, 1 Humanoid]
        │   │   ├── arthater (Model, desc=17, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── welcometoanthian (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── wannamovehere (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Shirt, 1 Pants, 1 Humanoid]
        │   │   ├── toorich5u (Model, desc=16, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Shirt, 1 Pants, 1 Humanoid]
        │   │   ├── thinkinboutballs (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   │   ├── shopper (Model, desc=17, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   │   ├── seeinsparkles (Model, desc=16, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── ontheedge (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   │   ├── oldguy (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   │   ├── noteverydayexceptforus (Model, desc=17, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   │   ├── notanartist (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── nomocoins (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   │   ├── mighttrygym (Model, desc=17, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   │   ├── mediumincome (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── impressedbytech (Model, desc=17, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   │   ├── garbagetalk (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   │   ├── mediocreartist (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── EclipseGrunt1 (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   │   └── [722 geometry/asset children: 639 Part, 65 Model, 12 WedgePart, 3 UnionOperation, 2 MeshPart, 1 TrussPart]
        │   ├── chunk22 (Model, desc=3910, scripts=9)
        │   │   ├── TEMPORARY_FOR_JOKE (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Shirt, 1 Pants, 1 Humanoid]
        │   │   ├── afactaday (Model, desc=17, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   │   ├── crosscarefully (Model, desc=17, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   │   ├── isthisagoodidea (Model, desc=17, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   │   ├── keeponawaitin (Model, desc=19, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   │   ├── studentlearningtypes (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── walkindawgz (Model, desc=17, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   │   ├── whatawasteofbread (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   │   ├── soyoungsohigh (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   │   └── [928 geometry/asset children: 769 Part, 80 WedgePart, 76 Model, 2 CornerWedgePart, 1 UnionOperation]
        │   ├── chunk38 (Model, desc=1343, scripts=2)
        │   │   ├── iainafraidanobridge (Model, desc=15, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid, 1 Shirt]
        │   │   ├── talkboutplantlight (Model, desc=24, scripts=1)
        │   │   │   ├── Interact (ModuleScript)
        │   │   │   └── [18 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   │   └── [807 geometry/asset children: 430 Part, 244 WedgePart, 65 UnionOperation, 42 Model, 26 MeshPart]
        │   └── chunk20 (Model, desc=4931, scripts=17)
        │       ├── heftyheftyhefty (Model, desc=24, scripts=1)
        │       │   ├── Interact (ModuleScript)
        │       │   └── [18 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │       ├── youcanbattleifyouwannoo (Model, desc=15, scripts=1)
        │       │   ├── Interact (ModuleScript)
        │       │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │       ├── sushigross (Model, desc=17, scripts=1)
        │       │   ├── Interact (ModuleScript)
        │       │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │       ├── dasacow4shur (Model, desc=15, scripts=1)
        │       │   ├── Interact (ModuleScript)
        │       │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │       ├── hipperhipster (Model, desc=35, scripts=1)
        │       │   ├── Interact (ModuleScript)
        │       │   └── [13 geometry/asset children: 10 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │       ├── ilikeballshowboutyou (Model, desc=15, scripts=1)
        │       │   ├── Interact (ModuleScript)
        │       │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │       ├── movealong (Model, desc=19, scripts=1)
        │       │   ├── Interact (ModuleScript)
        │       │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │       ├── garble (Model, desc=15, scripts=1)
        │       │   ├── Interact (ModuleScript)
        │       │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │       ├── ramblinboutcars (Model, desc=17, scripts=1)
        │       │   ├── Interact (ModuleScript)
        │       │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │       ├── shaa (Model, desc=15, scripts=1)
        │       │   ├── Interact (ModuleScript)
        │       │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │       ├── wowpretty (Model, desc=17, scripts=1)
        │       │   ├── Interact (ModuleScript)
        │       │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │       ├── stopkillingtheplanet (Model, desc=15, scripts=1)
        │       │   ├── Interact (ModuleScript)
        │       │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │       ├── yetimnotevenwearingit (Model, desc=17, scripts=1)
        │       │   ├── Interact (ModuleScript)
        │       │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │       ├── EclipseGrunt4 (Model, desc=15, scripts=1)
        │       │   ├── Interact (ModuleScript)
        │       │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │       ├── EclipseGrunt1 (Model, desc=15, scripts=1)
        │       │   ├── Interact (ModuleScript)
        │       │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │       ├── EclipseGrunt3 (Model, desc=15, scripts=1)
        │       │   ├── Interact (ModuleScript)
        │       │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │       ├── EclipseGrunt2 (Model, desc=15, scripts=1)
        │       │   ├── Interact (ModuleScript)
        │       │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │       └── [1246 geometry/asset children: 1020 Part, 176 Model, 30 UnionOperation, 20 WedgePart]
        ├── chunk45 (Model, desc=1562, scripts=4)
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Gate (Model, desc=144)
        │   │   └── [134 geometry/asset children: 113 Part, 20 WedgePart, 1 Model]
        │   ├── RockClimb (Model, desc=122)
        │   │   └── [62 geometry/asset children: 61 Part, 1 StringValue]
        │   ├── EclipseGrunt4 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── Grass (Model, desc=424)
        │   │   └── [212 geometry/asset children: 212 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── EclipseGrunt1 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── EclipseGrunt2 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Barriers (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── MGrass (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Cabin (Model, desc=92)
        │   │   └── [63 geometry/asset children: 59 Part, 4 Model]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── EclipseGrunt3 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Student (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 NumberValue, 1 Pants, 1 Shirt]
        │   ├── Hiker (Model, desc=24)
        │   │   └── [19 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Adventurer (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid, 1 Shirt, 1 NumberValue]
        │   ├── Hiker (Model, desc=24)
        │   │   └── [19 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Journalist (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tess (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   └── [244 leaf primitives: 149 Part, 95 WedgePart]
        ├── chunk9 (Model, desc=2618, scripts=2)
        │   ├── Darkness (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── DayCareMan (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Dome (Model, desc=504)
        │   │   └── [504 geometry/asset children: 264 Part, 240 WedgePart]
        │   ├── DomeBase (Model, desc=23)
        │   │   └── [23 geometry/asset children: 23 Part]
        │   ├── Door (Model, desc=12)
        │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
        │   ├── Door (Model, desc=13)
        │   │   └── [13 geometry/asset children: 12 Part, 1 StringValue]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Gate (Model, desc=113)
        │   │   └── [24 geometry/asset children: 18 Part, 4 WedgePart, 2 Model]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=56)
        │   │   └── [56 geometry/asset children: 56 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=89)
        │   │   └── [67 geometry/asset children: 67 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=39)
        │   │   └── [3 geometry/asset children: 3 Model]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=32)
        │   │   └── [16 geometry/asset children: 16 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=12)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=35)
        │   │   └── [25 geometry/asset children: 15 UnionOperation, 10 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=62)
        │   │   └── [62 geometry/asset children: 60 Part, 2 WedgePart]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Oddish (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 UnionOperation]
        │   ├── Pokemon Center (Model, desc=116)
        │   │   └── [116 geometry/asset children: 78 Part, 36 WedgePart, 2 UnionOperation]
        │   ├── supdoge (Model, desc=24, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── uhimeanerosion (Model, desc=23, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=106)
        │   │   └── [16 geometry/asset children: 9 Model, 7 Part]
        │   ├── Model (Model, desc=91)
        │   │   └── [79 geometry/asset children: 50 WedgePart, 29 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 1 Part, 1 TrussPart]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 1 Part, 1 TrussPart]
        │   ├── Model (Model, desc=86)
        │   │   └── [74 geometry/asset children: 50 WedgePart, 24 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [22 geometry/asset children: 14 TrussPart, 8 Part]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   └── [734 leaf primitives: 648 Part, 49 WedgePart, 19 UnionOperation, 18 TrussPart]
        ├── chunk30 (Model, desc=1228)
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model)
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=37)
        │   │   └── [31 geometry/asset children: 29 Part, 2 Model]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model)
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model)
        │   ├── Model (Model, desc=23)
        │   │   └── [19 geometry/asset children: 17 Part, 2 Model]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=25)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=25)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=25)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=25)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=13)
        │   │   └── [13 geometry/asset children: 7 Part, 6 WedgePart]
        │   ├── Model (Model, desc=13)
        │   │   └── [13 geometry/asset children: 7 Part, 6 WedgePart]
        │   ├── Model (Model, desc=13)
        │   │   └── [13 geometry/asset children: 7 Part, 6 WedgePart]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 11 Part, 3 WedgePart]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 11 Part, 3 WedgePart]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 11 Part, 3 WedgePart]
        │   ├── RedDoor (Model, desc=5)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── PurpleDoor (Model, desc=5)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── GreenDoor (Model, desc=5)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   └── [223 leaf primitives: 192 Part, 21 WedgePart, 10 UnionOperation]
        ├── mining (Model, desc=524)
        │   └── [348 leaf primitives: 264 Part, 56 WedgePart, 28 CornerWedgePart]
        ├── chunk34 (Model, desc=565)
        │   ├── Model (Model, desc=30)
        │   │   └── [5 geometry/asset children: 4 MeshPart, 1 Model]
        │   ├── Model (Model, desc=27)
        │   │   └── [2 geometry/asset children: 1 Model, 1 MeshPart]
        │   ├── Model (Model, desc=30)
        │   │   └── [2 geometry/asset children: 1 Model, 1 MeshPart]
        │   ├── Model (Model, desc=30)
        │   │   └── [2 geometry/asset children: 1 Model, 1 MeshPart]
        │   ├── Model (Model, desc=27)
        │   │   └── [2 geometry/asset children: 1 Model, 1 MeshPart]
        │   ├── Model (Model, desc=30)
        │   │   └── [5 geometry/asset children: 4 MeshPart, 1 Model]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 MeshPart]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 MeshPart]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 MeshPart]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 MeshPart]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 MeshPart]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 MeshPart]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 MeshPart]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 MeshPart]
        │   ├── Model (Model, desc=18)
        │   │   └── [18 geometry/asset children: 18 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [22 geometry/asset children: 18 Part, 4 WedgePart]
        │   ├── Model (Model, desc=20)
        │   │   └── [20 geometry/asset children: 10 Part, 10 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=29)
        │   │   └── [2 geometry/asset children: 1 Model, 1 MeshPart]
        │   ├── Model (Model, desc=31)
        │   │   └── [2 geometry/asset children: 1 Model, 1 MeshPart]
        │   ├── VictiniSeal (Model, desc=5)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 StringValue]
        │   ├── Model (Model, desc=6)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=20)
        │   │   └── [20 geometry/asset children: 10 Part, 10 UnionOperation]
        │   ├── Part (Part, desc=8)
        │   │   └── [8 geometry/asset children: 7 Texture, 1 SpecialMesh]
        │   ├── Part (Part, desc=8)
        │   │   └── [8 geometry/asset children: 7 Texture, 1 SpecialMesh]
        │   ├── Part (Part, desc=8)
        │   │   └── [8 geometry/asset children: 7 Texture, 1 SpecialMesh]
        │   ├── Part (Part, desc=8)
        │   │   └── [8 geometry/asset children: 7 Texture, 1 SpecialMesh]
        │   ├── Part (Part, desc=8)
        │   │   └── [8 geometry/asset children: 7 Texture, 1 SpecialMesh]
        │   ├── Part (Part, desc=8)
        │   │   └── [8 geometry/asset children: 7 Texture, 1 SpecialMesh]
        │   ├── Part (Part, desc=8)
        │   │   └── [8 geometry/asset children: 7 Texture, 1 SpecialMesh]
        │   ├── Part (Part, desc=8)
        │   │   └── [8 geometry/asset children: 7 Texture, 1 SpecialMesh]
        │   ├── Part (Part, desc=8)
        │   │   └── [8 geometry/asset children: 7 Texture, 1 SpecialMesh]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   └── [52 leaf primitives: 33 Part, 11 MeshPart, 7 UnionOperation, 1 Accoutrement]
        ├── chunk38 (Model, desc=1418, scripts=2)
        │   ├── Model (Model, desc=2)
        │   │   └── [1 geometry/asset children: 1 MeshPart]
        │   ├── Part (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 WedgePart]
        │   ├── Journalist (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Gate (Model, desc=75)
        │   │   └── [33 geometry/asset children: 30 Part, 3 Model]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 MeshPart]
        │   ├── RockClimb (Model, desc=60)
        │   │   └── [31 geometry/asset children: 30 Part, 1 StringValue]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Model (Model, desc=16)
        │   │   └── [10 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart, 1 NumberValue]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 MeshPart]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Black Belt (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 MeshPart]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Part (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 WedgePart]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 UnionOperation]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 MeshPart]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Model (Model, desc=2)
        │   │   └── [1 geometry/asset children: 1 MeshPart]
        │   ├── Part (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 WedgePart]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Part (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 WedgePart]
        │   ├── Sesame (Model, desc=7)
        │   │   └── [6 geometry/asset children: 5 Part, 1 StringValue]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 MeshPart]
        │   ├── Model (Model, desc=16)
        │   │   └── [10 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart, 1 NumberValue]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 MeshPart]
        │   ├── Model (Model)
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 MeshPart]
        │   ├── Part (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 WedgePart]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── iainafraidanobridge (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid, 1 Shirt]
        │   ├── Model (Model, desc=1)
        │   │   └── [1 geometry/asset children: 1 MeshPart]
        │   ├── Model (Model, desc=2)
        │   │   └── [1 geometry/asset children: 1 MeshPart]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── talkboutplantlight (Model, desc=24, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [18 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 NumberValue]
        │   ├── Model (Model, desc=6)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Gentleman (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   └── [799 leaf primitives: 430 Part, 244 WedgePart, 65 UnionOperation, 60 MeshPart]
        ├── chunk44 (Model, desc=573)
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=25)
        │   │   └── [20 geometry/asset children: 12 WedgePart, 7 Part, 1 NumberValue]
        │   ├── Model (Model, desc=43)
        │   │   └── [36 geometry/asset children: 23 WedgePart, 13 Part]
        │   ├── Model (Model, desc=28)
        │   │   └── [25 geometry/asset children: 13 WedgePart, 11 Part, 1 NumberValue]
        │   ├── Model (Model, desc=25)
        │   │   └── [20 geometry/asset children: 12 WedgePart, 7 Part, 1 NumberValue]
        │   ├── Model (Model, desc=25)
        │   │   └── [20 geometry/asset children: 12 WedgePart, 7 Part, 1 NumberValue]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=18)
        │   │   └── [16 geometry/asset children: 8 WedgePart, 7 Part, 1 NumberValue]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   └── [314 leaf primitives: 244 Part, 45 WedgePart, 15 UnionOperation, 10 MeshPart]
        ├── chunk40 (Model, desc=991)
        │   ├── Model (Model, desc=16)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=16)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Invisible walls (Model, desc=58)
        │   │   └── [58 geometry/asset children: 58 Part]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   └── [588 leaf primitives: 497 Part, 54 WedgePart, 37 UnionOperation]
        ├── chunk49 (Model, desc=1597, scripts=5)
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Door (Model, desc=10)
        │   │   └── [10 geometry/asset children: 9 Part, 1 StringValue]
        │   ├── stalks (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── wip (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Pokemon Center (Model, desc=116)
        │   │   └── [116 geometry/asset children: 78 Part, 36 WedgePart, 2 UnionOperation]
        │   ├── House (Model, desc=61)
        │   │   └── [61 geometry/asset children: 59 Part, 2 WedgePart]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Gate (Model, desc=139)
        │   │   └── [129 geometry/asset children: 108 Part, 20 WedgePart, 1 Model]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── noswim (Model, desc=14, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [10 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants]
        │   ├── Door (Model, desc=10)
        │   │   └── [10 geometry/asset children: 9 Part, 1 StringValue]
        │   ├── House (Model, desc=61)
        │   │   └── [61 geometry/asset children: 59 Part, 2 WedgePart]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── House (Model, desc=61)
        │   │   └── [61 geometry/asset children: 59 Part, 2 WedgePart]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Door (Model, desc=10)
        │   │   └── [10 geometry/asset children: 9 Part, 1 StringValue]
        │   ├── Tess (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── houses (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── House (Model, desc=61)
        │   │   └── [61 geometry/asset children: 59 Part, 2 WedgePart]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Door (Model, desc=10)
        │   │   └── [10 geometry/asset children: 9 Part, 1 StringValue]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── House (Model, desc=61)
        │   │   └── [61 geometry/asset children: 59 Part, 2 WedgePart]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Gate (Model, desc=139)
        │   │   └── [129 geometry/asset children: 108 Part, 20 WedgePart, 1 Model]
        │   ├── Gate (Model, desc=139)
        │   │   └── [129 geometry/asset children: 108 Part, 20 WedgePart, 1 Model]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── watering (Model, desc=22, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── trees (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Wayne (Model, desc=21)
        │   │   └── [15 geometry/asset children: 11 Part, 1 Humanoid, 1 BodyColors, 1 Pants, 1 ShirtGraphic]
        │   └── [40 leaf primitives: 38 Part, 2 UnionOperation]
        ├── chunk35 (Model, desc=2451)
        │   ├── Signs (Model, desc=54)
        │   │   └── [9 geometry/asset children: 9 Model]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   └── [1846 leaf primitives: 1196 Part, 508 WedgePart, 132 UnionOperation, 10 CornerWedgePart]
        ├── chunk36 (Model, desc=2326)
        │   ├── Mountain (Model, desc=15)
        │   │   └── [15 geometry/asset children: 12 Part, 3 UnionOperation]
        │   ├── Door (Model, desc=2)
        │   │   └── [2 geometry/asset children: 1 StringValue, 1 Part]
        │   ├── RockSmash (Model, desc=4)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 StringValue, 1 NumberValue]
        │   ├── RockSmash (Model, desc=4)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 StringValue, 1 NumberValue]
        │   ├── RockSmash (Model, desc=3)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 StringValue]
        │   ├── Grass (Model, desc=778)
        │   │   └── [389 geometry/asset children: 389 Part]
        │   ├── MGrass (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Schoolgirl (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Camper (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Miltank1 (Model, desc=50)
        │   │   └── [40 geometry/asset children: 31 UnionOperation, 9 Part]
        │   ├── Gentleman (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=27)
        │   │   └── [21 geometry/asset children: 9 Part, 8 WedgePart, 4 CornerWedgePart]
        │   ├── RockClimb (Model, desc=90)
        │   │   └── [46 geometry/asset children: 45 Part, 1 StringValue]
        │   ├── RockSmash (Model, desc=4)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 StringValue, 1 NumberValue]
        │   ├── Gate (Model, desc=78)
        │   │   └── [63 geometry/asset children: 52 Part, 10 WedgePart, 1 Model]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Picnicker (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Adventurer (Model, desc=16)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid, 1 Shirt, 1 NumberValue]
        │   ├── HackableShrubbery (Model, desc=10)
        │   │   └── [5 geometry/asset children: 2 Part, 1 StringValue, 1 Model, 1 UnionOperation]
        │   ├── HackableShrubbery (Model, desc=10)
        │   │   └── [5 geometry/asset children: 2 Part, 1 StringValue, 1 Model, 1 UnionOperation]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Miltank2 (Model, desc=50)
        │   │   └── [40 geometry/asset children: 31 UnionOperation, 9 Part]
        │   ├── Door (Model, desc=11)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── Model (Model, desc=97)
        │   │   └── [89 geometry/asset children: 85 Part, 4 WedgePart]
        │   └── [948 leaf primitives: 593 Part, 285 WedgePart, 61 UnionOperation, 9 CornerWedgePart]
        ├── chunk37 (Model, desc=469)
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   └── [407 leaf primitives: 238 Part, 147 WedgePart, 11 UnionOperation, 10 MeshPart, 1 Accoutrement]
        ├── chunk32 (Model, desc=985)
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── PuzzleBase (Model, desc=22)
        │   │   └── [5 geometry/asset children: 4 Part, 1 Model]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=25)
        │   │   └── [13 geometry/asset children: 5 Part, 3 Model, 3 UnionOperation, 2 WedgePart]
        │   ├── #RestartPuzzleJ (Model, desc=8)
        │   │   └── [8 geometry/asset children: 6 Part, 1 WedgePart, 1 StringValue]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Puzzle (Model, desc=38)
        │   │   └── [38 geometry/asset children: 38 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Lanterns (Model, desc=89)
        │   │   └── [4 geometry/asset children: 4 Model]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 5 Part, 4 WedgePart]
        │   └── [96 leaf primitives: 66 Part, 26 WedgePart, 4 UnionOperation]
        ├── gym7 (Model, desc=442, scripts=1)
        │   ├── Badge7 (Model, desc=11)
        │   │   └── [8 geometry/asset children: 4 UnionOperation, 4 Part]
        │   ├── info (Model, desc=19, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Leader (Model, desc=16)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Schoolgirl (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Schoolgirl (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Schoolgirl (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Student (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Student (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   └── [302 leaf primitives: 259 UnionOperation, 43 Part]
        ├── chunk33 (Model, desc=1256)
        │   ├── Model (Model, desc=14)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Mummy (Model, desc=21)
        │   │   └── [14 geometry/asset children: 6 Part, 5 CharacterMesh, 1 Humanoid, 1 BoolValue, 1 Model]
        │   ├── Model (Model, desc=41)
        │   │   └── [35 geometry/asset children: 35 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=7)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Ropes (Model, desc=58)
        │   │   └── [8 geometry/asset children: 8 Model]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── InvisibleWalls (Model, desc=26)
        │   │   └── [26 geometry/asset children: 26 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=182)
        │   │   └── [12 geometry/asset children: 12 Model]
        │   ├── Model (Model, desc=24)
        │   │   └── [6 geometry/asset children: 6 Model]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model)
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=19)
        │   │   └── [19 geometry/asset children: 19 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model)
        │   ├── Model (Model)
        │   ├── Model (Model, desc=24)
        │   │   └── [6 geometry/asset children: 6 Model]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model)
        │   ├── Model (Model, desc=2)
        │   │   └── [1 geometry/asset children: 1 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=41)
        │   │   └── [11 geometry/asset children: 6 Part, 5 Model]
        │   ├── Model (Model, desc=95)
        │   │   └── [14 geometry/asset children: 8 Model, 6 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── RockSmash (Model, desc=3)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 StringValue]
        │   ├── Model (Model, desc=95)
        │   │   └── [19 geometry/asset children: 19 Model]
        │   ├── Pillar (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 MeshPart]
        │   ├── Model (Model)
        │   ├── Model (Model, desc=140)
        │   │   └── [19 geometry/asset children: 11 Model, 8 Part]
        │   ├── Torch (Model, desc=6)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Sarcophagus (Model, desc=5)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Model (Model, desc=25)
        │   │   └── [6 geometry/asset children: 6 Model]
        │   ├── Model (Model, desc=25)
        │   │   └── [6 geometry/asset children: 6 Model]
        │   ├── Model (Model, desc=25)
        │   │   └── [6 geometry/asset children: 6 Model]
        │   ├── Model (Model, desc=25)
        │   │   └── [6 geometry/asset children: 6 Model]
        │   └── [130 leaf primitives: 118 Part, 8 UnionOperation, 4 WedgePart]
        ├── chunk20 (Model, desc=4931, scripts=17)
        │   ├── Ashgrendealer (Model, desc=15)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Shipool (Model, desc=21)
        │   │   └── [15 geometry/asset children: 11 Part, 1 Humanoid, 1 Pants, 1 Shirt, 1 ShirtGraphic]
        │   ├── Cars (Model, desc=110)
        │   │   └── [3 geometry/asset children: 3 Model]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Model (Model, desc=55)
        │   │   └── [9 geometry/asset children: 7 Part, 2 Model]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 WedgePart, 1 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [7 geometry/asset children: 4 WedgePart, 3 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 14 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [6 geometry/asset children: 4 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 13 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 1 MeshPart, 1 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Model (Model, desc=120)
        │   │   └── [64 geometry/asset children: 56 Part, 8 UnionOperation]
        │   ├── Model (Model, desc=8)
        │   │   └── [7 geometry/asset children: 4 WedgePart, 3 Part]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 12 Part, 4 UnionOperation]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [7 geometry/asset children: 4 WedgePart, 3 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [7 geometry/asset children: 4 WedgePart, 3 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [15 geometry/asset children: 11 Part, 4 UnionOperation]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 WedgePart, 1 Part]
        │   ├── Model (Model, desc=43)
        │   │   └── [43 geometry/asset children: 43 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 1 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=40)
        │   │   └── [7 geometry/asset children: 5 Model, 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 1 MeshPart, 1 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=55)
        │   │   └── [9 geometry/asset children: 7 Part, 2 Model]
        │   ├── Model (Model, desc=56)
        │   │   └── [16 geometry/asset children: 11 Part, 5 Model]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 4 WedgePart, 2 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=132)
        │   │   └── [34 geometry/asset children: 27 Part, 7 Model]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=56)
        │   │   └── [16 geometry/asset children: 11 Part, 5 Model]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 1 MeshPart, 1 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 10 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=55)
        │   │   └── [9 geometry/asset children: 7 Part, 2 Model]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 8 WedgePart, 4 Part]
        │   ├── Model (Model, desc=27)
        │   │   └── [27 geometry/asset children: 18 WedgePart, 9 Part]
        │   ├── Model (Model, desc=55)
        │   │   └── [9 geometry/asset children: 7 Part, 2 Model]
        │   ├── Model (Model, desc=122)
        │   │   └── [24 geometry/asset children: 17 Part, 7 Model]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=55)
        │   │   └── [9 geometry/asset children: 7 Part, 2 Model]
        │   ├── Door (Model, desc=6)
        │   │   └── [6 geometry/asset children: 5 Part, 1 StringValue]
        │   ├── Model (Model, desc=21)
        │   │   └── [13 geometry/asset children: 13 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=57)
        │   │   └── [10 geometry/asset children: 8 Part, 2 Model]
        │   ├── Model (Model, desc=57)
        │   │   └── [10 geometry/asset children: 8 Part, 2 Model]
        │   ├── Door (Model, desc=6)
        │   │   └── [6 geometry/asset children: 5 Part, 1 StringValue]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 1 MeshPart, 1 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 1 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 8 WedgePart, 4 Part]
        │   ├── Model (Model, desc=57)
        │   │   └── [10 geometry/asset children: 8 Part, 2 Model]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 1 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 1 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=57)
        │   │   └── [10 geometry/asset children: 8 Part, 2 Model]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 4 WedgePart, 2 Part]
        │   ├── Model (Model, desc=57)
        │   │   └── [10 geometry/asset children: 8 Part, 2 Model]
        │   ├── Model (Model, desc=19)
        │   │   └── [15 geometry/asset children: 10 Part, 5 WedgePart]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 5 WedgePart, 4 Part]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 12 Part, 4 UnionOperation]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=108)
        │   │   └── [101 geometry/asset children: 94 Part, 7 UnionOperation]
        │   ├── Model (Model, desc=24)
        │   │   └── [3 geometry/asset children: 2 Part, 1 Model]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=37)
        │   │   └── [25 geometry/asset children: 21 Part, 4 UnionOperation]
        │   ├── Model (Model, desc=13)
        │   │   └── [13 geometry/asset children: 13 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=105)
        │   │   └── [97 geometry/asset children: 90 Part, 7 UnionOperation]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=7)
        │   │   └── [4 geometry/asset children: 2 WedgePart, 1 Part, 1 Model]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 WedgePart, 1 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 WedgePart, 1 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 WedgePart, 1 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 WedgePart, 1 Part]
        │   ├── Model (Model, desc=12)
        │   │   └── [8 geometry/asset children: 4 UnionOperation, 4 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 WedgePart, 1 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 WedgePart, 1 Part]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 12 Part, 4 UnionOperation]
        │   ├── Model (Model, desc=56)
        │   │   └── [16 geometry/asset children: 11 Part, 5 Model]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 12 Part, 4 UnionOperation]
        │   ├── Model (Model, desc=55)
        │   │   └── [9 geometry/asset children: 7 Part, 2 Model]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=19)
        │   │   └── [6 geometry/asset children: 5 Part, 1 Model]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 8 WedgePart, 4 Part]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 12 Part, 4 UnionOperation]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 8 WedgePart, 4 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 6 WedgePart, 3 Part]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Door (Model, desc=5)
        │   │   └── [5 geometry/asset children: 4 Part, 1 StringValue]
        │   ├── LightSet (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 6 WedgePart, 3 Part]
        │   ├── Model (Model, desc=33)
        │   │   └── [33 geometry/asset children: 33 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── EmporiumSign (Model, desc=10)
        │   │   └── [7 geometry/asset children: 3 UnionOperation, 3 Part, 1 MeshPart]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 1 MeshPart, 1 Part]
        │   ├── Door (Model, desc=6)
        │   │   └── [6 geometry/asset children: 5 Part, 1 StringValue]
        │   ├── Door (Model, desc=6)
        │   │   └── [6 geometry/asset children: 5 Part, 1 StringValue]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── heftyheftyhefty (Model, desc=24, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [18 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── youcanbattleifyouwannoo (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── LightSet (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── sushigross (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── dasacow4shur (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── hipperhipster (Model, desc=35, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [13 geometry/asset children: 10 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── ilikeballshowboutyou (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── movealong (Model, desc=19, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── pirateslifesux (Model, desc=15)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── garble (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── ramblinboutcars (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Mannequins (Model, desc=122)
        │   │   └── [10 geometry/asset children: 10 Model]
        │   ├── shaa (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── wowpretty (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── stopkillingtheplanet (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── yetimnotevenwearingit (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── EclipseBlockadeParts (Model, desc=7)
        │   │   └── [7 geometry/asset children: 4 WedgePart, 3 Part]
        │   ├── Jake (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── EclipseGrunt4 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── ChunkGerald (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── EclipseGrunt1 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Tess (Model, desc=16)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── EclipseGrunt3 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── EclipseGrunt2 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Part (Part, desc=7)
        │   │   └── [7 geometry/asset children: 6 Texture, 1 SpecialMesh]
        │   ├── Part (Part, desc=7)
        │   │   └── [7 geometry/asset children: 6 Texture, 1 SpecialMesh]
        │   ├── Part (Part, desc=7)
        │   │   └── [7 geometry/asset children: 6 Texture, 1 SpecialMesh]
        │   ├── Part (Part, desc=7)
        │   │   └── [7 geometry/asset children: 6 Texture, 1 SpecialMesh]
        │   ├── Part (Part, desc=7)
        │   │   └── [7 geometry/asset children: 6 Texture, 1 SpecialMesh]
        │   ├── Part (Part, desc=7)
        │   │   └── [7 geometry/asset children: 6 Texture, 1 SpecialMesh]
        │   ├── Part (Part, desc=7)
        │   │   └── [7 geometry/asset children: 6 Texture, 1 SpecialMesh]
        │   ├── Part (Part, desc=7)
        │   │   └── [7 geometry/asset children: 6 Texture, 1 SpecialMesh]
        │   ├── Part (Part, desc=7)
        │   │   └── [7 geometry/asset children: 6 Texture, 1 SpecialMesh]
        │   └── [1061 leaf primitives: 1011 Part, 30 UnionOperation, 20 WedgePart]
        ├── chunk46 (Model, desc=615, scripts=3)
        │   ├── Door (Model, desc=12)
        │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 11 Part, 3 WedgePart]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 11 Part, 3 WedgePart]
        │   ├── laz (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Door (Model, desc=12)
        │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 11 Part, 3 WedgePart]
        │   ├── Gym (Model, desc=18)
        │   │   └── [15 geometry/asset children: 11 Part, 3 WedgePart, 1 Model]
        │   ├── Gate (Model, desc=139)
        │   │   └── [129 geometry/asset children: 108 Part, 20 WedgePart, 1 Model]
        │   ├── Tess (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Leader (Model, desc=16)
        │   │   └── [13 geometry/asset children: 8 Part, 1 Humanoid, 1 Accessory, 1 Pants, 1 Shirt, 1 BodyColors]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── sad (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Shirt, 1 Pants, 1 Humanoid]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Door (Model, desc=12)
        │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
        │   ├── Pokemon Center (Model, desc=116)
        │   │   └── [116 geometry/asset children: 78 Part, 36 WedgePart, 2 UnionOperation]
        │   ├── EclipseGrunt (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Gate (Model, desc=139)
        │   │   └── [129 geometry/asset children: 108 Part, 20 WedgePart, 1 Model]
        │   └── [17 leaf primitives: 17 Part]
        ├── chunk41 (Model, desc=476)
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 MeshPart]
        │   ├── invisible (Model, desc=26)
        │   │   └── [26 geometry/asset children: 26 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 MeshPart]
        │   ├── Model (Model, desc=44)
        │   │   └── [34 geometry/asset children: 21 WedgePart, 12 Part, 1 NumberValue]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   └── [326 leaf primitives: 211 Part, 74 WedgePart, 24 MeshPart, 17 UnionOperation]
        ├── chunk12 (Model, desc=2759, scripts=3)
        │   ├── Model (Model, desc=9)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=30)
        │   │   └── [30 geometry/asset children: 30 Part]
        │   ├── Model (Model, desc=1)
        │   │   └── [1 geometry/asset children: 1 Part]
        │   ├── Tree (Model, desc=35)
        │   │   └── [35 geometry/asset children: 34 Part, 1 StringValue]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=25)
        │   │   └── [25 geometry/asset children: 25 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=25)
        │   │   └── [25 geometry/asset children: 25 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Gate (Model, desc=78)
        │   │   └── [78 geometry/asset children: 66 Part, 12 WedgePart]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=25)
        │   │   └── [25 geometry/asset children: 25 Part]
        │   ├── Gate (Model, desc=78)
        │   │   └── [78 geometry/asset children: 66 Part, 12 WedgePart]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Curve (Model, desc=12)
        │   │   └── [12 geometry/asset children: 12 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Tree (Model, desc=35)
        │   │   └── [35 geometry/asset children: 34 Part, 1 StringValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Tree (Model, desc=35)
        │   │   └── [35 geometry/asset children: 34 Part, 1 StringValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 UnionOperation]
        │   ├── Model (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 UnionOperation]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 UnionOperation]
        │   ├── Grass (Model, desc=1010)
        │   │   └── [505 geometry/asset children: 505 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 UnionOperation]
        │   ├── Model (Model, desc=74)
        │   │   └── [74 geometry/asset children: 72 Part, 2 WedgePart]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Tree (Model, desc=35)
        │   │   └── [35 geometry/asset children: 34 Part, 1 StringValue]
        │   ├── Tree (Model, desc=35)
        │   │   └── [35 geometry/asset children: 34 Part, 1 StringValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Gate (Model, desc=78)
        │   │   └── [78 geometry/asset children: 66 Part, 12 WedgePart]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── MGrass (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Jake (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Model (Model, desc=22)
        │   │   └── [12 geometry/asset children: 10 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 UnionOperation]
        │   ├── treehistory (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Journalist (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Shirt, 1 Pants, 1 Humanoid, 1 NumberValue]
        │   ├── Picnicker (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── loner (Model, desc=16, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Camper (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Gate (Model, desc=78)
        │   │   └── [78 geometry/asset children: 66 Part, 12 WedgePart]
        │   ├── Hiker (Model, desc=24)
        │   │   └── [19 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Bug Catcher (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Model (Model, desc=48)
        │   │   └── [48 geometry/asset children: 48 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Tess (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Door (Model, desc=12)
        │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
        │   ├── Bird Keeper (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Worker (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   └── [296 leaf primitives: 275 Part, 14 WedgePart, 5 CornerWedgePart, 2 UnionOperation]
        ├── chunk16 (Model, desc=2474, scripts=2)
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=29)
        │   │   └── [25 geometry/asset children: 17 Part, 4 WedgePart, 4 CornerWedgePart]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=21)
        │   │   └── [17 geometry/asset children: 9 Part, 4 WedgePart, 4 CornerWedgePart]
        │   ├── Model (Model, desc=21)
        │   │   └── [17 geometry/asset children: 9 Part, 4 WedgePart, 4 CornerWedgePart]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── RockSlide (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=29)
        │   │   └── [25 geometry/asset children: 17 Part, 4 WedgePart, 4 CornerWedgePart]
        │   ├── RockSlide (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── RockSmash (Model, desc=3)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 StringValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=25)
        │   │   └── [25 geometry/asset children: 25 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── stuckincave (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Journalist (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Shirt, 1 Pants, 1 Humanoid, 1 NumberValue]
        │   ├── carefulyall (Model, desc=24, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [18 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Rookie (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Adventurer (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid, 1 Shirt, 1 NumberValue]
        │   ├── Hiker (Model, desc=24)
        │   │   └── [19 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Model (Model, desc=26)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 15 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── RockSlide (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=106)
        │   │   └── [105 geometry/asset children: 105 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Black Belt (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Collector (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── RockClimb (Model, desc=274)
        │   │   └── [138 geometry/asset children: 137 Part, 1 StringValue]
        │   └── [1335 leaf primitives: 1295 Part, 37 WedgePart, 3 CornerWedgePart]
        ├── chunk10 (Model, desc=3124)
        │   ├── MGrass (Model, desc=17)
        │   │   └── [17 geometry/asset children: 17 Part]
        │   ├── Gate (Model, desc=76)
        │   │   └── [76 geometry/asset children: 64 Part, 12 WedgePart]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── ChristmasTrees (Model, desc=176)
        │   │   └── [16 geometry/asset children: 16 Model]
        │   ├── Artist (Model, desc=24)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── HackableShrubbery (Model, desc=10)
        │   │   └── [5 geometry/asset children: 2 Part, 1 StringValue, 1 Model, 1 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Jake (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=22)
        │   │   └── [22 geometry/asset children: 22 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=9)
        │   │   └── [3 geometry/asset children: 3 Model]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── SpiritombWell (Model, desc=35)
        │   │   └── [26 geometry/asset children: 22 Part, 2 WedgePart, 1 StringValue, 1 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Easel (Model, desc=6)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Grass (Model, desc=1414)
        │   │   └── [707 geometry/asset children: 707 Part]
        │   ├── HackableShrubbery (Model, desc=10)
        │   │   └── [5 geometry/asset children: 2 Part, 1 StringValue, 1 Model, 1 UnionOperation]
        │   ├── MrsClaus (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   └── [668 leaf primitives: 583 Part, 56 UnionOperation, 29 WedgePart]
        ├── gym5 (Model, desc=1955, scripts=2)
        │   ├── Fixture (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── AllDirt (Model, desc=376)
        │   │   └── [376 geometry/asset children: 376 Part]
        │   ├── Fixture (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=80)
        │   │   └── [80 geometry/asset children: 80 Part]
        │   ├── Model (Model, desc=80)
        │   │   └── [80 geometry/asset children: 80 Part]
        │   ├── Model (Model, desc=80)
        │   │   └── [80 geometry/asset children: 80 Part]
        │   ├── AllStone (Model, desc=553)
        │   │   └── [553 geometry/asset children: 553 Part]
        │   ├── Fixture (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=80)
        │   │   └── [80 geometry/asset children: 80 Part]
        │   ├── CaveDoorFade (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Miner (Model, desc=19, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [13 geometry/asset children: 10 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Badge5 (Model, desc=20)
        │   │   └── [19 geometry/asset children: 18 UnionOperation, 1 Part]
        │   ├── Miner (Model, desc=19)
        │   │   └── [14 geometry/asset children: 10 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Miner (Model, desc=19)
        │   │   └── [14 geometry/asset children: 10 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Fixture (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Miner (Model, desc=19)
        │   │   └── [14 geometry/asset children: 10 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── CaveWalls (Model, desc=133)
        │   │   └── [131 geometry/asset children: 131 Part]
        │   ├── Model (Model, desc=80)
        │   │   └── [80 geometry/asset children: 80 Part]
        │   ├── Miner (Model, desc=19)
        │   │   └── [14 geometry/asset children: 10 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Greeter (Model, desc=19, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── LeaderRyan (Model, desc=28)
        │   │   └── [15 geometry/asset children: 12 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   └── [276 leaf primitives: 196 Part, 80 TrussPart]
        ├── chunk8 (Model, desc=2632, scripts=1)
        │   ├── CaveInfo (Model, desc=24, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [18 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Grass (Model, desc=842)
        │   │   └── [421 geometry/asset children: 421 Part]
        │   ├── Model (Model, desc=89)
        │   │   └── [67 geometry/asset children: 67 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=89)
        │   │   └── [67 geometry/asset children: 67 Part]
        │   ├── BidoofObserver (Model, desc=24)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=38)
        │   │   └── [38 geometry/asset children: 38 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Rebellious Girl (Model, desc=24)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Model (Model, desc=38)
        │   │   └── [38 geometry/asset children: 38 Part]
        │   ├── Model (Model, desc=89)
        │   │   └── [67 geometry/asset children: 67 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── WaterWheel (Model, desc=51)
        │   │   └── [5 geometry/asset children: 4 Part, 1 Model]
        │   ├── DamStuff (Model, desc=189)
        │   │   └── [5 geometry/asset children: 4 Model, 1 Part]
        │   ├── NormalWater (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=66)
        │   │   └── [28 geometry/asset children: 27 Part, 1 Model]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── Door (Model, desc=6)
        │   │   └── [5 geometry/asset children: 4 Part, 1 StringValue]
        │   ├── MGrass (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=119)
        │   │   └── [101 geometry/asset children: 97 Part, 3 WedgePart, 1 Model]
        │   ├── Rising Star (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Model (Model, desc=59)
        │   │   └── [59 geometry/asset children: 55 Part, 4 WedgePart]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=25)
        │   │   └── [25 geometry/asset children: 25 Part]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=18)
        │   │   └── [18 geometry/asset children: 18 Part]
        │   ├── Door (Model, desc=8)
        │   │   └── [5 geometry/asset children: 3 Part, 1 StringValue, 1 Model]
        │   ├── Gate (Model, desc=134)
        │   │   └── [134 geometry/asset children: 114 Part, 20 WedgePart]
        │   ├── Cool Trainer (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   └── [524 leaf primitives: 430 Part, 74 WedgePart, 20 UnionOperation]
        ├── chunk4 (Model, desc=2827)
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Gate (Model, desc=144)
        │   │   └── [134 geometry/asset children: 113 Part, 20 WedgePart, 1 Model]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 WedgePart, 1 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=117)
        │   │   └── [116 geometry/asset children: 83 Part, 33 WedgePart]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Gate (Model, desc=144)
        │   │   └── [134 geometry/asset children: 113 Part, 20 WedgePart, 1 Model]
        │   ├── RockSmash (Model, desc=3)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 StringValue]
        │   ├── Crypt (Model, desc=31)
        │   │   └── [31 geometry/asset children: 31 Part]
        │   ├── Wsly (Model, desc=27)
        │   │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── RopeCage (Model, desc=41)
        │   │   └── [22 geometry/asset children: 20 Part, 2 Model]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Rebellious Girl (Model, desc=16)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Camper (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── GraveyardGrass (Model, desc=22)
        │   │   └── [22 geometry/asset children: 22 Part]
        │   ├── Camper (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Hiker (Model, desc=24)
        │   │   └── [19 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Hiker (Model, desc=24)
        │   │   └── [19 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Picnicker (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Black Belt (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Grass (Model, desc=1506)
        │   │   └── [753 geometry/asset children: 753 Part]
        │   ├── MGrass (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Bug Catcher (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   └── [446 leaf primitives: 427 Part, 19 WedgePart]
        ├── chunk15 (Model, desc=4541, scripts=5)
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Gate (Model, desc=78)
        │   │   └── [78 geometry/asset children: 66 Part, 12 WedgePart]
        │   ├── Model (Model, desc=52)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=57)
        │   │   └── [10 geometry/asset children: 8 Part, 2 Model]
        │   ├── Model (Model, desc=57)
        │   │   └── [10 geometry/asset children: 8 Part, 2 Model]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=52)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=52)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=52)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=52)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=57)
        │   │   └── [10 geometry/asset children: 8 Part, 2 Model]
        │   ├── Model (Model, desc=57)
        │   │   └── [10 geometry/asset children: 8 Part, 2 Model]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=22)
        │   │   └── [22 geometry/asset children: 22 Part]
        │   ├── Model (Model, desc=616)
        │   │   └── [462 geometry/asset children: 308 UnionOperation, 154 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=128)
        │   │   └── [96 geometry/asset children: 64 UnionOperation, 32 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── HoneyTree (Model, desc=8)
        │   │   └── [7 geometry/asset children: 4 Part, 2 UnionOperation, 1 StringValue]
        │   ├── Model (Model, desc=10)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=284)
        │   │   └── [213 geometry/asset children: 142 UnionOperation, 71 Part]
        │   ├── Model (Model, desc=85)
        │   │   └── [84 geometry/asset children: 68 Part, 16 WedgePart]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 4 WedgePart, 3 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 4 WedgePart, 3 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 4 WedgePart, 3 Part, 1 UnionOperation]
        │   ├── Windmill (Model, desc=6)
        │   │   └── [5 geometry/asset children: 3 UnionOperation, 2 Part]
        │   ├── Windmill (Model, desc=6)
        │   │   └── [5 geometry/asset children: 3 UnionOperation, 2 Part]
        │   ├── Windmill (Model, desc=6)
        │   │   └── [5 geometry/asset children: 3 UnionOperation, 2 Part]
        │   ├── Windmill (Model, desc=23)
        │   │   └── [22 geometry/asset children: 12 WedgePart, 10 Part]
        │   ├── MGrass (Model, desc=17)
        │   │   └── [17 geometry/asset children: 17 Part]
        │   ├── Grass (Model, desc=1414)
        │   │   └── [707 geometry/asset children: 707 Part]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── windinfo (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── generousrepel (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Absol (Model, desc=177)
        │   │   └── [13 geometry/asset children: 12 Model, 1 Part]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── Gentleman (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Beekeeper (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Jake (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── MiscGrass (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Door (Model, desc=6)
        │   │   └── [5 geometry/asset children: 4 Part, 1 StringValue]
        │   ├── windmusic (Model, desc=24, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [18 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── explainwindmills (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── adventurer (Model, desc=16, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid, 1 Shirt]
        │   ├── Black Belt (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Schoolboy (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Tess (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   └── [533 leaf primitives: 495 Part, 23 WedgePart, 15 UnionOperation]
        ├── chunk7 (Model, desc=818)
        │   ├── grunt2 (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Eclipse Grunt (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Hiker (Model, desc=24)
        │   │   └── [19 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Groudon (Model, desc=159)
        │   │   └── [8 geometry/asset children: 7 Model, 1 Part]
        │   ├── grunt1 (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Eclipse Grunt (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Eclipse Grunt (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── RockClimb (Model, desc=42)
        │   │   └── [22 geometry/asset children: 21 Part, 1 StringValue]
        │   ├── grunt3 (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Eclipse Grunt (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── EclipseAdmin (Model, desc=17)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   └── [361 leaf primitives: 337 Part, 23 WedgePart, 1 UnionOperation]
        ├── chunk17 (Model, desc=2294, scripts=1)
        │   ├── Flowers (Model, desc=1164)
        │   │   └── [873 geometry/asset children: 582 UnionOperation, 291 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Grass (Model, desc=508)
        │   │   └── [254 geometry/asset children: 254 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Pokemon Center (Model, desc=116)
        │   │   └── [116 geometry/asset children: 78 Part, 36 WedgePart, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── MGrass (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── flowersniffer (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Bird Keeper (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Hiker (Model, desc=24)
        │   │   └── [19 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Camper (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   └── [340 leaf primitives: 282 Part, 58 WedgePart]
        ├── chunk2 (Model, desc=3699, scripts=7)
        │   ├── Model (Model, desc=5)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Gate (Model, desc=144)
        │   │   └── [134 geometry/asset children: 113 Part, 20 WedgePart, 1 Model]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=22)
        │   │   └── [15 geometry/asset children: 15 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [15 geometry/asset children: 15 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [15 geometry/asset children: 15 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [15 geometry/asset children: 15 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [15 geometry/asset children: 15 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [15 geometry/asset children: 15 Part]
        │   ├── Lass (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── becky (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Picnicker (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── britney (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Student (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Model (Model, desc=28)
        │   │   └── [28 geometry/asset children: 28 Part]
        │   ├── Fences (Model, desc=193)
        │   │   └── [193 geometry/asset children: 193 UnionOperation]
        │   ├── Model (Model, desc=18)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=73)
        │   │   └── [73 geometry/asset children: 73 Part]
        │   ├── Model (Model, desc=18)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=22)
        │   │   └── [15 geometry/asset children: 15 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Door (Model, desc=11)
        │   │   └── [7 geometry/asset children: 6 Part, 1 StringValue]
        │   ├── Model (Model, desc=11)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=11)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=11)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=11)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── fancypants (Model, desc=21, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Bug Catcher (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Construction (Model, desc=37)
        │   │   └── [6 geometry/asset children: 4 Part, 2 Model]
        │   ├── Camper (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── rockclimbinfo (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── WorkerBob (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── fancyshorts (Model, desc=22, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Model (Model, desc=57)
        │   │   └── [57 geometry/asset children: 36 WedgePart, 21 Part]
        │   ├── Model (Model, desc=44)
        │   │   └── [44 geometry/asset children: 44 Part]
        │   ├── RockClimb (Model, desc=26)
        │   │   └── [14 geometry/asset children: 13 Part, 1 StringValue]
        │   ├── Model (Model, desc=5)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Grass (Model, desc=1034)
        │   │   └── [517 geometry/asset children: 517 Part]
        │   ├── Model (Model, desc=17)
        │   │   └── [17 geometry/asset children: 17 Part]
        │   ├── MGrass (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 10 Part, 2 WedgePart]
        │   ├── Door (Model, desc=12)
        │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
        │   ├── pcinfo (Model, desc=24, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Model (Model, desc=44)
        │   │   └── [44 geometry/asset children: 44 Part]
        │   ├── Model (Model, desc=61)
        │   │   └── [61 geometry/asset children: 41 WedgePart, 20 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Pokemon Center (Model, desc=116)
        │   │   └── [116 geometry/asset children: 78 Part, 36 WedgePart, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=11)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Door (Model, desc=12)
        │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 10 Part, 2 WedgePart]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=17)
        │   │   └── [17 geometry/asset children: 17 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=11)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Gate (Model, desc=144)
        │   │   └── [134 geometry/asset children: 113 Part, 20 WedgePart, 1 Model]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 7 Part, 1 WedgePart]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   └── [650 leaf primitives: 605 Part, 44 WedgePart, 1 CornerWedgePart]
        ├── chunk39 (Model, desc=4245, scripts=12)
        │   ├── Model (Model, desc=13)
        │   │   └── [13 geometry/asset children: 13 Part]
        │   ├── npc10 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Tess (Model, desc=16)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── npc1 (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Model (Model, desc=9)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=34)
        │   │   └── [28 geometry/asset children: 19 WedgePart, 9 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=40)
        │   │   └── [3 geometry/asset children: 3 Model]
        │   ├── npc3 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── GymFront (Model, desc=46)
        │   │   └── [45 geometry/asset children: 29 Part, 10 WedgePart, 6 UnionOperation]
        │   ├── npc12 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── npc5 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── npc4 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Door (Model, desc=21)
        │   │   └── [17 geometry/asset children: 16 Part, 1 StringValue]
        │   ├── Door (Model, desc=21)
        │   │   └── [17 geometry/asset children: 16 Part, 1 StringValue]
        │   ├── Door (Model, desc=21)
        │   │   └── [17 geometry/asset children: 16 Part, 1 StringValue]
        │   ├── npc6 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── npc8 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Door (Model, desc=21)
        │   │   └── [17 geometry/asset children: 16 Part, 1 StringValue]
        │   ├── Door (Model, desc=21)
        │   │   └── [17 geometry/asset children: 16 Part, 1 StringValue]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=8)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=8)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=2)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=8)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=40)
        │   │   └── [3 geometry/asset children: 3 Model]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [4 geometry/asset children: 3 MeshPart, 1 Model]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=8)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=8)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=16)
        │   │   └── [9 geometry/asset children: 7 Part, 2 MeshPart]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Model (Model, desc=26)
        │   │   └── [20 geometry/asset children: 15 WedgePart, 4 Part, 1 NumberValue]
        │   ├── Model (Model, desc=10)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=16)
        │   │   └── [9 geometry/asset children: 7 Part, 2 MeshPart]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [4 geometry/asset children: 3 MeshPart, 1 Model]
        │   ├── Model (Model, desc=1)
        │   │   └── [1 geometry/asset children: 1 UnionOperation]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [4 geometry/asset children: 3 WedgePart, 1 Model]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 14 Part, 2 WedgePart]
        │   ├── Model (Model, desc=16)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Gate (Model, desc=74)
        │   │   └── [31 geometry/asset children: 28 Part, 3 Model]
        │   ├── Model (Model, desc=10)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=55)
        │   │   └── [38 geometry/asset children: 35 Part, 3 Model]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=20)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=16)
        │   │   └── [9 geometry/asset children: 7 Part, 2 MeshPart]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=16)
        │   │   └── [9 geometry/asset children: 7 Part, 2 MeshPart]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [13 geometry/asset children: 13 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=40)
        │   │   └── [3 geometry/asset children: 3 Model]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 UnionOperation]
        │   ├── Model (Model, desc=8)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=8)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=20)
        │   │   └── [20 geometry/asset children: 12 Part, 8 WedgePart]
        │   ├── Model (Model, desc=8)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 UnionOperation]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=12)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 MeshPart]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=40)
        │   │   └── [3 geometry/asset children: 3 Model]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=8)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=55)
        │   │   └── [9 geometry/asset children: 7 Part, 2 Model]
        │   ├── Model (Model, desc=40)
        │   │   └── [3 geometry/asset children: 3 Model]
        │   ├── Model (Model, desc=40)
        │   │   └── [3 geometry/asset children: 3 Model]
        │   ├── Model (Model, desc=40)
        │   │   └── [3 geometry/asset children: 3 Model]
        │   ├── Model (Model, desc=41)
        │   │   └── [3 geometry/asset children: 3 Model]
        │   ├── Model (Model, desc=40)
        │   │   └── [3 geometry/asset children: 3 Model]
        │   ├── Model (Model, desc=40)
        │   │   └── [3 geometry/asset children: 3 Model]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Model (Model, desc=13)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=55)
        │   │   └── [9 geometry/asset children: 7 Part, 2 Model]
        │   ├── Model (Model, desc=55)
        │   │   └── [9 geometry/asset children: 7 Part, 2 Model]
        │   ├── Model (Model, desc=55)
        │   │   └── [9 geometry/asset children: 7 Part, 2 Model]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Gate (Model, desc=70)
        │   │   └── [47 geometry/asset children: 44 Part, 2 WedgePart, 1 Model]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── npc11 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── npc2 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Door (Model, desc=30)
        │   │   └── [4 geometry/asset children: 2 Model, 1 StringValue, 1 Part]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Door (Model, desc=21)
        │   │   └── [17 geometry/asset children: 16 Part, 1 StringValue]
        │   ├── Door (Model, desc=21)
        │   │   └── [17 geometry/asset children: 16 Part, 1 StringValue]
        │   ├── Door (Model, desc=21)
        │   │   └── [17 geometry/asset children: 16 Part, 1 StringValue]
        │   ├── npc7 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid, 1 Shirt]
        │   ├── Door (Model, desc=21)
        │   │   └── [17 geometry/asset children: 16 Part, 1 StringValue]
        │   ├── npc9 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Gerald (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Model (Model, desc=6)
        │   │   └── [5 geometry/asset children: 3 Part, 2 WedgePart]
        │   └── [1413 leaf primitives: 1003 Part, 303 WedgePart, 68 UnionOperation, 39 MeshPart]
        ├── chunk18 (Model, desc=2650, scripts=2)
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── notCutOut (Model, desc=24, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [18 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 6 WedgePart, 6 Part]
        │   ├── Model (Model, desc=17)
        │   │   └── [6 geometry/asset children: 5 Part, 1 Model]
        │   ├── Model (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Imaginaerum (Model, desc=16)
        │   │   └── [11 geometry/asset children: 9 Part, 1 Pants, 1 Humanoid]
        │   ├── BlimpBridge (Model, desc=10)
        │   │   └── [10 geometry/asset children: 9 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=24)
        │   │   └── [8 geometry/asset children: 7 Part, 1 Model]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=17)
        │   │   └── [6 geometry/asset children: 5 Part, 1 Model]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 6 WedgePart, 6 Part]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 6 WedgePart, 6 Part]
        │   ├── Model (Model, desc=152)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=34)
        │   │   └── [34 geometry/asset children: 32 Part, 2 WedgePart]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 10 Part, 2 WedgePart]
        │   ├── Model (Model, desc=53)
        │   │   └── [53 geometry/asset children: 53 Part]
        │   ├── Model (Model, desc=24)
        │   │   └── [12 geometry/asset children: 12 Part]
        │   ├── Model (Model, desc=20)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Grass (Model, desc=564)
        │   │   └── [282 geometry/asset children: 282 Part]
        │   ├── taleOfEntei (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Tree (Model, desc=12)
        │   │   └── [4 geometry/asset children: 3 Part, 1 Model]
        │   ├── Tree (Model, desc=18)
        │   │   └── [6 geometry/asset children: 5 Part, 1 Model]
        │   ├── Tree (Model, desc=18)
        │   │   └── [6 geometry/asset children: 5 Part, 1 Model]
        │   ├── Tree (Model, desc=18)
        │   │   └── [6 geometry/asset children: 5 Part, 1 Model]
        │   ├── Tree (Model, desc=18)
        │   │   └── [6 geometry/asset children: 5 Part, 1 Model]
        │   ├── Tree (Model, desc=18)
        │   │   └── [6 geometry/asset children: 5 Part, 1 Model]
        │   ├── Tree (Model, desc=18)
        │   │   └── [6 geometry/asset children: 5 Part, 1 Model]
        │   ├── Tree (Model, desc=12)
        │   │   └── [4 geometry/asset children: 3 Part, 1 Model]
        │   ├── Tess (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Jake (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── RockClimb (Model, desc=60)
        │   │   └── [31 geometry/asset children: 30 Part, 1 StringValue]
        │   ├── MGrass (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Blimp (Model, desc=375)
        │   │   └── [8 geometry/asset children: 7 Model, 1 UnionOperation]
        │   ├── RockClimb (Model, desc=56)
        │   │   └── [29 geometry/asset children: 28 Part, 1 StringValue]
        │   └── [793 leaf primitives: 687 Part, 93 WedgePart, 10 UnionOperation, 3 CornerWedgePart]
        ├── chunk1 (Model, desc=2871, scripts=5)
        │   ├── TheBronzeBrick (Model, desc=14)
        │   │   └── [13 geometry/asset children: 11 UnionOperation, 2 Part]
        │   ├── nutty (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Bug Catcher (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Camper (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Picnicker (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── MGrass (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Lightpost (Model, desc=56)
        │   │   └── [13 geometry/asset children: 8 Part, 5 Model]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── HealGuy (Model, desc=16)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── purp (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Grass (Model, desc=894)
        │   │   └── [447 geometry/asset children: 447 Part]
        │   ├── Door (Model, desc=12)
        │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
        │   ├── Door (Model, desc=12)
        │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
        │   ├── Door (Model, desc=12)
        │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
        │   ├── Model (Model, desc=1618)
        │   │   └── [393 geometry/asset children: 318 Part, 72 Model, 2 WedgePart, 1 UnionOperation]
        │   ├── Door (Model, desc=12)
        │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
        │   ├── Door (Model, desc=12)
        │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
        │   ├── HackableShrubbery (Model, desc=10)
        │   │   └── [5 geometry/asset children: 2 Part, 1 StringValue, 1 Model, 1 UnionOperation]
        │   ├── HackableShrubbery (Model, desc=10)
        │   │   └── [5 geometry/asset children: 2 Part, 1 StringValue, 1 Model, 1 UnionOperation]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── EclipseGrunt1 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── EclipseGrunt2 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── cmpr (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── AurS (Model, desc=16)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   └── [2 leaf primitives: 2 Part]
        ├── chunk22 (Model, desc=5356, scripts=9)
        │   ├── Bench (Model, desc=47)
        │   │   └── [24 geometry/asset children: 24 Part]
        │   ├── Bench (Model, desc=47)
        │   │   └── [24 geometry/asset children: 24 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=32)
        │   │   └── [32 geometry/asset children: 25 WedgePart, 7 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=50)
        │   │   └── [22 geometry/asset children: 21 Part, 1 Model]
        │   ├── Model (Model, desc=4)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [5 geometry/asset children: 4 Part, 1 Model]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=15)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=43)
        │   │   └── [18 geometry/asset children: 14 Part, 4 Model]
        │   ├── Model (Model, desc=17)
        │   │   └── [17 geometry/asset children: 17 Part]
        │   ├── Model (Model, desc=46)
        │   │   └── [45 geometry/asset children: 37 Part, 8 WedgePart]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [5 geometry/asset children: 4 Part, 1 Model]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 1 WedgePart, 1 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [2 geometry/asset children: 1 WedgePart, 1 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=21)
        │   │   └── [21 geometry/asset children: 21 Part]
        │   ├── Model (Model, desc=21)
        │   │   └── [21 geometry/asset children: 21 Part]
        │   ├── Model (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=48)
        │   │   └── [44 geometry/asset children: 29 WedgePart, 15 Part]
        │   ├── Model (Model, desc=43)
        │   │   └── [18 geometry/asset children: 14 Part, 4 Model]
        │   ├── Model (Model, desc=29)
        │   │   └── [11 geometry/asset children: 8 Part, 3 Model]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 10 WedgePart, 5 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=43)
        │   │   └── [18 geometry/asset children: 14 Part, 4 Model]
        │   ├── Model (Model, desc=43)
        │   │   └── [18 geometry/asset children: 14 Part, 4 Model]
        │   ├── Model (Model, desc=43)
        │   │   └── [18 geometry/asset children: 14 Part, 4 Model]
        │   ├── Model (Model, desc=43)
        │   │   └── [18 geometry/asset children: 14 Part, 4 Model]
        │   ├── Model (Model, desc=43)
        │   │   └── [18 geometry/asset children: 14 Part, 4 Model]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [3 geometry/asset children: 2 Part, 1 Model]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 12 Part]
        │   ├── Model (Model, desc=72)
        │   │   └── [24 geometry/asset children: 24 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 10 WedgePart, 5 Part]
        │   ├── Model (Model, desc=43)
        │   │   └── [18 geometry/asset children: 14 Part, 4 Model]
        │   ├── Model (Model, desc=9)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=148)
        │   │   └── [148 geometry/asset children: 132 Part, 12 UnionOperation, 4 WedgePart]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 10 WedgePart, 5 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── EclipseShip (Model, desc=544)
        │   │   └── [414 geometry/asset children: 231 WedgePart, 167 Part, 16 UnionOperation]
        │   ├── Model (Model, desc=11)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=25)
        │   │   └── [25 geometry/asset children: 25 Part]
        │   ├── isthisagoodidea (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Model (Model, desc=212)
        │   │   └── [61 geometry/asset children: 32 Part, 16 Model, 13 WedgePart]
        │   ├── Model (Model, desc=23)
        │   │   └── [7 geometry/asset children: 5 Part, 2 Model]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=28)
        │   │   └── [15 geometry/asset children: 14 Part, 1 Model]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 10 WedgePart, 5 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 10 WedgePart, 5 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 10 WedgePart, 5 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 10 WedgePart, 5 Part]
        │   ├── Model (Model, desc=43)
        │   │   └── [18 geometry/asset children: 14 Part, 4 Model]
        │   ├── LightThing (Model, desc=6)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 10 WedgePart, 5 Part]
        │   ├── Model (Model, desc=43)
        │   │   └── [18 geometry/asset children: 14 Part, 4 Model]
        │   ├── Yield Sign (Model, desc=2)
        │   │   └── [1 geometry/asset children: 1 Part]
        │   ├── Yield Sign (Model, desc=6)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Yield Sign (Model, desc=10)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Yield Sign (Model, desc=6)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Absol (Model, desc=269)
        │   │   └── [13 geometry/asset children: 11 Model, 1 Part, 1 AnimationController]
        │   ├── whatawasteofbread (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── studentlearningtypes (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── soyoungsohigh (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── walkindawgz (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── EclipseGrunt3 (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── CutsceneFloor (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── keeponawaitin (Model, desc=19, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── EclipseGrunt1 (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Part (Part, desc=7)
        │   │   └── [7 geometry/asset children: 6 Texture, 1 SpecialMesh]
        │   ├── Part (Part, desc=7)
        │   │   └── [7 geometry/asset children: 6 Texture, 1 SpecialMesh]
        │   ├── Part (Part, desc=7)
        │   │   └── [7 geometry/asset children: 6 Texture, 1 SpecialMesh]
        │   ├── Tyler (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── EclipseAdmin1 (Model, desc=16)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Tess (Model, desc=16)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── EclipseGrunt2 (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── TEMPORARY_FOR_JOKE (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Shirt, 1 Pants, 1 Humanoid]
        │   ├── afactaday (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── crosscarefully (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Door (Model, desc=5)
        │   │   └── [5 geometry/asset children: 4 Part, 1 StringValue]
        │   ├── EclipseAdmin2 (Model, desc=16)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Jake (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Gerald (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Door (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 Part, 1 StringValue]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Professor (Model, desc=33)
        │   │   └── [18 geometry/asset children: 14 Part, 1 Humanoid, 1 Pants, 1 Shirt, 1 BoolValue]
        │   ├── ProfessorLoader (Model, desc=16)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   └── [1220 leaf primitives: 1072 Part, 128 WedgePart, 18 UnionOperation, 2 CornerWedgePart]
        ├── chunk27 (Model, desc=995, scripts=2)
        │   ├── Model (Model, desc=262)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 6 WedgePart, 3 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 6 WedgePart, 3 Part]
        │   ├── Sand (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── NPC1 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 6 WedgePart, 3 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=1)
        │   │   └── [1 geometry/asset children: 1 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── NPC2 (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Thief (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Survivalist (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Adventurer (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid, 1 Shirt, 1 NumberValue]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Borders (Model, desc=17)
        │   │   └── [17 geometry/asset children: 17 Part]
        │   ├── Model (Model, desc=43)
        │   │   └── [43 geometry/asset children: 43 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 6 WedgePart, 3 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 6 WedgePart, 3 Part]
        │   ├── Model (Model, desc=244)
        │   │   └── [189 geometry/asset children: 171 Part, 9 WedgePart, 6 UnionOperation, 3 Model]
        │   ├── Gate (Model, desc=72)
        │   │   └── [60 geometry/asset children: 49 Part, 10 WedgePart, 1 Model]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   └── [127 leaf primitives: 81 Part, 42 UnionOperation, 4 WedgePart]
        ├── chunk5 (Model, desc=2158, scripts=7)
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=34)
        │   │   └── [30 geometry/asset children: 21 Part, 8 WedgePart, 1 UnionOperation]
        │   ├── Model (Model, desc=34)
        │   │   └── [30 geometry/asset children: 21 Part, 8 WedgePart, 1 UnionOperation]
        │   ├── Gate (Model, desc=134)
        │   │   └── [134 geometry/asset children: 114 Part, 20 WedgePart]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=50)
        │   │   └── [50 geometry/asset children: 46 Part, 4 WedgePart]
        │   ├── Model (Model, desc=55)
        │   │   └── [55 geometry/asset children: 53 Part, 2 WedgePart]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Gate (Model, desc=133)
        │   │   └── [133 geometry/asset children: 113 Part, 20 WedgePart]
        │   ├── Model (Model, desc=55)
        │   │   └── [55 geometry/asset children: 53 Part, 2 WedgePart]
        │   ├── Model (Model, desc=34)
        │   │   └── [30 geometry/asset children: 21 Part, 8 WedgePart, 1 UnionOperation]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=50)
        │   │   └── [50 geometry/asset children: 46 Part, 4 WedgePart]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=129)
        │   │   └── [103 geometry/asset children: 85 Part, 16 WedgePart, 2 Model]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=34)
        │   │   └── [30 geometry/asset children: 21 Part, 8 WedgePart, 1 UnionOperation]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── GymClosed (Model, desc=19, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Model (Model, desc=34)
        │   │   └── [30 geometry/asset children: 21 Part, 8 WedgePart, 1 UnionOperation]
        │   ├── Gate (Model, desc=133)
        │   │   └── [133 geometry/asset children: 113 Part, 20 WedgePart]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── natures (Model, desc=24, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── ConstructionWorker (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── buggersmmmmmm (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── hikefordays (Model, desc=26, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [19 geometry/asset children: 16 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── shadedude (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── ipunchu (Model, desc=25, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   └── [780 leaf primitives: 432 Part, 345 WedgePart, 3 UnionOperation]
        ├── chunk26 (Model, desc=530)
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 4 WedgePart, 3 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 4 WedgePart, 3 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 4 WedgePart, 2 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 4 WedgePart, 2 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 4 WedgePart, 2 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 4 WedgePart, 2 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 4 WedgePart, 2 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 4 WedgePart, 2 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 4 WedgePart, 2 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 Part, 1 WedgePart]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 4 WedgePart, 3 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 4 WedgePart, 2 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 4 WedgePart, 2 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 4 WedgePart, 2 Part]
        │   ├── Invisible (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 4 WedgePart, 2 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 4 WedgePart, 2 Part]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   └── [337 leaf primitives: 148 Part, 73 WedgePart, 58 UnionOperation, 58 MeshPart]
        ├── chunk13 (Model, desc=2234)
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=41)
        │   │   └── [39 geometry/asset children: 37 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=144)
        │   │   └── [134 geometry/asset children: 113 Part, 20 WedgePart, 1 Model]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=41)
        │   │   └── [39 geometry/asset children: 37 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=69)
        │   │   └── [66 geometry/asset children: 64 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=100)
        │   │   └── [96 geometry/asset children: 93 Part, 3 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Grass (Model, desc=322)
        │   │   └── [161 geometry/asset children: 161 Part]
        │   ├── WillowTree01 (Model, desc=148)
        │   │   └── [74 geometry/asset children: 74 Part]
        │   ├── WillowTree01 (Model, desc=148)
        │   │   └── [74 geometry/asset children: 74 Part]
        │   ├── WillowTree01 (Model, desc=148)
        │   │   └── [74 geometry/asset children: 74 Part]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── MGrass (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   └── [900 leaf primitives: 746 Part, 86 WedgePart, 53 UnionOperation, 15 CornerWedgePart]
        ├── chunk25 (Model, desc=5885, scripts=19)
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 UnionOperation]
        │   ├── NPC4 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=10)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 1 UnionOperation, 1 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 1 UnionOperation, 1 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 1 UnionOperation, 1 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=21)
        │   │   └── [11 geometry/asset children: 10 Part, 1 MeshPart]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=7)
        │   │   └── [4 geometry/asset children: 3 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Door (Model, desc=10)
        │   │   └── [4 geometry/asset children: 2 Model, 1 Part, 1 StringValue]
        │   ├── Model (Model, desc=21)
        │   │   └── [13 geometry/asset children: 8 Part, 4 MeshPart, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=21)
        │   │   └── [11 geometry/asset children: 10 Part, 1 MeshPart]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=21)
        │   │   └── [11 geometry/asset children: 10 Part, 1 MeshPart]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [4 geometry/asset children: 3 Part, 1 UnionOperation]
        │   ├── NPC8 (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=98)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=30)
        │   │   └── [16 geometry/asset children: 15 Part, 1 MeshPart]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── PalaceGateRight (Model, desc=6)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=21)
        │   │   └── [13 geometry/asset children: 8 Part, 4 MeshPart, 1 UnionOperation]
        │   ├── PalaceGateLeft (Model, desc=6)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── PalaceGateCenter (Model, desc=6)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Door (Model, desc=5)
        │   │   └── [4 geometry/asset children: 2 Part, 1 MeshPart, 1 StringValue]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Door (Model, desc=5)
        │   │   └── [4 geometry/asset children: 2 Part, 1 MeshPart, 1 StringValue]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Door (Model, desc=5)
        │   │   └── [4 geometry/asset children: 2 Part, 1 MeshPart, 1 StringValue]
        │   ├── Model (Model, desc=26)
        │   │   └── [26 geometry/asset children: 26 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=54)
        │   │   └── [8 geometry/asset children: 4 Part, 2 MeshPart, 2 Model]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Door (Model, desc=5)
        │   │   └── [4 geometry/asset children: 2 Part, 1 MeshPart, 1 StringValue]
        │   ├── Door (Model, desc=5)
        │   │   └── [4 geometry/asset children: 2 Part, 1 MeshPart, 1 StringValue]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=54)
        │   │   └── [8 geometry/asset children: 4 Part, 2 MeshPart, 2 Model]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=54)
        │   │   └── [8 geometry/asset children: 4 Part, 2 MeshPart, 2 Model]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=19)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=19)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=19)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=19)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=19)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Gate (Model, desc=78)
        │   │   └── [63 geometry/asset children: 52 Part, 10 WedgePart, 1 Model]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=21)
        │   │   └── [11 geometry/asset children: 10 Part, 1 MeshPart]
        │   ├── Model (Model, desc=19)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=21)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=19)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=26)
        │   │   └── [26 geometry/asset children: 26 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=26)
        │   │   └── [26 geometry/asset children: 26 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=26)
        │   │   └── [26 geometry/asset children: 26 Part]
        │   ├── Model (Model, desc=21)
        │   │   └── [13 geometry/asset children: 8 Part, 4 MeshPart, 1 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 MeshPart]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=23)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── NPC16 (Model, desc=18, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── NPC6 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Model (Model, desc=13)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=13)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=21)
        │   │   └── [4 geometry/asset children: 3 Part, 1 Model]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=13)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=13)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=21)
        │   │   └── [13 geometry/asset children: 8 Part, 4 MeshPart, 1 UnionOperation]
        │   ├── Model (Model, desc=21)
        │   │   └── [13 geometry/asset children: 8 Part, 4 MeshPart, 1 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=133)
        │   │   └── [71 geometry/asset children: 53 Part, 12 UnionOperation, 6 Model]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 MeshPart]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 MeshPart]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 MeshPart]
        │   ├── Sanjay (Model, desc=28)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 Model]
        │   ├── Gate (Model, desc=78)
        │   │   └── [78 geometry/asset children: 66 Part, 12 WedgePart]
        │   ├── NPC18 (Model, desc=21, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [13 geometry/asset children: 10 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── NPC15 (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 12 UnionOperation]
        │   ├── NPC14 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 13 Part, 2 WedgePart]
        │   ├── EkansJar (Model, desc=40)
        │   │   └── [5 geometry/asset children: 3 Model, 1 UnionOperation, 1 Part]
        │   ├── NPC9 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── NPC5 (Model, desc=21, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [13 geometry/asset children: 10 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── NPC12 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── NPC7 (Model, desc=18, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 12 Part, 2 WedgePart]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── NPC1 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── NPC10 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── NPC11 (Model, desc=16, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── NPC17 (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── NPC19 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── NPC2 (Model, desc=14, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [10 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid]
        │   ├── NPC20 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── NPC3 (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   └── [1868 leaf primitives: 1622 Part, 131 WedgePart, 58 UnionOperation, 44 CornerWedgePart, 13 MeshPart]
        ├── chunk29 (Model, desc=581)
        │   ├── Model (Model, desc=15)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=15)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=15)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=15)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=15)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=15)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=133)
        │   │   └── [66 geometry/asset children: 56 Part, 9 Model, 1 UnionOperation]
        │   ├── Model (Model)
        │   ├── Model (Model, desc=17)
        │   │   └── [17 geometry/asset children: 17 Part]
        │   ├── BlueDoor (Model, desc=5)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 11 Part, 3 WedgePart]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=26)
        │   │   └── [22 geometry/asset children: 18 Part, 4 WedgePart]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model)
        │   ├── Model (Model)
        │   ├── Model (Model)
        │   ├── Model (Model)
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=25)
        │   │   └── [7 geometry/asset children: 6 Model, 1 MeshPart]
        │   ├── Model (Model, desc=25)
        │   │   └── [7 geometry/asset children: 6 Model, 1 MeshPart]
        │   ├── Model (Model)
        │   ├── Model (Model, desc=15)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   └── [121 leaf primitives: 115 Part, 4 WedgePart, 2 UnionOperation]
        ├── chunk23 (Model, desc=2647, scripts=4)
        │   ├── Model (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=21)
        │   │   └── [21 geometry/asset children: 17 Part, 4 WedgePart]
        │   ├── Model (Model, desc=14)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── #PC (Model, desc=13)
        │   │   └── [11 geometry/asset children: 7 Part, 3 UnionOperation, 1 WedgePart]
        │   ├── Model (Model, desc=6)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 14 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 14 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 14 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 14 Part]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 12 Part]
        │   ├── Door (Model, desc=5)
        │   │   └── [5 geometry/asset children: 4 Part, 1 StringValue]
        │   ├── Model (Model, desc=14)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 12 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=1)
        │   │   └── [1 geometry/asset children: 1 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=29)
        │   │   └── [19 geometry/asset children: 18 Part, 1 WedgePart]
        │   ├── Large_Industrial_Light (Model, desc=10)
        │   │   └── [9 geometry/asset children: 9 UnionOperation]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Door (Model, desc=5)
        │   │   └── [5 geometry/asset children: 4 Part, 1 StringValue]
        │   ├── LockerDoor (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── mukfisher (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── John (Model, desc=19)
        │   │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── observingjohn (Model, desc=26, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── gonofurther (Model, desc=26, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── aboutwaste (Model, desc=26, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Tess (Model, desc=16)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Model (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   └── [1510 leaf primitives: 1280 Part, 215 WedgePart, 13 UnionOperation, 2 TrussPart]
        ├── chunk28 (Model, desc=1472, scripts=1)
        │   ├── Jones (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Model (Model, desc=32)
        │   │   └── [32 geometry/asset children: 29 Part, 3 WedgePart]
        │   ├── RockSmash (Model, desc=3)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 StringValue]
        │   ├── EclipseGrunt1 (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── EclipseGrunt4 (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── EclipseGrunt2 (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── EclipseGrunt3 (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 7 Part, 2 Model]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 5 Part, 2 WedgePart]
        │   ├── Model (Model, desc=150)
        │   │   └── [21 geometry/asset children: 14 Part, 7 Model]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 11 Part, 3 WedgePart]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 11 Part, 3 WedgePart]
        │   ├── JewelStand (Model, desc=45)
        │   │   └── [17 geometry/asset children: 10 Part, 5 UnionOperation, 1 Model, 1 StringValue]
        │   ├── Model (Model)
        │   ├── Model (Model)
        │   ├── Model (Model)
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model)
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 11 Part, 3 WedgePart]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 12 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 13 Part, 3 WedgePart]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 11 Part, 3 WedgePart]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model)
        │   ├── Model (Model)
        │   ├── Model (Model)
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 11 Part, 3 WedgePart]
        │   ├── Model (Model, desc=23)
        │   │   └── [23 geometry/asset children: 20 Part, 3 WedgePart]
        │   ├── Model (Model)
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 11 Part, 3 WedgePart]
        │   ├── Model (Model, desc=1)
        │   │   └── [1 geometry/asset children: 1 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 11 Part, 3 WedgePart]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 11 Part, 3 WedgePart]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 11 Part, 3 WedgePart]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 12 Part, 3 WedgePart]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 12 Part, 3 WedgePart]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 11 Part, 3 WedgePart]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 11 Part, 3 WedgePart]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 11 Part, 3 WedgePart]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 11 Part, 3 WedgePart]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=18)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=18)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=18)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Ryan (Model, desc=28)
        │   │   └── [15 geometry/asset children: 12 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   └── [400 leaf primitives: 354 Part, 28 WedgePart, 17 UnionOperation, 1 Accoutrement]
        ├── chunk47 (Model, desc=188)
        │   ├── Eclipse Grunt (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Eclipse Grunt (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Eclipse Grunt (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Eclipse Grunt (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Tess (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── EclipseAdmin (Model, desc=16)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Grunt1 (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Grunt2 (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Hat, 1 Humanoid]
        │   └── [59 leaf primitives: 30 WedgePart, 28 Part, 1 UnionOperation]
        ├── chunk21 (Model, desc=4557, scripts=12)
        │   ├── yoitsryan (Model, desc=19, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [13 geometry/asset children: 10 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── selfietime (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── toughgym (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── snorlaxjammies (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Rock Border (Model, desc=73)
        │   │   └── [73 geometry/asset children: 73 UnionOperation]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Door (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 Part, 1 StringValue]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── mustbeonbreak (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── chunkychunk (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── daddysboy (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── carefulplz (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── borrowedvictory (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── whatcouldthismean (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── legendoflace (Model, desc=23, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── LightSetA4 (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 UnionOperation]
        │   ├── Model (Model, desc=20)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── LightSetA1 (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=20)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── BF Construction (Model, desc=149)
        │   │   └── [6 geometry/asset children: 5 Part, 1 Model]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=68)
        │   │   └── [65 geometry/asset children: 63 Part, 2 WedgePart]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 12 Part, 4 UnionOperation]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 12 Part, 4 UnionOperation]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 12 Part, 4 UnionOperation]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=31)
        │   │   └── [21 geometry/asset children: 20 Part, 1 Model]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=16)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=21)
        │   │   └── [8 geometry/asset children: 7 Part, 1 Model]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [5 geometry/asset children: 3 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=1)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 12 Part, 4 UnionOperation]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Door (Model, desc=20)
        │   │   └── [4 geometry/asset children: 2 Model, 1 StringValue, 1 Part]
        │   ├── Model (Model, desc=30)
        │   │   └── [30 geometry/asset children: 30 Part]
        │   ├── Model (Model, desc=30)
        │   │   └── [30 geometry/asset children: 30 Part]
        │   ├── Jet1 (Model, desc=326)
        │   │   └── [3 geometry/asset children: 2 Part, 1 Model]
        │   ├── Model (Model, desc=30)
        │   │   └── [30 geometry/asset children: 30 Part]
        │   ├── LightSetA5 (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── LightSetB1 (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 12 Part, 4 UnionOperation]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── LightSetA2 (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=35)
        │   │   └── [35 geometry/asset children: 35 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=17)
        │   │   └── [17 geometry/asset children: 17 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=30)
        │   │   └── [28 geometry/asset children: 24 Part, 4 WedgePart]
        │   ├── Model (Model, desc=26)
        │   │   └── [22 geometry/asset children: 22 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=26)
        │   │   └── [22 geometry/asset children: 22 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 12 Part, 4 UnionOperation]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=95)
        │   │   └── [41 geometry/asset children: 31 Part, 8 WedgePart, 2 Model]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=33)
        │   │   └── [27 geometry/asset children: 21 Part, 4 UnionOperation, 2 WedgePart]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── PkCtr (Model, desc=142)
        │   │   └── [136 geometry/asset children: 117 Part, 18 WedgePart, 1 UnionOperation]
        │   ├── Model (Model, desc=8)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=33)
        │   │   └── [27 geometry/asset children: 21 Part, 4 UnionOperation, 2 WedgePart]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 12 Part, 4 UnionOperation]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 12 Part, 4 UnionOperation]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=7)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=7)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=7)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=7)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=7)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=70)
        │   │   └── [10 geometry/asset children: 10 Model]
        │   ├── Model (Model, desc=109)
        │   │   └── [88 geometry/asset children: 58 Part, 17 UnionOperation, 12 WedgePart, 1 Model]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 12 Part, 4 UnionOperation]
        │   ├── Fountain (Model, desc=18)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=50)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=70)
        │   │   └── [10 geometry/asset children: 10 Model]
        │   ├── Model (Model, desc=16)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── LightSetA6 (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=220)
        │   │   └── [13 geometry/asset children: 10 Model, 3 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Jet2 (Model, desc=327)
        │   │   └── [3 geometry/asset children: 2 Part, 1 Model]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 12 Part, 4 UnionOperation]
        │   ├── Model (Model, desc=7)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=29)
        │   │   └── [29 geometry/asset children: 28 Part, 1 WedgePart]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=26)
        │   │   └── [22 geometry/asset children: 22 Part]
        │   ├── LightSetA7 (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=33)
        │   │   └── [27 geometry/asset children: 21 Part, 4 UnionOperation, 2 WedgePart]
        │   ├── Model (Model, desc=21)
        │   │   └── [9 geometry/asset children: 6 Part, 2 Model, 1 UnionOperation]
        │   ├── Model (Model, desc=30)
        │   │   └── [28 geometry/asset children: 24 Part, 4 WedgePart]
        │   ├── LightSetA8 (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=68)
        │   │   └── [66 geometry/asset children: 60 Part, 4 WedgePart, 2 CornerWedgePart]
        │   ├── aboutbattlefrontier (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── LightSetA3 (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 UnionOperation]
        │   ├── Blades (Model, desc=16)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   └── [677 leaf primitives: 659 Part, 17 UnionOperation, 1 WedgePart]
        ├── chunk11 (Model, desc=3799, scripts=17)
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [10 geometry/asset children: 5 UnionOperation, 4 Part, 1 StringValue]
        │   ├── Model (Model, desc=6)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=6)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [10 geometry/asset children: 5 UnionOperation, 4 Part, 1 StringValue]
        │   ├── Model (Model, desc=18)
        │   │   └── [18 geometry/asset children: 18 Part]
        │   ├── Model (Model, desc=18)
        │   │   └── [18 geometry/asset children: 18 Part]
        │   ├── Model (Model, desc=18)
        │   │   └── [18 geometry/asset children: 18 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=134)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=52)
        │   │   └── [52 geometry/asset children: 44 Part, 8 WedgePart]
        │   ├── Model (Model, desc=42)
        │   │   └── [42 geometry/asset children: 38 Part, 4 WedgePart]
        │   ├── Model (Model, desc=42)
        │   │   └── [42 geometry/asset children: 38 Part, 4 WedgePart]
        │   ├── Model (Model, desc=109)
        │   │   └── [4 geometry/asset children: 4 Model]
        │   ├── Model (Model, desc=42)
        │   │   └── [42 geometry/asset children: 38 Part, 4 WedgePart]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 12 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 UnionOperation]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=34)
        │   │   └── [34 geometry/asset children: 32 Part, 2 WedgePart]
        │   ├── Model (Model, desc=35)
        │   │   └── [35 geometry/asset children: 33 Part, 2 WedgePart]
        │   ├── Model (Model, desc=10)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [13 geometry/asset children: 8 WedgePart, 5 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 4 Part, 4 WedgePart]
        │   ├── Model (Model, desc=10)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=37)
        │   │   └── [23 geometry/asset children: 23 Part]
        │   ├── Model (Model, desc=37)
        │   │   └── [23 geometry/asset children: 23 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [13 geometry/asset children: 13 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [13 geometry/asset children: 13 Part]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [10 geometry/asset children: 5 UnionOperation, 4 Part, 1 StringValue]
        │   ├── Grass (Model, desc=200)
        │   │   └── [100 geometry/asset children: 100 Part]
        │   ├── Pokemon Center (Model, desc=116)
        │   │   └── [116 geometry/asset children: 78 Part, 36 WedgePart, 2 UnionOperation]
        │   ├── MGrass (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── Door (Model, desc=6)
        │   │   └── [5 geometry/asset children: 4 Part, 1 StringValue]
        │   ├── Beach Bum (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt, 1 NumberValue]
        │   ├── tourist (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── KingsRockGiver (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Beach Bum (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Shirt, 1 Pants, 1 Humanoid, 1 NumberValue]
        │   ├── scavengarrr (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Beach Babe (Model, desc=16)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Humanoid, 1 NumberValue]
        │   ├── Beach Bum (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt, 1 NumberValue]
        │   ├── swiftswimref (Model, desc=14, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [10 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants]
        │   ├── welcomeyall (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Beach Bum (Model, desc=13)
        │   │   └── [11 geometry/asset children: 7 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── windinmyface (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Fisherman (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 NumberValue, 1 Shirt, 1 Pants]
        │   ├── Beach Babe (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 NumberValue]
        │   ├── Eclipse Grunt (Model, desc=16)
        │   │   └── [13 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Hat, 1 Humanoid, 1 NumberValue]
        │   ├── Eclipse Grunt (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Tess (Model, desc=21)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── dudewavesdude (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Waves (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── Door (Model, desc=12)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── collectioncompetition (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── nointeractyet (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── lighthouseinfo (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── lostrod (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── breadcrumbz4life (Model, desc=22, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── crazybirdlady (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── EclipseBlock1 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── oceanluver (Model, desc=14, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [10 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid]
        │   ├── EclipseBlock2 (Model, desc=16, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Hat, 1 Humanoid]
        │   ├── sunsets (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── quitblockinmahlight (Model, desc=16, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 9 Part, 1 Pants, 1 Humanoid]
        │   ├── veryberry (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Door (Model, desc=12)
        │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
        │   ├── Door (Model, desc=12)
        │   │   └── [12 geometry/asset children: 11 Part, 1 StringValue]
        │   ├── LHC_Admin (Model, desc=16)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── CutsceneGrunt (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Hat, 1 Humanoid]
        │   ├── Jake (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── LHC_Grandpa (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── LHC_Grunt1 (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Hat, 1 Humanoid]
        │   ├── LHC_Grunt2 (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Leader (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   └── [1482 leaf primitives: 1231 Part, 166 UnionOperation, 85 WedgePart]
        ├── chunk53 (Model, desc=3236, scripts=6)
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 MeshPart]
        │   ├── Ball (Model, desc=4)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 Model]
        │   ├── Model (Model, desc=201)
        │   │   └── [74 geometry/asset children: 56 Part, 14 WedgePart, 4 Model]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Ball (Model, desc=4)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 Model]
        │   ├── Model (Model, desc=8)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Powered Dinghy (Model, desc=120)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=45)
        │   │   └── [45 geometry/asset children: 45 Part]
        │   ├── Model (Model, desc=18)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── NPC1 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Curve (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Adventurer (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid, 1 Shirt, 1 NumberValue]
        │   ├── Model (Model, desc=59)
        │   │   └── [49 geometry/asset children: 44 Part, 2 WedgePart, 2 UnionOperation, 1 MeshPart]
        │   ├── Model (Model, desc=18)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Thief (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Rebellious Girl (Model, desc=16)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Model (Model, desc=18)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Powered Dinghy (Model, desc=120)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=18)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── OldPc (Model, desc=13)
        │   │   └── [11 geometry/asset children: 7 Part, 3 UnionOperation, 1 WedgePart]
        │   ├── Ball (Model, desc=4)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 Model]
        │   ├── Model (Model, desc=8)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Ball (Model, desc=4)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 Model]
        │   ├── Model (Model, desc=8)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Lantern (Model, desc=15)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Camper (Model, desc=18, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Lantern (Model, desc=15)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Lantern (Model, desc=15)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Ball (Model, desc=4)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 Model]
        │   ├── DownLantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── DownLantern (Model, desc=12)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── LanternOff (Model, desc=12)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── LanternOff (Model, desc=12)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Adventurer (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid, 1 Shirt, 1 NumberValue]
        │   ├── NPC2 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Curve (Model, desc=30)
        │   │   └── [30 geometry/asset children: 30 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Curve (Model, desc=24)
        │   │   └── [24 geometry/asset children: 24 Part]
        │   ├── NPC4 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── NPC5 (Model, desc=24, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [18 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── MGrass (Model, desc=25)
        │   │   └── [15 geometry/asset children: 15 Part]
        │   ├── Rebellious Girl (Model, desc=16)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Grass (Model, desc=1392)
        │   │   └── [696 geometry/asset children: 696 Part]
        │   ├── Hiker (Model, desc=24)
        │   │   └── [19 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Light (Part, desc=4)
        │   │   └── [4 geometry/asset children: 2 Snap, 1 CylinderMesh, 1 PointLight]
        │   ├── NPC3 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   └── [498 leaf primitives: 449 Part, 41 WedgePart, 8 UnionOperation]
        ├── chunk6 (Model, desc=1251, scripts=1)
        │   ├── Model (Model, desc=34)
        │   │   └── [30 geometry/asset children: 21 Part, 8 WedgePart, 1 UnionOperation]
        │   ├── Model (Model, desc=34)
        │   │   └── [30 geometry/asset children: 21 Part, 8 WedgePart, 1 UnionOperation]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=34)
        │   │   └── [30 geometry/asset children: 21 Part, 8 WedgePart, 1 UnionOperation]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=34)
        │   │   └── [30 geometry/asset children: 21 Part, 8 WedgePart, 1 UnionOperation]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Grass (Model, desc=558)
        │   │   └── [279 geometry/asset children: 279 Part]
        │   ├── MGrass (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Gate (Model, desc=133)
        │   │   └── [133 geometry/asset children: 113 Part, 20 WedgePart]
        │   ├── AntHill (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 StringValue]
        │   ├── AntHill (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 StringValue]
        │   ├── AntHill (Model, desc=5)
        │   │   └── [3 geometry/asset children: 2 Part, 1 StringValue]
        │   ├── Eclipse Grunt (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── profInfo (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Hiker (Model, desc=24)
        │   │   └── [19 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Bug Catcher (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Lass (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Student (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   └── [175 leaf primitives: 157 Part, 18 WedgePart]
        ├── chunk42 (Model, desc=2587, scripts=3)
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=84)
        │   │   └── [67 geometry/asset children: 44 WedgePart, 22 Part, 1 NumberValue]
        │   ├── Model (Model, desc=84)
        │   │   └── [67 geometry/asset children: 44 WedgePart, 22 Part, 1 NumberValue]
        │   ├── Model (Model, desc=84)
        │   │   └── [67 geometry/asset children: 44 WedgePart, 22 Part, 1 NumberValue]
        │   ├── Model (Model, desc=43)
        │   │   └── [36 geometry/asset children: 23 WedgePart, 13 Part]
        │   ├── Model (Model, desc=24)
        │   │   └── [19 geometry/asset children: 12 WedgePart, 7 Part]
        │   ├── lostnpc (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Adventurer (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid, 1 Shirt, 1 NumberValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=24)
        │   │   └── [19 geometry/asset children: 12 WedgePart, 7 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=24)
        │   │   └── [19 geometry/asset children: 12 WedgePart, 7 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=28)
        │   │   └── [14 geometry/asset children: 14 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [2 geometry/asset children: 2 Part]
        │   ├── Gate (Model, desc=66)
        │   │   └── [31 geometry/asset children: 28 Part, 3 Model]
        │   ├── RDoor (Model, desc=16)
        │   │   └── [14 geometry/asset children: 13 Part, 1 StringValue]
        │   ├── Rebellious Girl (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Punk Guy (Model, desc=19)
        │   │   └── [14 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── RockClimb (Model, desc=112)
        │   │   └── [57 geometry/asset children: 56 Part, 1 StringValue]
        │   ├── ruinhistory (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Model (Model, desc=19)
        │   │   └── [19 geometry/asset children: 19 Part]
        │   ├── Model (Model, desc=19)
        │   │   └── [19 geometry/asset children: 19 Part]
        │   ├── Model (Model, desc=19)
        │   │   └── [19 geometry/asset children: 19 Part]
        │   ├── stuckwithoutrockclimb (Model, desc=24, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [18 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── RockClimb (Model, desc=70)
        │   │   └── [36 geometry/asset children: 35 Part, 1 StringValue]
        │   ├── InvisibleWalls (Model, desc=83)
        │   │   └── [83 geometry/asset children: 83 Part]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Sign (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 StringValue, 1 Part]
        │   ├── RockClimb (Model, desc=124)
        │   │   └── [63 geometry/asset children: 62 Part, 1 StringValue]
        │   ├── RockClimb (Model, desc=68)
        │   │   └── [35 geometry/asset children: 34 Part, 1 StringValue]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   └── [1299 leaf primitives: 1094 Part, 136 WedgePart, 57 UnionOperation, 8 MeshPart, 4 CornerWedgePart]
        ├── chunk50 (Model, desc=1922, scripts=2)
        │   ├── Schoolgirl (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Rising Star (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 NumberValue, 1 Pants, 1 Shirt]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Gate (Model, desc=139)
        │   │   └── [129 geometry/asset children: 108 Part, 20 WedgePart, 1 Model]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Picnicker (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── NPC1 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Blockades (Model, desc=16)
        │   │   └── [16 geometry/asset children: 16 Part]
        │   ├── Collector (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── NPC2 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Gate (Model, desc=139)
        │   │   └── [129 geometry/asset children: 108 Part, 20 WedgePart, 1 Model]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Gentleman (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Gate (Model, desc=139)
        │   │   └── [129 geometry/asset children: 108 Part, 20 WedgePart, 1 Model]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── MGrass (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── wip (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Bird Keeper (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Grass (Model, desc=1056)
        │   │   └── [528 geometry/asset children: 528 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Enthusiast (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid, 1 NumberValue]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Tree (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   └── [114 leaf primitives: 83 Part, 29 WedgePart, 2 UnionOperation]
        ├── chunk43 (Model, desc=167)
        │   ├── InvisibleWalls (Model, desc=19)
        │   │   └── [19 geometry/asset children: 19 Part]
        │   └── [145 leaf primitives: 118 Part, 13 UnionOperation, 8 MeshPart, 6 WedgePart]
        ├── chunk48 (Model, desc=1695)
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Barriers (Model, desc=13)
        │   │   └── [13 geometry/asset children: 13 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── MGrass (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Grass (Model, desc=842)
        │   │   └── [421 geometry/asset children: 421 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Camper (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Hiker (Model, desc=24)
        │   │   └── [19 geometry/asset children: 15 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Hipster (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 NumberValue, 1 Pants, 1 Shirt]
        │   ├── Hipster (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 NumberValue, 1 Pants, 1 Shirt]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Picnicker (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Gate (Model, desc=139)
        │   │   └── [129 geometry/asset children: 108 Part, 20 WedgePart, 1 Model]
        │   ├── Lass (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Camper (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Picnicker (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 Part, 2 UnionOperation]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Gate (Model, desc=139)
        │   │   └── [129 geometry/asset children: 108 Part, 20 WedgePart, 1 Model]
        │   ├── HackableShrubbery (Model, desc=10)
        │   │   └── [5 geometry/asset children: 2 Part, 1 StringValue, 1 Model, 1 UnionOperation]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   └── [34 leaf primitives: 24 Part, 10 WedgePart]
        ├── gym6 (Model, desc=3757, scripts=1)
        │   ├── Bucket (Model, desc=49)
        │   │   └── [49 geometry/asset children: 49 Part]
        │   ├── Clyde (Model, desc=19, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Materials (Model, desc=25)
        │   │   └── [25 geometry/asset children: 24 Part, 1 MeshPart]
        │   ├── PermBridge (Model, desc=18)
        │   │   └── [18 geometry/asset children: 18 Part]
        │   ├── Model (Model, desc=98)
        │   │   └── [26 geometry/asset children: 22 Part, 4 Model]
        │   ├── BuildNode (Model, desc=27)
        │   │   └── [3 geometry/asset children: 2 Part, 1 Model]
        │   ├── Model (Model, desc=186)
        │   │   └── [40 geometry/asset children: 28 Part, 12 Model]
        │   ├── Ladder (Model, desc=15)
        │   │   └── [15 geometry/asset children: 15 Part]
        │   ├── PermBridge (Model, desc=18)
        │   │   └── [18 geometry/asset children: 18 Part]
        │   ├── BuildNode (Model, desc=27)
        │   │   └── [3 geometry/asset children: 2 Part, 1 Model]
        │   ├── PermBridge (Model, desc=18)
        │   │   └── [18 geometry/asset children: 18 Part]
        │   ├── Model (Model, desc=108)
        │   │   └── [25 geometry/asset children: 21 Part, 4 Model]
        │   ├── Tree (Model, desc=70)
        │   │   └── [40 geometry/asset children: 25 Part, 15 Model]
        │   ├── BuildNode (Model, desc=27)
        │   │   └── [3 geometry/asset children: 2 Part, 1 Model]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=108)
        │   │   └── [25 geometry/asset children: 21 Part, 4 Model]
        │   ├── Model (Model, desc=110)
        │   │   └── [20 geometry/asset children: 12 Part, 8 Model]
        │   ├── Model (Model, desc=101)
        │   │   └── [21 geometry/asset children: 13 Part, 8 Model]
        │   ├── Tree (Model, desc=70)
        │   │   └── [40 geometry/asset children: 25 Part, 15 Model]
        │   ├── Tree (Model, desc=70)
        │   │   └── [40 geometry/asset children: 25 Part, 15 Model]
        │   ├── Model (Model, desc=108)
        │   │   └── [25 geometry/asset children: 21 Part, 4 Model]
        │   ├── Model (Model, desc=110)
        │   │   └── [20 geometry/asset children: 12 Part, 8 Model]
        │   ├── Tree (Model, desc=70)
        │   │   └── [40 geometry/asset children: 25 Part, 15 Model]
        │   ├── Drawbridge (Model, desc=21)
        │   │   └── [21 geometry/asset children: 21 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── EndPulleyL (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── TopPulley (Model, desc=4)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Fruit (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 MeshPart]
        │   ├── BucketRopes (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── PermBridge (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── ezmode (Model, desc=169)
        │   │   └── [61 geometry/asset children: 52 Part, 5 Model, 4 WedgePart]
        │   ├── Model (Model, desc=38)
        │   │   └── [38 geometry/asset children: 36 Part, 2 WedgePart]
        │   ├── Model (Model, desc=32)
        │   │   └── [7 geometry/asset children: 5 Part, 2 Model]
        │   ├── Materials (Model, desc=25)
        │   │   └── [25 geometry/asset children: 24 Part, 1 MeshPart]
        │   ├── Materials (Model, desc=25)
        │   │   └── [25 geometry/asset children: 24 Part, 1 MeshPart]
        │   ├── Gazebo (Model, desc=188)
        │   │   └── [12 geometry/asset children: 7 Part, 5 Model]
        │   ├── Model (Model, desc=87)
        │   │   └── [43 geometry/asset children: 24 Part, 12 WedgePart, 6 Model, 1 Seat]
        │   ├── Model (Model, desc=123)
        │   │   └── [111 geometry/asset children: 111 Part]
        │   ├── Model (Model, desc=119)
        │   │   └── [109 geometry/asset children: 109 Part]
        │   ├── Model (Model, desc=119)
        │   │   └── [109 geometry/asset children: 109 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Model (Model, desc=16)
        │   │   └── [10 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart, 1 NumberValue]
        │   ├── Model (Model, desc=15)
        │   │   └── [9 geometry/asset children: 6 Part, 2 UnionOperation, 1 MeshPart]
        │   ├── Model (Model, desc=53)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=53)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=53)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=53)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=53)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=53)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=53)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=53)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=53)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=21)
        │   │   └── [21 geometry/asset children: 21 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=20)
        │   │   └── [20 geometry/asset children: 12 CornerWedgePart, 6 WedgePart, 2 UnionOperation]
        │   ├── Model (Model, desc=8)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=20)
        │   │   └── [19 geometry/asset children: 19 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Door (Model, desc=30)
        │   │   └── [4 geometry/asset children: 2 Model, 1 StringValue, 1 Part]
        │   ├── Camper (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Picnicker (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Camper (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Picnicker (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── AnotherBadgeModel (Model, desc=13)
        │   │   └── [12 geometry/asset children: 11 UnionOperation, 1 Part]
        │   ├── Badge6 (Model, desc=13)
        │   │   └── [12 geometry/asset children: 11 UnionOperation, 1 Part]
        │   ├── Leader (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   └── [118 leaf primitives: 100 Part, 14 MeshPart, 2 UnionOperation, 2 WedgePart]
        ├── chunk3 (Model, desc=4494, scripts=7)
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── MGrass (Model, desc=11)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Door (Model, desc=10)
        │   │   └── [10 geometry/asset children: 9 Part, 1 StringValue]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Models (Model, desc=576)
        │   │   └── [72 geometry/asset children: 72 Model]
        │   ├── Lanterns (Model, desc=196)
        │   │   └── [14 geometry/asset children: 14 Model]
        │   ├── Door (Model, desc=10)
        │   │   └── [10 geometry/asset children: 9 Part, 1 StringValue]
        │   ├── Curves (Model, desc=132)
        │   │   └── [12 geometry/asset children: 12 Model]
        │   ├── Gate (Model, desc=144)
        │   │   └── [134 geometry/asset children: 113 Part, 20 WedgePart, 1 Model]
        │   ├── pokemonshelterer (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Grass (Model, desc=1510)
        │   │   └── [755 geometry/asset children: 755 Part]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── laz_e_boy (Model, desc=28, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── curiouscat (Model, desc=30, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── soyoungsohigh (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Door (Model, desc=10)
        │   │   └── [10 geometry/asset children: 9 Part, 1 StringValue]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── HackableShrubbery (Model, desc=10)
        │   │   └── [5 geometry/asset children: 2 Part, 1 StringValue, 1 Model, 1 UnionOperation]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── Student (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── hater (Model, desc=19, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Camper (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── highspirits (Model, desc=20, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── loser (Model, desc=28, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Rookie (Model, desc=28)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   ├── Pokemon Center (Model, desc=116)
        │   │   └── [116 geometry/asset children: 78 Part, 36 WedgePart, 2 UnionOperation]
        │   ├── Lights (Model, desc=64)
        │   │   └── [55 geometry/asset children: 55 Part]
        │   ├── Door (Model, desc=10)
        │   │   └── [10 geometry/asset children: 9 Part, 1 StringValue]
        │   ├── RockClimb (Model, desc=66)
        │   │   └── [34 geometry/asset children: 33 Part, 1 StringValue]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Gate (Model, desc=144)
        │   │   └── [134 geometry/asset children: 113 Part, 20 WedgePart, 1 Model]
        │   ├── Enthusiast (Model, desc=18)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid, 1 NumberValue]
        │   ├── RockClimb (Model, desc=62)
        │   │   └── [32 geometry/asset children: 31 Part, 1 StringValue]
        │   ├── GenesectBlocker (Model, desc=23)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Defaultio (Model, desc=21)
        │   │   └── [14 geometry/asset children: 11 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   └── [1053 leaf primitives: 975 Part, 60 WedgePart, 18 UnionOperation]
        ├── chunk31 (Model, desc=400)
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── RockSmash (Model, desc=3)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 StringValue]
        │   ├── RockSmash (Model, desc=3)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 StringValue]
        │   ├── RockSmash (Model, desc=3)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 StringValue]
        │   ├── RockSmash (Model, desc=3)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 StringValue]
        │   ├── RockSmash (Model, desc=3)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 StringValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 Model]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── RockSmash (Model, desc=3)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 StringValue]
        │   ├── RockSmash (Model, desc=3)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 StringValue]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 Model]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── Model (Model, desc=5)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 Model]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 Model]
        │   ├── RockSmash (Model, desc=3)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 StringValue]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── RockSmash (Model, desc=3)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 StringValue]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   ├── RockSmash (Model, desc=3)
        │   │   └── [3 geometry/asset children: 1 Part, 1 UnionOperation, 1 StringValue]
        │   ├── Model (Model, desc=22)
        │   │   └── [2 geometry/asset children: 1 Model, 1 Part]
        │   └── [76 leaf primitives: 71 Part, 3 WedgePart, 2 UnionOperation]
        ├── chunk14 (Model, desc=3938, scripts=6)
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── MGrass (Model, desc=1)
        │   │   └── [1 geometry/asset children: 1 Part]
        │   ├── Gate (Model, desc=78)
        │   │   └── [78 geometry/asset children: 66 Part, 12 WedgePart]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── CrateStack (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 UnionOperation]
        │   ├── CrateStack (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 UnionOperation]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 UnionOperation]
        │   ├── Grass (Model, desc=110)
        │   │   └── [55 geometry/asset children: 55 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=2)
        │   │   └── [2 geometry/asset children: 2 UnionOperation]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Crane (Model, desc=774)
        │   │   └── [708 geometry/asset children: 666 Part, 33 WedgePart, 8 CornerWedgePart, 1 Camera]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── PROP Bulldozer by MilkyWay7170 (Model, desc=571)
        │   │   └── [8 geometry/asset children: 8 Model]
        │   ├── Model (Model, desc=4)
        │   │   └── [4 geometry/asset children: 2 UnionOperation, 2 Part]
        │   ├── Yellow Work light w/o Generator (Model, desc=166)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Worker (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 NumberValue, 1 Pants, 1 Shirt]
        │   ├── Worker (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 NumberValue, 1 Pants, 1 Shirt]
        │   ├── Wood Crate (Model, desc=90)
        │   │   └── [19 geometry/asset children: 19 Part]
        │   ├── Pansage (Model, desc=91)
        │   │   └── [46 geometry/asset children: 45 Part, 1 UnionOperation]
        │   ├── Wood Crate (Model, desc=90)
        │   │   └── [19 geometry/asset children: 19 Part]
        │   ├── Truck (Model, desc=34)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Wood Crate (Model, desc=90)
        │   │   └── [19 geometry/asset children: 19 Part]
        │   ├── Wood Crate (Model, desc=90)
        │   │   └── [19 geometry/asset children: 19 Part]
        │   ├── Worker (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 NumberValue, 1 Pants, 1 Shirt]
        │   ├── Wood Crate (Model, desc=90)
        │   │   └── [19 geometry/asset children: 19 Part]
        │   ├── Wood Crate (Model, desc=90)
        │   │   └── [19 geometry/asset children: 19 Part]
        │   ├── Wood Crate (Model, desc=90)
        │   │   └── [19 geometry/asset children: 19 Part]
        │   ├── Pansear (Model, desc=85)
        │   │   └── [43 geometry/asset children: 42 Part, 1 UnionOperation]
        │   ├── Panpour (Model, desc=101)
        │   │   └── [51 geometry/asset children: 50 Part, 1 UnionOperation]
        │   ├── Wood Crate (Model, desc=90)
        │   │   └── [19 geometry/asset children: 19 Part]
        │   ├── Wood Crate (Model, desc=90)
        │   │   └── [19 geometry/asset children: 19 Part]
        │   ├── Wood Crate (Model, desc=90)
        │   │   └── [19 geometry/asset children: 19 Part]
        │   ├── Wood Crate (Model, desc=90)
        │   │   └── [19 geometry/asset children: 19 Part]
        │   ├── Wood Crate (Model, desc=90)
        │   │   └── [19 geometry/asset children: 19 Part]
        │   ├── Worker (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 NumberValue, 1 Pants, 1 Shirt]
        │   ├── Wood Crate (Model, desc=90)
        │   │   └── [19 geometry/asset children: 19 Part]
        │   ├── Worker (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 NumberValue, 1 Pants, 1 Shirt]
        │   ├── Yellow Work light w/o Generator (Model, desc=168)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Yellow Work light w/o Generator (Model, desc=168)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── noway (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── bragging (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── stap (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── pokes (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid, 1 Shirt]
        │   ├── talking (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── telling (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Leader (Model, desc=16)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   └── [87 leaf primitives: 65 Part, 22 TrussPart]
        ├── chunk51 (Model, desc=272)
        │   ├── Model (Model, desc=32)
        │   │   └── [32 geometry/asset children: 32 WedgePart]
        │   ├── Model (Model, desc=15)
        │   │   └── [4 geometry/asset children: 3 Part, 1 Model]
        │   ├── Jirachi (Model, desc=61)
        │   │   └── [34 geometry/asset children: 30 Part, 4 UnionOperation]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 15 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 15 Part]
        │   ├── Monument (Model, desc=63)
        │   │   └── [63 geometry/asset children: 53 Part, 9 WedgePart, 1 StringValue]
        │   ├── Model (Model, desc=15)
        │   │   └── [4 geometry/asset children: 3 Part, 1 Model]
        │   ├── Model (Model, desc=15)
        │   │   └── [15 geometry/asset children: 15 Part]
        │   └── [31 leaf primitives: 31 Part]
        ├── chunk54 (Model, desc=69)
        │   ├── Model (Model, desc=8)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   └── [56 leaf primitives: 53 Part, 3 UnionOperation]
        ├── chunk19 (Model, desc=3802, scripts=23)
        │   ├── Hote 2 lights (Model, desc=16)
        │   │   └── [8 geometry/asset children: 8 Part]
        │   ├── Model (Model, desc=16)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=16)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Model]
        │   ├── Model (Model, desc=15)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=18)
        │   │   └── [5 geometry/asset children: 4 UnionOperation, 1 Model]
        │   ├── Model (Model, desc=10)
        │   │   └── [1 geometry/asset children: 1 Model]
        │   ├── Model (Model, desc=56)
        │   │   └── [47 geometry/asset children: 47 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [5 geometry/asset children: 3 WedgePart, 2 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 2 Part, 1 Model]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── BlimpBridge (Model, desc=7)
        │   │   └── [5 geometry/asset children: 5 Part]
        │   ├── Model (Model, desc=29)
        │   │   └── [29 geometry/asset children: 29 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=16)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Model]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 2 Part, 1 Model]
        │   ├── Model (Model, desc=15)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=33)
        │   │   └── [6 geometry/asset children: 4 WedgePart, 1 Model, 1 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=114)
        │   │   └── [98 geometry/asset children: 98 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 2 Part, 1 Model]
        │   ├── Model (Model, desc=15)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=16)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=18)
        │   │   └── [5 geometry/asset children: 4 UnionOperation, 1 Model]
        │   ├── Model (Model, desc=15)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=59)
        │   │   └── [51 geometry/asset children: 51 Part]
        │   ├── Model (Model, desc=6)
        │   │   └── [6 geometry/asset children: 6 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=10)
        │   │   └── [5 geometry/asset children: 4 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=15)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=20)
        │   │   └── [20 geometry/asset children: 10 WedgePart, 10 Part]
        │   ├── Model (Model, desc=16)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=24)
        │   │   └── [22 geometry/asset children: 14 Part, 8 WedgePart]
        │   ├── Model (Model, desc=12)
        │   │   └── [4 geometry/asset children: 4 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=13)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=16)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=16)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Model]
        │   ├── Model (Model, desc=13)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=13)
        │   │   └── [11 geometry/asset children: 11 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=15)
        │   │   └── [10 geometry/asset children: 10 Part]
        │   ├── Model (Model, desc=12)
        │   │   └── [3 geometry/asset children: 2 TrussPart, 1 Model]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=102)
        │   │   └── [3 geometry/asset children: 2 Part, 1 Model]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=24)
        │   │   └── [22 geometry/asset children: 14 Part, 8 WedgePart]
        │   ├── Model (Model, desc=285)
        │   │   └── [212 geometry/asset children: 195 Part, 12 WedgePart, 5 Model]
        │   ├── Model (Model, desc=41)
        │   │   └── [18 geometry/asset children: 16 Part, 1 Model, 1 UnionOperation]
        │   ├── Model (Model, desc=16)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Model]
        │   ├── Model (Model, desc=121)
        │   │   └── [56 geometry/asset children: 42 Part, 14 Model]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=18)
        │   │   └── [5 geometry/asset children: 4 UnionOperation, 1 Model]
        │   ├── Model (Model, desc=30)
        │   │   └── [28 geometry/asset children: 24 Part, 4 WedgePart]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 UnionOperation, 1 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [5 geometry/asset children: 3 WedgePart, 2 Part]
        │   ├── Model (Model, desc=9)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Model (Model, desc=33)
        │   │   └── [6 geometry/asset children: 4 WedgePart, 1 Model, 1 Part]
        │   ├── Model (Model, desc=7)
        │   │   └── [3 geometry/asset children: 2 Part, 1 Model]
        │   ├── #Item (Model, desc=5)
        │   │   └── [4 geometry/asset children: 1 Part, 1 UnionOperation, 1 IntValue, 1 Model]
        │   ├── TrussFrame (Model, desc=10)
        │   │   └── [10 geometry/asset children: 10 TrussPart]
        │   ├── Part (Part, desc=4)
        │   │   └── [4 geometry/asset children: 3 SurfaceLight, 1 CylinderMesh]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Door (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 Part, 1 StringValue]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Door (Model, desc=5)
        │   │   └── [5 geometry/asset children: 4 Part, 1 StringValue]
        │   ├── Door (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 Part, 1 StringValue]
        │   ├── Door (Model, desc=5)
        │   │   └── [5 geometry/asset children: 4 Part, 1 StringValue]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Blimp (Model, desc=375)
        │   │   └── [8 geometry/asset children: 7 Model, 1 UnionOperation]
        │   ├── Casino (Model, desc=102)
        │   │   └── [79 geometry/asset children: 74 Part, 4 WedgePart, 1 Model]
        │   ├── Imaginaerum (Model, desc=16)
        │   │   └── [11 geometry/asset children: 9 Part, 1 Pants, 1 Humanoid]
        │   ├── Dumpster (Model, desc=11)
        │   │   └── [5 geometry/asset children: 1 Model, 1 StringValue, 1 MeshPart, 1 UnionOperation, 1 Part]
        │   ├── EclipseGrunt1 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── allidoiswin (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── arceuslegend (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── arthater (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── brokenow (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Shirt, 1 Pants, 1 Humanoid]
        │   ├── dreamon (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── garbagetalk (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── impressedbytech (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── mediocreartist (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── mediumincome (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── mighttrygym (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── nomocoins (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── notanartist (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── noteverydayexceptforus (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── oldguy (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── ontheedge (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── seeinsparkles (Model, desc=16, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── shopper (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── thinkinboutballs (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── toorich5u (Model, desc=16, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Shirt, 1 Pants, 1 Humanoid]
        │   ├── wannamovehere (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Shirt, 1 Pants, 1 Humanoid]
        │   ├── welcometoanthian (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 8 MeshPart, 8 Part]
        │   ├── EclipseGrunt2 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
        │   ├── Jake (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Tess (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   └── [738 leaf primitives: 703 Part, 12 UnionOperation, 12 WedgePart, 6 MeshPart, 5 TrussPart]
        ├── chunk52 (Model, desc=1673, scripts=13)
        │   ├── Union (UnionOperation, desc=1, scripts=1)
        │   │   └── Script (Script)
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Beach Babe (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 NumberValue]
        │   ├── Tess (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── NPC2 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── NPC11 (Model, desc=14, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [10 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants]
        │   ├── NPC8 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Door (Model, desc=11)
        │   │   └── [11 geometry/asset children: 10 Part, 1 StringValue]
        │   ├── House (Model, desc=61)
        │   │   └── [61 geometry/asset children: 59 Part, 2 WedgePart]
        │   ├── NPC1 (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── House (Model, desc=61)
        │   │   └── [61 geometry/asset children: 59 Part, 2 WedgePart]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── NPC7 (Model, desc=16, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 9 Part, 1 Pants, 1 Humanoid]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Door (Model, desc=10)
        │   │   └── [10 geometry/asset children: 9 Part, 1 StringValue]
        │   ├── BoatMan (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Pokemon Center (Model, desc=116)
        │   │   └── [116 geometry/asset children: 78 Part, 36 WedgePart, 2 UnionOperation]
        │   ├── Model (Model, desc=37)
        │   │   └── [23 geometry/asset children: 23 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=37)
        │   │   └── [23 geometry/asset children: 23 Part]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── BPShop (Model, desc=114)
        │   │   └── [114 geometry/asset children: 78 Part, 36 WedgePart]
        │   ├── NPC6 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── NPC9 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Powered Dinghy (Model, desc=120)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Door (Model, desc=10)
        │   │   └── [10 geometry/asset children: 9 Part, 1 StringValue]
        │   ├── NPC5 (Model, desc=17, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── NPC4 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Shirt, 1 Pants, 1 Humanoid]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── Gate (Model, desc=139)
        │   │   └── [129 geometry/asset children: 108 Part, 20 WedgePart, 1 Model]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Door (Model, desc=4)
        │   │   └── [4 geometry/asset children: 3 Part, 1 StringValue]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── NPC10 (Model, desc=14, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [10 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Beach Bum (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Shirt, 1 Pants, 1 Humanoid, 1 NumberValue]
        │   ├── NPC12 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Roger (Model, desc=19)
        │   │   └── [14 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 BodyColors]
        │   ├── PortTickets (Model, desc=45)
        │   │   └── [45 geometry/asset children: 42 Part, 3 WedgePart]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── NPC3 (Model, desc=15, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   ├── PalmTree (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Lantern (Model, desc=13)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   └── [178 leaf primitives: 109 Part, 64 WedgePart, 5 UnionOperation]
        ├── gym8k (Model, desc=443)
        │   ├── Reed (Model, desc=78)
        │   │   └── [7 geometry/asset children: 7 Model]
        │   ├── Arch (Model, desc=20)
        │   │   └── [6 geometry/asset children: 3 UnionOperation, 2 Model, 1 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Reed (Model, desc=78)
        │   │   └── [7 geometry/asset children: 7 Model]
        │   ├── Reed (Model, desc=78)
        │   │   └── [7 geometry/asset children: 7 Model]
        │   ├── Model (Model, desc=10)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Arch (Model, desc=20)
        │   │   └── [6 geometry/asset children: 3 UnionOperation, 2 Model, 1 Part]
        │   ├── Model (Model, desc=10)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Model (Model, desc=10)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Leader (Model, desc=42)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 BodyColors, 1 Shirt, 1 Pants]
        │   ├── Badge8 (Model, desc=27)
        │   │   └── [18 geometry/asset children: 15 UnionOperation, 3 Model]
        │   └── [49 leaf primitives: 40 Part, 9 UnionOperation]
        ├── chunk57 (Model, desc=956, scripts=1)
        │   ├── ScienceDude (Model, desc=26, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 14 Part]
        │   ├── Light (Model, desc=6)
        │   │   └── [5 geometry/asset children: 4 Part, 1 UnionOperation]
        │   ├── Light (Model, desc=6)
        │   │   └── [5 geometry/asset children: 4 Part, 1 UnionOperation]
        │   ├── Neon (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Neon (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Scientist (Model, desc=26)
        │   │   └── [14 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 14 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 14 Part]
        │   ├── Light (Model, desc=6)
        │   │   └── [5 geometry/asset children: 4 Part, 1 UnionOperation]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 14 Part]
        │   ├── Box (Model, desc=15)
        │   │   └── [15 geometry/asset children: 15 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 14 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 14 Part]
        │   ├── Box (Model, desc=15)
        │   │   └── [15 geometry/asset children: 15 Part]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Box (Model, desc=15)
        │   │   └── [15 geometry/asset children: 15 Part]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Neon (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Light (Model, desc=6)
        │   │   └── [5 geometry/asset children: 4 Part, 1 UnionOperation]
        │   ├── Light (Model, desc=6)
        │   │   └── [5 geometry/asset children: 4 Part, 1 UnionOperation]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Neon (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 Part, 1 UnionOperation]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 14 Part]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Box (Model, desc=15)
        │   │   └── [15 geometry/asset children: 15 Part]
        │   ├── Scientist (Model, desc=26)
        │   │   └── [14 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Scientist (Model, desc=26)
        │   │   └── [14 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 14 Part]
        │   ├── Model (Model, desc=14)
        │   │   └── [14 geometry/asset children: 14 Part]
        │   ├── Barrel (Model, desc=18)
        │   │   └── [9 geometry/asset children: 9 Part]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── Barrel (Model, desc=14)
        │   │   └── [7 geometry/asset children: 7 Part]
        │   ├── ComputerInteract (Model, desc=2)
        │   │   └── [2 geometry/asset children: 1 Part, 1 StringValue]
        │   └── [183 leaf primitives: 155 Part, 26 TrussPart, 2 UnionOperation]
        ├── gym8a (Model, desc=312, scripts=1)
        │   ├── Model (Model, desc=8)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=8)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=45)
        │   │   └── [45 geometry/asset children: 45 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=12)
        │   │   └── [12 geometry/asset children: 11 Part, 1 UnionOperation]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 16 Part]
        │   ├── Model (Model, desc=36)
        │   │   └── [15 geometry/asset children: 13 Part, 2 Model]
        │   ├── Model (Model, desc=21)
        │   │   └── [21 geometry/asset children: 21 Part]
        │   ├── InfoGuide (Model, desc=26, scripts=1)
        │   │   ├── Interact (ModuleScript)
        │   │   └── [13 geometry/asset children: 10 Part, 1 Humanoid, 1 Pants, 1 Shirt]
        │   └── [122 leaf primitives: 100 Part, 22 UnionOperation]
        ├── gym8b (Model, desc=165)
        │   ├── Model (Model, desc=10)
        │   │   └── [2 geometry/asset children: 2 Model]
        │   ├── Enthusiast (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid, 1 NumberValue]
        │   └── [139 leaf primitives: 137 Part, 2 UnionOperation]
        ├── gym8c (Model, desc=393)
        │   ├── Reed (Model, desc=78)
        │   │   └── [7 geometry/asset children: 7 Model]
        │   ├── Model (Model, desc=8)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Mo Laterns (Model, desc=6)
        │   │   └── [2 geometry/asset children: 1 UnionOperation, 1 Model]
        │   ├── Reed (Model, desc=78)
        │   │   └── [7 geometry/asset children: 7 Model]
        │   ├── Model (Model, desc=8)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=26)
        │   │   └── [26 geometry/asset children: 22 Part, 4 UnionOperation]
        │   ├── Student (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 NumberValue, 1 Pants, 1 Shirt]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 9 Part, 7 UnionOperation]
        │   └── [148 leaf primitives: 128 Part, 9 UnionOperation, 8 MeshPart, 3 WedgePart]
        ├── gym8d (Model, desc=339)
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 16 Part]
        │   ├── Model (Model, desc=30)
        │   │   └── [15 geometry/asset children: 15 Part]
        │   ├── Model (Model, desc=30)
        │   │   └── [15 geometry/asset children: 15 Part]
        │   ├── Model (Model, desc=33)
        │   │   └── [33 geometry/asset children: 29 Part, 4 UnionOperation]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 16 Part]
        │   ├── Model (Model, desc=16)
        │   │   └── [14 geometry/asset children: 9 Part, 5 UnionOperation]
        │   ├── Model (Model, desc=47)
        │   │   └── [47 geometry/asset children: 47 Part]
        │   ├── Model (Model, desc=17)
        │   │   └── [17 geometry/asset children: 11 Part, 6 UnionOperation]
        │   ├── Model (Model, desc=17)
        │   │   └── [17 geometry/asset children: 11 Part, 6 UnionOperation]
        │   ├── Journalist (Model, desc=15)
        │   │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
        │   └── [92 leaf primitives: 90 Part, 2 UnionOperation]
        ├── gym8e (Model, desc=774)
        │   ├── Reed (Model, desc=78)
        │   │   └── [7 geometry/asset children: 7 Model]
        │   ├── Reed (Model, desc=78)
        │   │   └── [7 geometry/asset children: 7 Model]
        │   ├── Reed (Model, desc=78)
        │   │   └── [7 geometry/asset children: 7 Model]
        │   ├── Model (Model, desc=8)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Reed (Model, desc=78)
        │   │   └── [7 geometry/asset children: 7 Model]
        │   ├── Reed (Model, desc=78)
        │   │   └── [7 geometry/asset children: 7 Model]
        │   ├── Model (Model, desc=8)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Reed (Model, desc=78)
        │   │   └── [7 geometry/asset children: 7 Model]
        │   ├── Reed (Model, desc=78)
        │   │   └── [7 geometry/asset children: 7 Model]
        │   ├── Reed (Model, desc=78)
        │   │   └── [7 geometry/asset children: 7 Model]
        │   ├── Enthusiast (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid, 1 NumberValue]
        │   └── [109 leaf primitives: 104 Part, 5 UnionOperation]
        ├── gym8f (Model, desc=450)
        │   ├── Model (Model, desc=8)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=8)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Reed (Model, desc=78)
        │   │   └── [7 geometry/asset children: 7 Model]
        │   ├── Curve (Model, desc=20)
        │   │   └── [20 geometry/asset children: 20 Part]
        │   ├── Model (Model, desc=8)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=8)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Carbink (Model, desc=77)
        │   │   └── [5 geometry/asset children: 5 Model]
        │   ├── Model (Model, desc=8)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Model (Model, desc=8)
        │   │   └── [2 geometry/asset children: 1 Part, 1 Model]
        │   ├── Punk Guy (Model, desc=27)
        │   │   └── [14 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   ├── Reed (Model, desc=78)
        │   │   └── [7 geometry/asset children: 7 Model]
        │   └── [90 leaf primitives: 83 Part, 7 UnionOperation]
        ├── gym8g (Model, desc=380)
        │   ├── Model (Model, desc=24)
        │   │   └── [24 geometry/asset children: 24 Part]
        │   ├── Mo Laterns (Model, desc=6)
        │   │   └── [2 geometry/asset children: 1 UnionOperation, 1 Model]
        │   ├── Model (Model, desc=16)
        │   │   └── [16 geometry/asset children: 16 Part]
        │   ├── Model (Model, desc=17)
        │   │   └── [17 geometry/asset children: 17 Part]
        │   ├── Model (Model, desc=3)
        │   │   └── [3 geometry/asset children: 3 Part]
        │   ├── Model (Model, desc=22)
        │   │   └── [22 geometry/asset children: 22 Part]
        │   ├── Model (Model, desc=18)
        │   │   └── [18 geometry/asset children: 18 Part]
        │   ├── Punk Guy (Model, desc=23)
        │   │   └── [14 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
        │   └── [243 leaf primitives: 236 Part, 5 UnionOperation, 2 WedgePart]
        ├── gym8h (Model, desc=248)
        │   ├── Reed (Model, desc=78)
        │   │   └── [7 geometry/asset children: 7 Model]
        │   ├── Student (Model, desc=17)
        │   │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 NumberValue, 1 Pants, 1 Shirt]
        │   └── [151 leaf primitives: 148 Part, 3 UnionOperation]
        ├── gym8i (Model, desc=200)
        │   ├── Arch (Model, desc=20)
        │   │   └── [6 geometry/asset children: 3 UnionOperation, 2 Model, 1 Part]
        │   ├── Arch (Model, desc=20)
        │   │   └── [6 geometry/asset children: 3 UnionOperation, 2 Model, 1 Part]
        │   ├── Arch (Model, desc=20)
        │   │   └── [6 geometry/asset children: 3 UnionOperation, 2 Model, 1 Part]
        │   ├── Arch (Model, desc=20)
        │   │   └── [6 geometry/asset children: 3 UnionOperation, 2 Model, 1 Part]
        │   ├── Mo Laterns (Model, desc=6)
        │   │   └── [2 geometry/asset children: 1 UnionOperation, 1 Model]
        │   └── [109 leaf primitives: 109 Part]
        ├── gym8j (Model, desc=258)
        │   ├── Model (Model, desc=36)
        │   │   └── [15 geometry/asset children: 13 Part, 2 Model]
        │   ├── Chest (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 Part, 1 MeshPart]
        │   ├── Chest (Model, desc=3)
        │   │   └── [3 geometry/asset children: 2 Part, 1 MeshPart]
        │   ├── Enthusiast (Model, desc=14)
        │   │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Humanoid, 1 NumberValue]
        │   ├── Model (Model, desc=23)
        │   │   └── [23 geometry/asset children: 23 Part]
        │   └── [172 leaf primitives: 172 Part]
        └── chunk55 (Model, desc=13808, scripts=13)
            ├── Model (Model, desc=27)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=26)
            │   └── [26 geometry/asset children: 26 Part]
            ├── WIP (Model, desc=3)
            │   └── [3 geometry/asset children: 3 Part]
            ├── TEBlocker1 (Model, desc=15, scripts=1)
            │   ├── Interact (ModuleScript)
            │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
            ├── Journalist (Model, desc=15)
            │   └── [12 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid, 1 NumberValue]
            ├── Tess2 (Model, desc=14)
            │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
            ├── Model (Model, desc=7)
            │   └── [7 geometry/asset children: 7 Part]
            ├── EclipseGrunt2 (Model, desc=15, scripts=1)
            │   ├── Interact (ModuleScript)
            │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
            ├── Beach Babe (Model, desc=16)
            │   └── [12 geometry/asset children: 9 Part, 1 Pants, 1 Humanoid, 1 NumberValue]
            ├── Model (Model, desc=5)
            │   └── [5 geometry/asset children: 5 Part]
            ├── Model (Model, desc=27)
            │   └── [1 geometry/asset children: 1 Model]
            ├── Triangles (Model, desc=288)
            │   └── [144 geometry/asset children: 144 WedgePart]
            ├── Model (Model, desc=9)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=21)
            │   └── [12 geometry/asset children: 9 Part, 3 Model]
            ├── Model (Model, desc=9)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=480)
            │   └── [162 geometry/asset children: 136 Part, 23 WedgePart, 3 Model]
            ├── CoffeeGuy (Model, desc=14)
            │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
            ├── NPC2 (Model, desc=18, scripts=1)
            │   ├── Interact (ModuleScript)
            │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
            ├── NPC1 (Model, desc=15, scripts=1)
            │   ├── Interact (ModuleScript)
            │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
            ├── Punk Guy (Model, desc=19)
            │   └── [14 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
            ├── Gate (Model, desc=139)
            │   └── [129 geometry/asset children: 108 Part, 20 WedgePart, 1 Model]
            ├── Tess (Model, desc=14)
            │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
            ├── Punk Guy (Model, desc=19)
            │   └── [14 geometry/asset children: 10 Part, 1 Humanoid, 1 Shirt, 1 Pants, 1 NumberValue]
            ├── TEBlocker2 (Model, desc=15, scripts=1)
            │   ├── Interact (ModuleScript)
            │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
            ├── TEBlocker3 (Model, desc=15, scripts=1)
            │   ├── Interact (ModuleScript)
            │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
            ├── EclipseAdmin (Model, desc=16)
            │   └── [12 geometry/asset children: 9 Part, 1 Humanoid, 1 Pants, 1 Shirt]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 9 Part, 1 UnionOperation]
            ├── Model (Model, desc=383)
            │   └── [7 geometry/asset children: 6 MeshPart, 1 Model]
            ├── Model (Model, desc=42)
            │   └── [42 geometry/asset children: 42 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 9 Part, 1 UnionOperation]
            ├── Model (Model, desc=5)
            │   └── [5 geometry/asset children: 5 Part]
            ├── Model (Model, desc=5)
            │   └── [5 geometry/asset children: 5 Part]
            ├── Powered Dinghy (Model, desc=120)
            │   └── [2 geometry/asset children: 2 Model]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 9 Part, 1 UnionOperation]
            ├── Model (Model, desc=7)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=2)
            │   └── [2 geometry/asset children: 1 UnionOperation, 1 Part]
            ├── Model (Model, desc=8)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=5)
            │   └── [5 geometry/asset children: 5 Part]
            ├── Model (Model, desc=8)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 9 Part, 1 UnionOperation]
            ├── Model (Model, desc=27)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=27)
            │   └── [1 geometry/asset children: 1 Model]
            ├── Model (Model, desc=5)
            │   └── [5 geometry/asset children: 5 Part]
            ├── Model (Model, desc=27)
            │   └── [1 geometry/asset children: 1 Model]
            ├── Model (Model, desc=151)
            │   └── [3 geometry/asset children: 3 Model]
            ├── Door (Model, desc=10)
            │   └── [10 geometry/asset children: 9 Part, 1 StringValue]
            ├── Model (Model, desc=22)
            │   └── [22 geometry/asset children: 22 Part]
            ├── Model (Model, desc=42)
            │   └── [42 geometry/asset children: 42 Part]
            ├── Model (Model, desc=27)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=42)
            │   └── [42 geometry/asset children: 42 Part]
            ├── Model (Model, desc=9)
            │   └── [9 geometry/asset children: 9 Part]
            ├── Model (Model, desc=34)
            │   └── [34 geometry/asset children: 34 Part]
            ├── Model (Model, desc=8)
            │   └── [3 geometry/asset children: 2 Part, 1 Model]
            ├── Model (Model, desc=27)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=1)
            │   └── [1 geometry/asset children: 1 UnionOperation]
            ├── Model (Model, desc=27)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=5)
            │   └── [5 geometry/asset children: 5 Part]
            ├── Model (Model, desc=8)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=36)
            │   └── [15 geometry/asset children: 13 Part, 2 Model]
            ├── Model (Model, desc=19)
            │   └── [19 geometry/asset children: 19 Part]
            ├── Model (Model, desc=17)
            │   └── [9 geometry/asset children: 9 Part]
            ├── Model (Model, desc=8)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=8)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=8)
            │   └── [8 geometry/asset children: 8 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 9 Part, 1 UnionOperation]
            ├── Model (Model, desc=42)
            │   └── [42 geometry/asset children: 42 Part]
            ├── Model (Model, desc=8)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=27)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=9)
            │   └── [9 geometry/asset children: 9 Part]
            ├── Model (Model, desc=8)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=8)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=5)
            │   └── [5 geometry/asset children: 5 Part]
            ├── Model (Model, desc=8)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=8)
            │   └── [3 geometry/asset children: 2 Part, 1 Model]
            ├── Model (Model, desc=8)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=45)
            │   └── [45 geometry/asset children: 45 Part]
            ├── Model (Model, desc=35)
            │   └── [35 geometry/asset children: 35 Part]
            ├── Model (Model, desc=8)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=23)
            │   └── [23 geometry/asset children: 23 Part]
            ├── Model (Model, desc=30)
            │   └── [10 geometry/asset children: 9 Part, 1 Model]
            ├── Model (Model, desc=8)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=9)
            │   └── [9 geometry/asset children: 9 Part]
            ├── Triangles (Model, desc=252)
            │   └── [126 geometry/asset children: 126 WedgePart]
            ├── Base (Model, desc=5)
            │   └── [1 geometry/asset children: 1 Model]
            ├── Model (Model, desc=9)
            │   └── [9 geometry/asset children: 9 Part]
            ├── Model (Model, desc=8)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=8)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Logo (Model, desc=115)
            │   └── [11 geometry/asset children: 10 Model, 1 Part]
            ├── Model (Model, desc=73)
            │   └── [73 geometry/asset children: 73 Part]
            ├── Model (Model, desc=9)
            │   └── [9 geometry/asset children: 9 Part]
            ├── Model (Model, desc=9)
            │   └── [9 geometry/asset children: 9 Part]
            ├── Model (Model, desc=9)
            │   └── [9 geometry/asset children: 9 Part]
            ├── Model (Model, desc=42)
            │   └── [42 geometry/asset children: 42 Part]
            ├── WIP (Model, desc=10)
            │   └── [6 geometry/asset children: 6 Part]
            ├── Model (Model, desc=2)
            │   └── [2 geometry/asset children: 2 UnionOperation]
            ├── Model (Model, desc=19)
            │   └── [19 geometry/asset children: 19 Part]
            ├── Model (Model, desc=8)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Scarecrow1 (Model, desc=28)
            │   └── [18 geometry/asset children: 15 Part, 2 Model, 1 UnionOperation]
            ├── Model (Model, desc=42)
            │   └── [42 geometry/asset children: 42 Part]
            ├── Model (Model, desc=42)
            │   └── [42 geometry/asset children: 42 Part]
            ├── Model (Model, desc=8)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=8)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=8)
            │   └── [3 geometry/asset children: 2 Part, 1 Model]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Logo (Model, desc=115)
            │   └── [11 geometry/asset children: 10 Model, 1 Part]
            ├── Model (Model, desc=19)
            │   └── [19 geometry/asset children: 19 Part]
            ├── Model (Model, desc=8)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=144)
            │   └── [144 geometry/asset children: 144 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=144)
            │   └── [144 geometry/asset children: 144 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=29)
            │   └── [29 geometry/asset children: 11 UnionOperation, 10 Part, 8 MeshPart]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Scarecrow2 (Model, desc=28)
            │   └── [18 geometry/asset children: 15 Part, 2 Model, 1 UnionOperation]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=34)
            │   └── [34 geometry/asset children: 34 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=151)
            │   └── [3 geometry/asset children: 3 Model]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Statue (Model, desc=95)
            │   └── [58 geometry/asset children: 51 Part, 5 UnionOperation, 1 Model, 1 MeshPart]
            ├── Model (Model, desc=151)
            │   └── [3 geometry/asset children: 3 Model]
            ├── Logo (Model, desc=115)
            │   └── [11 geometry/asset children: 10 Model, 1 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=4)
            │   └── [4 geometry/asset children: 4 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=144)
            │   └── [144 geometry/asset children: 144 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=151)
            │   └── [3 geometry/asset children: 3 Model]
            ├── Model (Model, desc=7)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=592)
            │   └── [55 geometry/asset children: 39 Part, 10 Model, 6 WedgePart]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=144)
            │   └── [144 geometry/asset children: 144 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=9)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=9)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=9)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=9)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=7)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=9)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=5)
            │   └── [3 geometry/asset children: 2 WedgePart, 1 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=27)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=7)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=9)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=383)
            │   └── [7 geometry/asset children: 6 MeshPart, 1 Model]
            ├── Model (Model, desc=27)
            │   └── [1 geometry/asset children: 1 Model]
            ├── Model (Model, desc=9)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=27)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=7)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=9)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=7)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=13)
            │   └── [8 geometry/asset children: 8 Part]
            ├── Model (Model, desc=27)
            │   └── [2 geometry/asset children: 1 Model, 1 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=17)
            │   └── [9 geometry/asset children: 9 Part]
            ├── Model (Model, desc=9)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=7)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=9)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=7)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=9)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=10)
            │   └── [10 geometry/asset children: 10 Part]
            ├── Model (Model, desc=9)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=9)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=9)
            │   └── [7 geometry/asset children: 7 Part]
            ├── Model (Model, desc=383)
            │   └── [7 geometry/asset children: 6 MeshPart, 1 Model]
            ├── Model (Model, desc=32)
            │   └── [32 geometry/asset children: 32 Part]
            ├── Model (Model, desc=383)
            │   └── [7 geometry/asset children: 6 MeshPart, 1 Model]
            ├── Model (Model, desc=383)
            │   └── [7 geometry/asset children: 6 MeshPart, 1 Model]
            ├── Model (Model, desc=383)
            │   └── [7 geometry/asset children: 6 MeshPart, 1 Model]
            ├── Model (Model, desc=2)
            │   └── [2 geometry/asset children: 2 UnionOperation]
            ├── Model (Model, desc=34)
            │   └── [34 geometry/asset children: 34 Part]
            ├── Model (Model, desc=44)
            │   └── [44 geometry/asset children: 22 Part, 20 WedgePart, 2 UnionOperation]
            ├── Model (Model, desc=44)
            │   └── [44 geometry/asset children: 22 Part, 20 WedgePart, 2 UnionOperation]
            ├── Model (Model, desc=8)
            │   └── [8 geometry/asset children: 4 WedgePart, 4 Part]
            ├── Model (Model, desc=45)
            │   └── [45 geometry/asset children: 45 Part]
            ├── Model (Model, desc=8)
            │   └── [8 geometry/asset children: 4 WedgePart, 4 Part]
            ├── Model (Model, desc=24)
            │   └── [24 geometry/asset children: 24 Part]
            ├── Model (Model, desc=44)
            │   └── [44 geometry/asset children: 22 Part, 20 WedgePart, 2 UnionOperation]
            ├── Model (Model, desc=8)
            │   └── [8 geometry/asset children: 4 WedgePart, 4 Part]
            ├── Model (Model, desc=44)
            │   └── [44 geometry/asset children: 22 Part, 20 WedgePart, 2 UnionOperation]
            ├── Model (Model, desc=16)
            │   └── [16 geometry/asset children: 16 Part]
            ├── Model (Model, desc=8)
            │   └── [8 geometry/asset children: 4 WedgePart, 4 Part]
            ├── Model (Model, desc=8)
            │   └── [8 geometry/asset children: 4 WedgePart, 4 Part]
            ├── Model (Model, desc=14)
            │   └── [14 geometry/asset children: 14 Part]
            ├── Model (Model, desc=8)
            │   └── [8 geometry/asset children: 4 WedgePart, 4 Part]
            ├── Model (Model, desc=383)
            │   └── [7 geometry/asset children: 6 MeshPart, 1 Model]
            ├── Model (Model, desc=8)
            │   └── [8 geometry/asset children: 4 WedgePart, 4 Part]
            ├── Model (Model, desc=12)
            │   └── [12 geometry/asset children: 11 Part, 1 UnionOperation]
            ├── Model (Model, desc=44)
            │   └── [44 geometry/asset children: 22 Part, 20 WedgePart, 2 UnionOperation]
            ├── Model (Model, desc=9)
            │   └── [9 geometry/asset children: 9 Part]
            ├── Model (Model, desc=8)
            │   └── [8 geometry/asset children: 4 WedgePart, 4 Part]
            ├── Model (Model, desc=45)
            │   └── [45 geometry/asset children: 45 Part]
            ├── Model (Model, desc=383)
            │   └── [7 geometry/asset children: 6 MeshPart, 1 Model]
            ├── Model (Model, desc=8)
            │   └── [8 geometry/asset children: 4 WedgePart, 4 Part]
            ├── Model (Model, desc=8)
            │   └── [8 geometry/asset children: 4 WedgePart, 4 Part]
            ├── Model (Model, desc=21)
            │   └── [21 geometry/asset children: 21 Part]
            ├── Model (Model, desc=17)
            │   └── [17 geometry/asset children: 17 Part]
            ├── Model (Model, desc=17)
            │   └── [17 geometry/asset children: 17 Part]
            ├── FakeDoor (Model, desc=9)
            │   └── [5 geometry/asset children: 5 Part]
            ├── Model (Model, desc=14)
            │   └── [14 geometry/asset children: 14 Part]
            ├── Model (Model, desc=44)
            │   └── [44 geometry/asset children: 22 Part, 20 WedgePart, 2 UnionOperation]
            ├── BoatMan (Model, desc=14)
            │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt]
            ├── EclipseGrunt1 (Model, desc=14)
            │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
            ├── Model (Model, desc=383)
            │   └── [7 geometry/asset children: 6 MeshPart, 1 Model]
            ├── Model (Model, desc=21)
            │   └── [21 geometry/asset children: 21 Part]
            ├── Model (Model, desc=44)
            │   └── [44 geometry/asset children: 22 Part, 20 WedgePart, 2 UnionOperation]
            ├── Model (Model, desc=47)
            │   └── [47 geometry/asset children: 47 Part]
            ├── Model (Model, desc=44)
            │   └── [44 geometry/asset children: 22 Part, 20 WedgePart, 2 UnionOperation]
            ├── Model (Model, desc=16)
            │   └── [16 geometry/asset children: 16 Part]
            ├── SandCastle (Model, desc=4)
            │   └── [3 geometry/asset children: 1 Model, 1 UnionOperation, 1 StringValue]
            ├── Model (Model, desc=8)
            │   └── [8 geometry/asset children: 4 WedgePart, 4 Part]
            ├── Model (Model, desc=8)
            │   └── [8 geometry/asset children: 4 WedgePart, 4 Part]
            ├── Part (Part, desc=4)
            │   └── [4 geometry/asset children: 4 ManualWeld]
            ├── NPC6 (Model, desc=15, scripts=1)
            │   ├── Interact (ModuleScript)
            │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
            ├── NPC7 (Model, desc=15, scripts=1)
            │   ├── Interact (ModuleScript)
            │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
            ├── NPC8 (Model, desc=15, scripts=1)
            │   ├── Interact (ModuleScript)
            │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
            ├── NPC3 (Model, desc=15, scripts=1)
            │   ├── Interact (ModuleScript)
            │   └── [11 geometry/asset children: 8 Part, 1 Humanoid, 1 Shirt, 1 Pants]
            ├── NPC9 (Model, desc=15, scripts=1)
            │   ├── Interact (ModuleScript)
            │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
            ├── NPC5 (Model, desc=16, scripts=1)
            │   ├── Interact (ModuleScript)
            │   └── [11 geometry/asset children: 8 Part, 1 Pants, 1 Shirt, 1 Humanoid]
            ├── Aniva (Model, desc=40)
            │   └── [13 geometry/asset children: 9 Part, 1 Humanoid, 1 BodyColors, 1 Shirt, 1 Pants]
            ├── NPC10 (Model, desc=45, scripts=1)
            │   ├── Interact (ModuleScript)
            │   └── [12 geometry/asset children: 8 Part, 1 Humanoid, 1 Pants, 1 Shirt, 1 BodyColors]
            └── [2780 leaf primitives: 2716 Part, 42 WedgePart, 22 UnionOperation]
```