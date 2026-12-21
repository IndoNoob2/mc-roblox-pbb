# FEATURE DISCOVERY REPORT (PHASE 3)

> **Verification Status:** `VERIFIED` — Derived exclusively from line-by-line inspection of all 244 non-data/non-interact scripts, schema parsing of all 21 data modules, and classification of all 470 `.Interact` modules (`735/735` scripts).

---

## 1. Core Architectural Identity of the Game
Static source forensics prove this place (`Pengujian Beta`, `placeId: 96084932696793`, `Version: v12.11 - Z-Fighting & Overlap Cleanup`) is a **4-layer historical palimpsest**:
1. **Layer 1 — Original Pokémon Brick Bronze (PBB) Overhaul (`OVH`) Engine (`tbradm` / `lando64000`)**: Complete Gen 1–7 Pokémon RPG ported from *Pokémon Showdown* (`BattleEngine` + `BattleData`), server-authoritative MVC `PlayerDataService` + `BitBuffer` persistence, 73 dynamic `MapChunks`, 27 `Indoors`, 2 `SubContexts` (`Colosseum`, `Resort`), Day Care/Breeding, Underwater Mining, PB Stamps, Rotom GBC, PvP ELO, and Multiplayer Trading.
2. **Layer 2 — Community Revival Continuation Fork**: Added Gyms 7–8 (`chunk47..57`, `gym7`, `gym8a..k`), Frostveil City, Port Decca, Crescent Town, Cresselia (`chunk54`), Mew (`chunk57`), Foxy's Lucky Lotto (`buyTicket`/`giveTicketItems`), Pokédollar `bpstore`, `Funzy 9999` shouts, and modded monetization payouts (`UMV1/3/6` = 6 batteries, `PBSIntro` = +100 spins, `PBSpins` = 5/10/50).
3. **Layer 3 — 2020 Open-Source Asset Reupload (`mrbobbilly`, `7/19/2020`)**: Reuploaded sprites/textures after the May 20, 2020 asset deletion, embedded `READ ME VERY IMPORTANT  [DOCUMENTATION]` (`0018`) & `TODOLIST` (`0019`), and added `Workspace.AdminPanel` (`0001`–`0017`) and `Workspace.HD Admin` (`0020`–`0026`).
4. **Layer 4 — Current Owner's `Pengujian Beta` Modernization (`UserId 542926867`, `v12.11`)**:
   - Complete **Mitis Town & Route 1 3D Rework** (`Workspace.World_Mitis_Route1`, `Workspace.World_Interiors_SkyPods`, PBR `SurfaceAppearance` templates, `DoorAndCameraController`, `AmbientWorldMotion`, modern OST audio IDs).
   - Custom **`OwnerAdmin` Suite** (17 modules, 43 commands, `OwnerAdmin_Backups`, Menu.Options hook, `_f.OwnerAdminTimeOverride`, `_f.PlayerEventIndex`).
   - Modernized `ControlScript`/`MasterControl` bridging Roblox `PlayerModule`, `Utilities.promptTextInput` (`UICorner`), `UserOwnsGamePassAsync`, `SDriver` owner `/skip` & `/skipintro` (`trainerName = 'AurS'`), and `PlayerEvents.GiveAurSArceus`.

---

## 2. Unexpected & Non-Obvious Features Discovered Beyond Standard UI Inspection
1. **Underwater Mining Minigame (`FEAT_058`)**: Full `14×10` grid excavation using UMV submarine (`ToggleSubmarine`), Drill/Dynamite, 50-hit wall stability, 54 weighted items (`Chance^1.2`), and `0.51%` Fossilized Egg (85% Togepi, 5% each Uxie/Mesprit/Azelf).
2. **Poké Ball Stamps Capsule Editor & Spin Wheel (`FEAT_059`)**: 832 unique particle-effect stamps (31 active particles × 20 colors × 4 styles across 5 rarity tiers) attached to Pokémon send-out VFX.
3. **Playable Gen 1 Game Boy Color Cutscene (`RotomGBC`, `FEAT_061`)**: Complete tile-map Lavender Town cutscene with custom Gen 1 bitmap font and Helix Fossil Easter egg — **silently skipped on mobile/touch devices**.
4. **18 Custom PBB Type Poké Balls (`FEAT_026`)**: Rotating daily at Anthian Poké Ball Emporium (`2,000` each, `3.5×` catch rate against matching type) + custom Shiny-only Halloween Mega Gengar (`gengariteh`) and `bidoofrainbow`.
5. **Foxy's Lucky Lotto (`FEAT_040`)**: 7-day × 5-tier prize matrix awarding Mega Stones and Saturday Master Balls — severely vulnerable due to missing server payment verification.
6. **Anthian Third-Party Clothing Shop (`RorianBraviary`, `FEAT_062`)**: Live server-side `require(512475604)` catalog shop with severe concurrency/security bugs.
7. **Complete 43-Command `OwnerAdmin` Panel (`FEAT_063`)**: Dynamically injected only when server confirms `UserId == 542926867`.
8. **Unauthenticated `GiveAurSArceus` Backdoor (`FEAT_077`)**: Client-callable `PDS:completeEvent('GiveAurSArceus')` printing Lv.100 6×31 IV `cheatSpeed = 999` Arceus.
9. **30 Active Anti-Exploit Honeypot Remotes (`FEAT_067`)**: `ReplicatedStorage.Remote/*` (except `Launch` and `GetWorldTime`), plus `_p` metatable trap on `ServerStorage.Plugins` and obfuscated `ScriptContext` rename.
10. **Unintegrated / Retired Systems**: `VoltorbFlip` (broken 223-descendant GUI), `ManaphyEvent` (retired 1/1100 beach wave), `WearableBag` (disabled for R15), `HoverTest` secret dev chunk, `TestPlayerData` commented Lv.60 6-Dark-Legendary boss team.
