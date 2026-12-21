# SYSTEM FLOW DIAGRAMS (PHASE 4)

> **Verification Status:** `VERIFIED` — Every node and edge reflects verified Luau code paths.

---

## 1. Wild Encounter, Fishing & Egg Cycle Loop (`Plugins.WalkEvents`, `Plugins.Fishing`, `PlayerDataService`)

```mermaid
flowchart TD
    MOVE["Player Moves in Overworld (WalkEvents Heartbeat)"] --> DIST{"Accumulated Distance >= 2 studs?"}
    DIST -->|"No"| MOVE
    DIST -->|"Yes"| EGG["Increment Egg Step Counter (+1)"]
    EGG --> EGG512{"Counter >= 512 steps (1024 studs)?"}
    EGG512 -->|"Yes"| POST_EGG["POST('PDS', 'completedEggCycle')"]
    POST_EGG --> GATE{"Server Time Gate OK? (30s foot / 20s Basic / 15s Deluxe)"}
    GATE -->|"No"| DROP["Silently Drop (Anti-Speedhack)"]
    GATE -->|"Yes"| BREED["Daycare_tryBreed() + Reduce eggCycles * (1+FlameBody) * (1+RoPower2) + 256 DC EXP"]
    BREED --> HATCH{"Any eggCycles <= 0?"}
    HATCH -->|"Yes"| HATCH_EV["POST('hatch') -> Hatch Cutscene"]

    DIST -->|"Also Check Zone"| ZONE{"In Grass / Cave / Water Region?"}
    ZONE -->|"No"| MOVE
    ZONE -->|"Yes"| GRACE{"Post-Encounter Grace > 0? (8 steps)"}
    GRACE -->|"Yes"| DEC_GRACE["Decrement Grace"]
    GRACE -->|"No"| ROLL{"Roll < EncounterRate (Default 12%)?"}
    ROLL -->|"No"| MOVE
    ROLL -->|"Yes"| REPEL{"Repel Active AND Wild Level < FirstNonEggLevel?"}
    REPEL -->|"Yes"| SKIP_ENC["Skip Encounter (Decrement Repel)"]
    REPEL -->|"No"| SYNC["Apply 50% Synchronize Nature + Shiny/HA Rolls -> Start Wild Battle"]
```

---

## 2. Battle Engine Turn Execution & `getfenv` Event Pipeline (`BattleEngine`)

```mermaid
flowchart TD
    START["Both Sides Submit Decisions (BattleEvent:choose)"] --> SORT["Build Action Queue: Switches -> Mega Evo -> Moves (Priority desc, Speed desc, TrickRoom, Random tie)"]
    SORT --> NEXT["Pop Next Action"]
    NEXT -->|"Switch"| SW["runEvent('SwitchOut') -> Swap Active -> Entry Hazards -> runEvent('Start')"]
    NEXT -->|"Mega"| MG["BattlePokemon:formeChange -> MegaColors Burst VFX -> Update Stats/Ability"]
    NEXT -->|"Capture (Wild)"| CAP["BattleEngine:tryCapture() -> Calc a, Crit c, Shake b -> 1 or 4 Rolls"]
    CAP -->|"Caught"| OWN["Register Pokedex + Add Party/PC (or Overflow) + End Battle"]
    NEXT -->|"Move"| MV["runEvent('BeforeMove') -> Deduct PP -> Check Accuracy (random(99) >= acc)"]
    MV -->|"Hit"| DMG["getDamage(): Base -> Spread(0.75) -> Weather -> Crit(1.5) -> Rand(85..100) -> STAB -> TypeChart -> Burn -> ModifyDamage -> min 1"]
    DMG --> APPLY["Apply Damage -> Secondary Status/Boosts -> Check Faint -> Queue EXP/EVs"]
    APPLY --> RESIDUAL{"End of Turn?"}
    RESIDUAL -->|"Yes"| EOT["runEvent('Residual'): Weather -> Leech Seed -> Burn/Poison -> Perish Song -> Screens/TrickRoom"]
    EOT --> WIN{"All Foes Fainted?"}
    WIN -->|"Yes"| REWARD["awardQueuedExp (Cap 80) -> Evolution Checks -> Prize Money / BP / ELO -> Battle Cleanup"]
    WIN -->|"No"| NEXT
```

---

## 3. Dual World & Door Architecture Conflict (PBB Chunks vs. Mitis v12.11 SkyPods)

```mermaid
flowchart LR
    subgraph PBB["Legacy PBB World Pipeline"]
        C1["Plugins.Chunk + Chunk.Door + Chunk.Room"] --> C2["DataRequest('Chunk' / 'LocalIndoorsOrigin')"]
        C2 --> C3["Clone ServerStorage.MapChunks/Indoors -> PlayerGui -> Workspace"]
        C3 --> C4["Utilities.FadeOut -> MasterControl Lock -> MusicManager Update"]
    end

    subgraph MITIS["Custom v12.11 Mitis Rework Pipeline"]
        M1["Workspace.World_Mitis_Route1.06_Exterior_Triggers (Attributes)"] --> M2["StarterPlayerScripts.DoorAndCameraController"]
        M2 --> M3["MitisDoorFadeGui -> Teleport to Workspace.World_Interiors_SkyPods"]
        M3 --> M4["BindToRenderStep Clamped Camera (PBB_IndoorCamAnchor: ClampX=4, ClampZ=2, FOV=45)"]
    end

    M4 -.->|"UNCOORDINATED! Camera Fight if PBB Battle/Cutscene Triggers Indoors"| BTL_CAM["Plugins.Battle / Events Camera"]
```

---

## 4. Underwater Mining Minigame Flow (`MiningService` + `RuntimeModules.Mining`)

```mermaid
flowchart TD
    DOCK["Interact UMV Dock (Event: DamBusted)"] --> BATT{"Bag has >=1 umvbattery?"}
    BATT -->|"No"| BUY["Prompt UMV1/3/6 DevProduct (BUG: all grant 6!)"]
    BATT -->|"Yes"| DIVE["PDS:dive() -> Consume 1 Battery -> ToggleSubmarine(true)"]
    DIVE --> GEN["MiningService: Generate 14x10 Grid (54 items weighted Chance^1.2 + 7 Iron Obstacles)"]
    GEN --> DIG["Player Clicks Tile: Drill (1 wall hit) or Dynamite (2 wall hits)"]
    DIG --> COLLAPSE{"Wall Stability >= 50 Hits?"}
    COLLAPSE -->|"Yes"| FIN["PDS:finishDig() -> Award Fully Uncovered Items (Fossilized Egg: 85% Togepi, 5% Lake Trio)"]
    FIN --> MORE{"Mines Used < 17?"}
    MORE -->|"Yes"| NEXT_DIG["PDS:nextDig() -> Next Wall"]
    MORE -->|"No"| SURF["Resurface -> ToggleSubmarine(false) -> Autosave"]
```
