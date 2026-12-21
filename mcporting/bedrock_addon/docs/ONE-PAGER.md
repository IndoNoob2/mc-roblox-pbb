# ONE-PAGER — Roria RPG (Minecraft Bedrock Edition)

> **Namespace:** `roria_rpg`  
> **Target Platform:** Minecraft Bedrock Edition (`min_engine_version: [1, 26, 60]`, Stable Script API `@minecraft/server 2.11.0` & `@minecraft/server-ui 2.3.0`, **zero Beta APIs**)  
> **Source Spec:** Reconstructed from `REVERSE_ENGINEERING/` (100% static audit of `Pengujian Beta`, `placeId: 96084932696793`)

---

## 1. Audience, Core Loop & Scope
- **Who Plays:** Solo or multiplayer (LAN / Realm / BDS) on Windows, Mobile (Android/iOS), and Consoles (via Realm).
- **Core Loop:** **Explore → Encounter → Battle → Capture → Train/Evolve → Challenge Gyms & Trade/PvP**.
- **Session Length:** 15–60+ minutes, auto-saved persistently to world dynamic properties.
- **In Scope (Gen 1–2 Target Architecture):**
  - **Implemented & Statically Validated (Milestone 1 Foundation):** Gen 1–2 creature database (`251` species, `src/data/species.json`, `evolutions.json`, `abilities.json`, `balls.json`), `34` Capture Balls (`16` Standard + `18` custom `3.5×` Type Balls), central `GameConfig` (`src/config.ts`), TypeScript + esbuild + ESLint + `node --test` pipeline, and `/scriptevent roria_rpg:selftest`.
  - **Planned (Gameplay Milestones — NOT YET IMPLEMENTED):** Showdown-faithful turn-based BattleEngine, Breeding/Day Care/Hatching, 5-Pouch Bag + infinite TMs, 50-Box PC Storage, 3 Currencies (`Pokédollars`, `BP`, `Crystals`), 5 Shop modes + Crystal Shop + Fixed Lucky Lotto, Multiplayer Atomic Trade, 1v1/2v2 PvP + ELO (`StandardPVPd`), Underwater Mining (`14×10`), Poké Ball Stamps, and Story Quests.
- **Explicitly Out of Scope / Removed:**
  - **All Admin Panels Removed:** Zero `HD Admin`, zero `Workspace.AdminPanel`, zero `OwnerAdmin` UI panels, zero `/skip` or `GiveAurSArceus` backdoors.
  - **No Roblox-Only Systems:** Zero `RorianBraviary`, zero Discord webhooks, zero 2015 CoreScripts, zero `ShutdownWarning`.
  - **Map Building Deferred:** Encounter/world triggers bind to data-driven zone definitions in `src/config.ts` rather than hardcoded map builds.

---

## 2. Player Rules & Edge Cases
1. **Party & Blackout:** Players carry 1–6 creatures. If all non-egg party creatures faint in battle, the player blacks out, loses `min(Base[badges] * maxPartyLevel, money)`, heals their party, and returns to their last safe checkpoint.
2. **Disconnect / Crash:** All state is persisted server-side in sharded dynamic properties (`<= 32 KB/key`). Leaving mid-battle resolves forfeits cleanly without item/creature loss; trades execute atomically in a single server tick so duplication/loss is impossible.
3. **Dimension Changes & Unloaded Chunks:** Creature state lives 100% in player data; spawned 3D Bedrock creature entities are strictly disposable visual projections re-synced near active players.
4. **Creative & Spectator Players:** Exempt from wild encounter triggers and blackout penalties unless explicitly initiating a battle.
5. **Fair Rules & Transparency:** Every timer (Ro-Powers, PvP turn timer, Unstuck cooldown) is visible on the actionbar/HUD; no fast-flashing UI animations (`< 3 Hz`); all monetization converted to in-game `Crystals` earned through gameplay milestones.
6. **Bug & Exploit Remediation:** All 25+ verified Roblox bugs/exploits are fixed by design (server-validated Lotto, no remote heal via `getPartyPokeBalls`, separate per-group Ro-Powers, server-enforced `untradable` & trade lock, server-enforced healthy party on PC close, fixed `choicelock`/`AIChooseMove`/Hidden Power/`tryRun`/`awardQueuedExp`/`tryCapture`, fixed 64 PP & Repel math).

---

## 3. Automated Verification & Self-Test
- **Headless Unit Tests:** `npm test` (`node --test test/*.test.ts`) validates every formula, battle edge case, sharded persistence, and all 25+ exploit regressions.
- **Static Checks:** `mw_check.py` (`json`, `manifest`, `identifiers`, `components`, `typescript`, `lint`, `test`).
- **Live Server Self-Test:** `/scriptevent roria_rpg:selftest` prints deterministic `[MWTEST] PASS|FAIL <name>` lines on Bedrock Dedicated Server.
