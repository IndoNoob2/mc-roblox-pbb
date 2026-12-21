# UI NAVIGATION & SCREEN FLOW (PHASE 10)

> **Verification Status:** `VERIFIED` — Reconstructed from `ReplicatedFirst.Loading`, `Driver`, `Plugins.Intro`, `Plugins.Menu` + all 11 sub-modules, `Plugins.BattleGui`, `Plugins.NPCChat`, `Plugins.TradeGui`, `Plugins.PVP`, `RuntimeModules.{Mining,PBStamps,RotomGBC}`, `OwnerAdmin.ClientUI`, and `DoorAndCameraController`.

---

## 1. Master Screen Navigation Graph

```mermaid
flowchart TD
    LOAD["LoadingGui (ReplicatedFirst.Loading)"] -->|"New / No ForceContinue"| TITLE["Continue / New Game Screen (Plugins.Intro)"]
    LOAD -->|"RTD Teleport / PlaySolo"| OW["Overworld HUD (MainGui + SimulatedCoreGui PlayerList)"]
    TITLE -->|"New Game"| INTRO["Bedroom Cutscene + Prof. Cypress Starter Pick"]
    INTRO --> OW
    TITLE -->|"Continue (PDS:continueGame)"| OW

    OW -->|"Menu Button (Top-Left)"| MENU["Main Menu Sidebar (Plugins.Menu)"]
    OW -->|"Click NPC / Object / Sign"| CHAT["NPCChat Dialogue & Yes/No Prompts"]
    OW -->|"Step in Grass / Trainer LOS / Fish"| BTL["BattleGui (Fight / Bag / Pokemon / Run)"]
    OW -->|"Enter Door (PBB Chunk)"| FADE["Utilities Fade -> Room/Chunk"]
    OW -->|"Touch Mitis Trigger (v12.11)"| MFADE["MitisDoorFadeGui -> SkyPod"]
    OW -->|"Touch Colosseum 2v2 / Spec Board"| PVPUI["PVP Challenge / 2v2 Queue / Spectate UI"]
    OW -->|"Resort Trade Request"| TRADE["TradeGui (4-Slot Offer + 5s Anti-Scam Lock)"]

    MENU --> PARTY["Party Screen (6 Slots: Summary / Switch / Give-Take Item / Field Move Fly)"]
    PARTY --> SUMMARY["Pokemon Summary (Info / Stats+EV-IV Pass / Moves / PB Stamps)"]
    MENU --> BAG["Bag UI (6 Tabs: Items, Medicine, Balls, Berries, Key Items, TMs/HMs)"]
    MENU --> DEX["Pokedex UI (738 Grid, 11 Zoom Levels, Seen/Caught, Detail View)"]
    MENU --> CARD["Trainer Card (Name, Badges 1-8, Dex, Money, BP)"]
    MENU --> MAP["Roria Region Map (14 Fly Destinations if Badge 4)"]
    MENU --> SAVE["Manual Save (PDS:saveGame)"]
    MENU --> RTD["RTD Modal (Adventure / Colosseum / Trade Resort / Follow Friend) [Event: ReceivedRTD]"]
    MENU --> ROP["Ro-Powers Modal (7 Groups, Lv 1-2, 1h Timer, Robux Purchase)"]
    MENU --> OPT["Options Modal (Autosave, Reduced Graphics, Get Unstuck 180s)"]

    OPT -->|"Owner Verified (OwnerAdmin:hello == true)"| OADMIN["OwnerAdmin Panel (ClientUI: 8 Categories, 43 Commands, Inspector, Audit Log)"]

    CHAT -->|"Nurse Joy"| HEAL["Heal Cutscene (PDS:getPartyPokeBalls)"]
    CHAT -->|"PC Terminal"| PC["PC Storage UI (8->50 Boxes, Move/Release/Summary/Wallpaper/Rename)"]
    CHAT -->|"Shopkeeper"| SHOP["Shop UI (Mart / pbemp / stnshp / bpstore / Robux Cash)"]
    CHAT -->|"Colosseum BP Clerk"| BPSHOP["BP Shop UI (37 Competitive Items)"]
    CHAT -->|"Anthian UMV Dock"| MINING["Underwater Mining UI (14x10 Grid, Drill/Dynamite, 50-Hit Wall)"]
    CHAT -->|"Stamp Shop"| STAMPS["PB Stamps Spinner & Capsule Editor (832 Stamps)"]
    CHAT -->|"Haunted GameBoy (Non-Touch Only)"| GBC["RotomGBC Playable Gen-1 Screen"]
    CHAT -->|"Anthian Clothing Shop"| RB["RorianBraviary Catalog ScreenGui"]
    CHAT -->|"Move Deleter / Reminder / Fossil / Daycare / Lotto"| MODAL["Decision Modal (PDS:makeDecision)"]

    BTL -->|"Fight"| MOVES["4-Move Panel + Mega Evolution Toggle"]
    BTL -->|"Bag (Disabled in PvP/2v2)"| BBAG["Battle Bag (3 Horizontal Rows: Balls / Medicine / Status)"]
    BTL -->|"Pokemon"| BPARTY["Switch Party Overlay + RemainingPartyGui"]
    BTL -->|"Win + Level Up"| EVO["Evolution Cutscene / Move-Learn Replace Modal"]
```

