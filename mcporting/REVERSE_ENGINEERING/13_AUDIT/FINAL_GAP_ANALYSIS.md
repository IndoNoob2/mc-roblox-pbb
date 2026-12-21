# FINAL GAP ANALYSIS & RESIDUAL UNKNOWNS (PHASE 13)

> **Honesty Principle:** Everything that could NOT be verified statically from the open Studio Edit DataModel of `Pengujian Beta` (`96084932696793`) is disclosed below and registered in the REA residual-unknown ledger (`rea:record_unknown`).

---

## 1. Verified Residual Unknowns & Analysis Blind Spots

| Gap ID | Domain | Exact Unresolved Question | Status | Authority Required to Resolve | Impact on Bedrock Porting |
|---|---|---|---|---|---|
| `GAP_001` | **External Code (`HD Admin`)** | What exact commands, remotes, or GamePass prompts execute inside `Workspace.HD Admin.Settings.Loader -> require(3239236979)`? | `EXTERNAL` / `UNKNOWN` | Inspect cloud asset `3239236979` via authorized Roblox asset access | **NONE** — HD Admin is Roblox-specific and should not be ported |
| `GAP_002` | **External Code (`RorianBraviary`)** | What exact code runs inside `ThirdParty.RorianBraviary.RBModule -> require(512475604)` (also checking `0018.luau:L55` malware warning)? | `EXTERNAL` / `UNKNOWN` | Inspect cloud asset `512475604` via authorized access | **NONE** — Roblox avatar clothing catalog shop will not be ported |
| `GAP_003` | **Cloud DataStores** | What existing player data versions, `Banned.List` entries, `Doc.Reports`, or `EloRanks_StandardPVPd` scores currently exist in live universe `10781386555`? | `RESTRICTED` (Open Cloud `403 Forbidden`) | Grant `universe-datastores.objects:list/read` scope or inspect in Creator Dashboard | **LOW** — Only relevant if migrating live Roblox player saves to Bedrock |
| `GAP_004` | **Multi-Place Universe Scope** | Does universe `10781386555` contain any non-root places (separate Colosseum / Trade Resort places), or are `5359699923` / `5471671498` / `5471699911` strictly legacy fork IDs? (`/develop/v1/universes/.../places` returned 404) | `UNKNOWN` / `PARTIALLY VERIFIED` | Check Universe Places in Roblox Creator Dashboard / Studio Asset Manager | **LOW** — All `SubContexts.{Colosseum,Resort}` code & maps are already present inside root place `96084932696793` |
| `GAP_005` | **External Cloud Models (`InsertService`)** | Are `InsertService:LoadAsset` targets `656180015`/`656169938` (Heatran) and `664719910`/`664720287` (Diancie/Groudon) currently accessible under creator `542926867`? | `EXTERNAL` / `UNKNOWN` | Check asset permissions or runtime server log | **LOW** — Bedrock requires custom 3D entity models anyway |
| `GAP_006` | **External Visual/Audio Asset Availability** | Which of the `5,172` external Roblox asset IDs (`3,361` `GifData` sprite sheets, `56+` music tracks, `17` cry sheets, `15,716` mesh refs, PBR maps) are still live vs deleted in the May 20, 2020 wipe noted in `0018.luau`? | `EXTERNAL` / `REPLACEMENT_REQUIRED` | Live Roblox content loading (out of static scope) | **CRITICAL** — All assets must be newly authored/legally licensed for Bedrock |
| `GAP_007` | **Runtime Interaction Between Mitis `v12.11` & PBB `Driver`** | At runtime in `Pengujian Beta`, how does `Workspace.World_Mitis_Route1` (`MitisReworkSpawn`) physically overlap or collide with `ServerStorage.MapChunks.chunk1` when `Plugins.Chunk` loads `chunk1` into `Workspace`? | `PARTIALLY VERIFIED` (Static conflict confirmed; exact visual overlap requires runtime observation) | Static coordinate diff of `chunk1` vs `World_Mitis_Route1` or owner confirmation | **MEDIUM** — Clarify with owner whether Bedrock uses Mitis rework layout, original Roria chunks, or custom map |
| `GAP_008` | **Runtime Timing & Physics Edge Cases** | Exact runtime frame timings, tween feels, hitbox overlap edges, and hoverboard physics tuning cannot be observed statically (Strict Rule 2.1 prohibits Play Test) | `OUT OF SCOPE` (Static-Only Mandate) | Owner design tuning during Bedrock implementation | **LOW** — Bedrock has distinct movement/physics engine |

---

## 2. Strategic Design Decisions Required from Project Owner Before Porting
1. **IP & Asset Direction:** Confirm whether the Bedrock port will use original/legally licensed creature designs & audio (recommended — all `5,172` external Roblox assets are `REPLACEMENT_REQUIRED`).
2. **Bug Parity vs. Bug Fixing:** Confirm fixing the **25+ verified critical bugs/exploits** (`GiveAurSArceus`, `giveTicketItems`, `getPartyPokeBalls` remote heal, RoPowers all-7 bug, Trade non-atomic save, `AIChooseMove`, `choicelock`, Hidden Power, `tryRun`, `awardQueuedExp`, `PC_HasSpace`, Repel double-halving, 6-bit PP overflow) instead of porting bugs verbatim.
3. **Scope of Fork Features:** Decide which community/fork systems to include in Bedrock v1: Gyms 1–6 vs Gyms 1–8 (`chunk47..57` bug fixes), Underwater Mining, PB Stamps, Foxy's Lucky Lotto, RotomGBC, VoltorbFlip revival, ManaphyEvent revival, and `OwnerAdmin` (43 commands).
4. **Monetization Conversion:** Confirm how Roblox GamePasses (8), DevProducts (16), and Ro-Powers will convert to in-game progression/currency on Minecraft Bedrock.
