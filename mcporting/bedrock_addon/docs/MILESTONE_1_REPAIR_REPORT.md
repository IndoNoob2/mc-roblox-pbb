# Milestone 1 Foundation Repair Report

> **Date:** 2026-12-21  
> **Project:** `mcporting/bedrock_addon/`  
> **Audit Reference:** [MILESTONE_1_FOUNDATION_AUDIT.md](./MILESTONE_1_FOUNDATION_AUDIT.md)

---

## 1. Problems Discovered & Fixed

1. **Missing `node_modules` & missing `globals` dependency (`AUD-001`, `AUD-002`):**
   - `eslint.config.mjs` imported `globals` which was absent from `package.json`. Added `"globals": "^15.14.0"` to `devDependencies` and ran `npm install` (generating `package-lock.json`).
2. **Broken ESLint 9 CLI flag (`AUD-003`):**
   - `eslint src --ext .ts` failed under ESLint 9 flat config. Fixed to `eslint src`.
3. **Invalid `generate-data` script path & ESM stub (`AUD-004`, `AUD-009`):**
   - `package.json` pointed to `scripts/generate-data.js` instead of `scripts/generate-data.ts`, and `generate-data.ts` used `__dirname` in ESM and wrote empty `[]` stubs.
   - Updated `package.json` to `node scripts/generate-data.ts` (using Node `v26.11.1` native TypeScript stripping) and rewrote `scripts/generate-data.ts` to normalize and validate Gen 1–2 (`251` species) from PokéAPI DB + `34` Capture Balls from `item_texture.json`.
4. **Non-portable `clean` script (`AUD-005`):**
   - Replaced POSIX `rm -rf` / `rm -f` with cross-platform Node `fs.rmSync` in `package.json`.
5. **Missing `typecheck`, `validate`, and broken build entry point (`AUD-006`, `AUD-007`, `AUD-008`):**
   - Created `src/main.ts` importing `DEFAULT_CONFIG` and preserving `/scriptevent roria_rpg:selftest`.
   - Configured `esbuild` bundling (`src/main.ts` -> `dist/main.js`, externalizing `@minecraft/server` and `@minecraft/server-ui`) after `tsc --noEmit`.
   - Updated `scripts/copy-scripts.js` to recursively copy `.js` files preserving directory structure while excluding `*.test.js`, `*.spec.js`, and `.map` files.
6. **Missing unit tests (`AUD-010`):**
   - Created `test/config.test.ts`, `test/data-generator.test.ts`, and `test/manifest-and-build.test.ts` executed via `node --test test/*.test.ts`.
7. **Outdated documentation (`AUD-011`, `AUD-012`, `AUD-013`):**
   - Synchronized `docs/ONE-PAGER.md`, `docs/ASSET_MANIFEST_PLAN.md`, and `PROJECT/RORIA_RPG_DEVELOPMENT_STATUS.md` to `251` species (Gen 1–2), `34` Capture Balls, Lean 3-State micro-expressions (`DEC-012`), and canonical status labels.
8. **Git hygiene:**
   - Added `mcporting/bedrock_addon/.gitignore` (`node_modules/`, `dist/`).

---

## 2. Files Changed / Created

- `mcporting/bedrock_addon/.gitignore` (created)
- `mcporting/bedrock_addon/package.json` (updated)
- `mcporting/bedrock_addon/package-lock.json` (created by `npm install`)
- `mcporting/bedrock_addon/src/main.ts` (created)
- `mcporting/bedrock_addon/scripts/copy-scripts.js` (updated)
- `mcporting/bedrock_addon/scripts/generate-data.ts` (rewritten)
- `mcporting/bedrock_addon/src/data/{species,evolutions,abilities,balls}.json` (generated)
- `mcporting/bedrock_addon/behavior_pack/scripts/main.js` (rebuilt via `esbuild` from `src/main.ts`)
- `mcporting/bedrock_addon/test/{config,data-generator,manifest-and-build}.test.ts` (created)
- `mcporting/bedrock_addon/docs/MILESTONE_1_FOUNDATION_AUDIT.md` (created)
- `mcporting/bedrock_addon/docs/MILESTONE_1_DATA_VALIDATION_REPORT.json` (generated)
- `mcporting/bedrock_addon/docs/MILESTONE_1_REPAIR_REPORT.md` (created)
- `mcporting/bedrock_addon/docs/MILESTONE_1_VALIDATION_REPORT.md` (created)
- `mcporting/bedrock_addon/docs/ONE-PAGER.md` (updated)
- `mcporting/bedrock_addon/docs/ASSET_MANIFEST_PLAN.md` (updated)
- `PROJECT/RORIA_RPG_DEVELOPMENT_STATUS.md` (updated)

---

## 3. Architectural Decisions Made

- **TypeScript Execution & Build Strategy:**
  - Strict typechecking via `tsc --noEmit` (`tsconfig.json` `strict: true`).
  - Bundling via `esbuild` (`--bundle --platform=neutral --format=esm --target=es2022 --external:@minecraft/server --external:@minecraft/server-ui`) to produce a single Bedrock-compatible `behavior_pack/scripts/main.js`.
  - Direct Node `v26.11.1` native TypeScript execution for `scripts/generate-data.ts` and `node --test test/*.test.ts` (zero extra runtime runner dependency needed).
- **Dependencies Added:** `globals` (`^15.14.0`, `devDependencies`). **Removed:** none.

---

## 4. Remaining Risks & Recommended Next Milestone

- **Source Data Gaps:** Raw Roblox Lua tables for `moves`, `encounters`, `trainers`, and non-ball `items` are not present in the workspace; these remain `PLANNED` until authored or imported from an approved source.
- **Runtime Verification:** Minecraft Bedrock Edition / BDS runtime is unavailable in this environment; `/scriptevent roria_rpg:selftest` has not been runtime-executed in-game.
- **Recommended Next Milestone:** Milestone 2 — Core Pure TypeScript Domain (`src/core/creature.ts`, `formulas.ts`, `typeChart.ts`) + BDS runtime verification of Milestone 1 self-test.