---

## 2. Screen State Transitions, Locks & Failure States (`VERIFIED`)

| UI Screen | Entry Gate / Condition | Locks Movement? | Empty / Error / Edge States | Server Calls |
|---|---|---|---|---|
| **Main Menu** | `Menu.enabled == true`, not in battle/chat/cutscene | Partially (sub-modals lock `MasterControl`) | Closes automatically on battle start; `Menu.open` guard bug (`L513`) can permit overlapping opens | None until sub-screen opened |
| **Bag** | Accessible from Menu or Battle (non-PvP) | Yes | Empty pouch shows blank grid; `sell` mode hides unsellable items (`Master Ball`, `Safari Ball`, Key Items) | `PDS:getBagPouch`, `getTMs`, `getBattleBag`, `useItem`, `giveItem`, `takeItem`, `tossItem`, `teachTM`, `sellItem` |
| **PC Storage** | Interact with PC terminal (blocked in battle) | Yes | Shows `MoreBoxes` GamePass upsell beyond Box 8; changes commit atomically only on `closePC` (error triggers Discord report) | `PDS:openPC`, `cPC`, `closePC` |
| **Shops / BP Shop** | NPC dialogue trigger | Yes | Returns `'nm'` (Not enough money/BP), `'fb'` (Bag full >=99), `'ao'` (Already owned TM); `>=10` Poké Balls triggers bonus Premier Ball toast | `PDS:getShop`, `maxBuy`, `buyItem`, `bMaxBuy`, `buyWithBP` |
| **RTD** | `completedEvents.ReceivedRTD == true` | Yes | Blocks Guests (`userId < 1`) and players with `IllegalPokemon`; fails gracefully if target friend offline/private | `GetPlayerPlaceInstanceAsync`, `TeleportService:Teleport*` |
| **Trade UI** | Resort context (`placeId 5471699911`) | Yes | 5s countdown resets whenever either offer changes (client-only!); cancels if either player leaves | `TradeRequest`, `TradeFunction`, `TradeEvent` |
| **Battle UI** | Wild / Trainer / PvP / 2v2 trigger | Yes (camera hijacked) | 90s PvP turn timer (client-enforced); fainted/trapped switch prompts; reconnect/spectator live feed | `BattleFunction`, `BattleEvent` |
| **OwnerAdmin** | `OwnerAdmin:hello == true` (`UserId == 542926867`) | Non-blocking floating overlay | Validation errors shown inline from `OwnerAdmin.Validator`; action results logged in Audit tab | `OwnerAdmin` (`hello`, `getUI`, `catalog`, `players`, `inspect`, `exec`, `audit`) |
| **Mitis Door Fade** | Touching `06_Exterior_Triggers` / SkyPod triggers | No (`MasterControl` untouched!) | **HAZARD:** `activeAnchor` fights `RenderStepped` camera if PBB battle/cutscene activates simultaneously | Pure client (`DoorAndCameraController`) |
