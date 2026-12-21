# LEGACY, DISABLED & UNUSED SYSTEM AUDIT (PHASE 11 & 13)

> **Verification Status:** `VERIFIED` — 100% of disabled scripts (`10`), backup folders (`2`), dead CoreScripts (`3`), retired events, broken demos, and anomalous containers inspected.

---

## 1. All 10 Disabled `BaseScript` Instances (`Enabled = false`) [`VERIFIED`]

| ScriptID | Class | Full Path | Purpose & Reason Disabled |
|---|---|---|---|
| `SCR_0026` | `LocalScript` | `Workspace.HD Admin.ThumbnailCamera.LocalScript` | HD Admin asset thumbnail preview stub |
| `SCR_0089` | `Script` | `ServerScriptService.ShutdownWarning` | Legacy shutdown poller using `MarketplaceService:GetProductInfo(2882066126)` in tight `wait()` loop; fires `Remote.ShuttingDownEvent` which collides with `Network`'s honeypot! |
| `SCR_0454` | `Script` | `ServerStorage.Stuff.Lava v2.Script` | Legacy Brimber/volcano animated lava texture/damage prototype |
| `SCR_0460` | `Script` | `ServerStorage.Stuff.icosahedron` | Geometric polyhedron generation utility script |
| `SCR_0466` | `LocalScript` | `ServerStorage.ThirdParty.RorianBraviary.RBModule.RorianBraviary.Transmitter` | Disabled in storage; cloned and enabled at runtime by `RBModule` (causes 30Hz `SizeChange` InvokeServer flood) |
| `SCR_0467` | `LocalScript` | `ServerStorage.ThirdParty.RorianBraviary.RBModule.SRorianBraviary.Transmitter` | Unused duplicate of `RorianBraviary.Transmitter` |
| `SCR_0698` | `LocalScript` | `StarterPlayer.StarterPlayerScripts.CameraScript` | Legacy 2015 Roblox CameraScript (+ 12 child modules `0699`–`0710`, incl. 41 KB `ClickToMove`) — superseded by default Roblox camera & `DoorAndCameraController` |
| `SCR_0711` | `LocalScript` | `StarterPlayer.StarterPlayerScripts.DisableCharacterCollision` | Redundant legacy player no-collide script (superseded by active `StarterGui.WalkThroughPlayers`) |
| `SCR_0713` | `LocalScript` | `StarterPlayer.StarterPlayerScripts.R15 NoCollide` | Second redundant legacy R15 no-collide script |
| `SCR_0716` | `LocalScript` | `StarterPlayer.StarterPlayerScripts.[READ ME, OPEN ME] OLDMASTERCONTROL.ControlScript` | Archived pre-modernization PBB `ControlScript` + 8 children (`0715`–`0724`); note 7 unrequired legacy children (`0727`–`0733`) remain orphaned under active `ControlScript` (SHA-256 identical) |

---

## 2. Retired, Unintegrated, Broken & Backup Systems (`VERIFIED`)

| System / Container | Location | Size / Scope | Verdict & Evidence |
|---|---|---|---|
| **Dead 2015 Roblox CoreScripts** | `ServerStorage.Stuff.{PlayerList, PlayerChat, BubbleChat}` (`0451`–`0453`) | 4,832 lines (`155 KB`) | **UNUSED** — Superseded by `Plugins.PlayerList` and native Legacy Chat (`ReplicatedFirst.Chat`) |
| **VoltorbFlip Minigame** | `ServerStorage.Stuff.VoltorbFlip` (`0458`–`0459`) | 223 GUI desc, 2 scripts | **UNUSED & BROKEN** — Buildthomas (2013/2016) demo; crashes on `tile.Image == Backfaces[false]` (string vs table) |
| **Manaphy Beach Wave Event** | `ServerStorage.Stuff.Exclude.ManaphyEvent` (`0455`) | 121 lines | **RETIRED** — Excluded from `ServerModules` because `InanimateInteract.ManaphyEgg` (`0621:L673-695`) is commented out (pre-OVH client-side creation) |
| **WearableBag Cosmetic System** | `Plugins.Menu.Options.WearableBag`, `Misc:L305-388`, `Remote.WBag` | Client + server commented | **RETIRED** — Disabled due to R15 (`-- R15 DOESN'T HAVE A "Torso"`) |
| **Z-Moves Scaffolding** | `BattleEngine` / `BattlePokemon` | Stubs only | **INCOMPLETE / UNWIRED** — No Z-Crystal triggers active |
| **PB Stamps Style 5 (`Rise`) + `Sand`/`Cosmic` Particles** | `RuntimeModules.PBStamps.StampData` (`0450`) | 2 disabled particles, 1 missing style | **UNFINISHED** — Icon exists on `673676504` but never implemented |
| **OwnerAdmin Backups** | `ServerStorage.OwnerAdmin_Backups` (`0670`–`0674`) | 5 ModuleScripts (157 KB) | **ARCHIVAL SNAPSHOTS** — Pre-OwnerAdmin backups (`GetShop` & `WearableBag` byte-identical; 3 others show exact 5-hunk patch diff) |
| **Legacy Map Backup** | `ServerStorage._LEGACY_MAP_BACKUP` | 3 chunks, `9,303` desc, `18` `.Interact` scripts | **ARCHIVAL BACKUP** — Pre-Mitis/Route 1 rework map backup |
| **Anomalous `Lighting` Models** | `Lighting.{oof, Fixing, Mountain Lady ×3, Mountain Man ×3, ImageLabel}` | `1,006` desc, `1` script (`oof.naysayer.Interact`) | **STRAY DEV STORAGE** — Builder models parked inside `Lighting` |
| **Duplicate `Plugins.Battle.Side`** | `SCR_0658` & `SCR_0663` | 370 lines × 2 | **DUPLICATE** — Byte-for-byte identical copies in `ServerStorage.Plugins.Battle` |
| **Deprecated DataStores** | `PermanentPlayerData`, `StarterStats`, `Notification` per-player | Commented in `DataPersistence` & `Notification` | **RETIRED** — Replaced by `PlayerDataV1` & `Notification_shard1..14` |
| **Commented Seasonal Events** | Oct 2016 White Haunter (`hallow`), Winter 2016 Santa (`chunk5/15/11`), October `pumpkinball`, Beast Trio `InsertService` | `DataService`, `GetShop`, `InanimateInteract`, `SDriver` | **RETIRED** — Seasonal triggers commented out; Ice Stone now permanently sold at `stnshp` (`3,000`) |
| **Commented Story / Debug Code** | `Events.onLoad_chunk43`, `onDoorFocused_Gate19`, `BeatenOgre` block, `db_btl` SpectateBoard spawner, `TestPlayerData` 6-Dark-Legendary team | `0647`, `0034`, `0035`, `0041` | **DISABLED / DEV-ONLY** |
| **Studio Plugin / Misc Stuff** | `Stuff.ModelProtection` (`0456`), `Stuff.DataManagerPluginAccess` (`0457`), `Todo.{Menu Bugs, Credits, UpdateLog}` (`0468`–`0470`), `OverhaulNotes` (`0083`–`0084`), `READ ME` (`0018`), `TODOLIST` (`0019`) | Dev docs & Studio helpers | **DEV/DOC ONLY** — Not part of player gameplay |
