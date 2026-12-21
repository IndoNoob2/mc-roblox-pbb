# Milestone 1 Validation Report

> **Date:** 2026-12-21  
> **Environment:** Windows (`win32`), Node.js `v26.11.1`, npm `11.20.0`

---

## 1. Commands Executed & Results

| Check | Command | Result | Details |
|---|---|---|---|
| **Clean** | `npm run clean` | **PASS** | Removed `dist/` and `behavior_pack/scripts/*.js` cleanly on Windows. |
| **Typecheck** | `npm run typecheck` (`tsc --noEmit`) | **PASS** | `0` errors under `strict: true`. |
| **Lint** | `npm run lint` (`eslint src`) | **PASS** | `0` errors, `0` warnings. |
| **Data Generator** | `npm run generate-data` (`node scripts/generate-data.ts`) | **PASS** | `251` species (`1..251`), `34` balls (`16` standard + `18` type), `valid=true`. |
| **Production Build** | `npm run build` | **PASS** | `tsc --noEmit` + `esbuild` (`dist/main.js` `3.0kb`) + `copy-scripts.js` -> `behavior_pack/scripts/main.js`. |
| **Unit Tests** | `npm test` (`node --test test/*.test.ts`) | **PASS** | `10/10` passed across `4` suites (`0` failed, `0` skipped). |
| **Bedrock Static Check** | `python mcporting/.agents/skills/minewright-checks/scripts/mw_check.py mcporting/bedrock_addon` | **PASS (7 pass, 1 skip)** | `json`, `manifest`, `identifiers`, `components`, `typescript`, `lint`, `test` all `pass`; `mct` `skip` (opt-in). |
| **Minecraft Runtime (BDS)** | `/scriptevent roria_rpg:selftest` in Bedrock Dedicated Server | **NOT TESTED** | Bedrock Dedicated Server / Minecraft client runtime unavailable in this environment. |

---

## 2. Data Generator Validation Summary

From [MILESTONE_1_DATA_VALIDATION_REPORT.json](./MILESTONE_1_DATA_VALIDATION_REPORT.json):
- **Species count:** `251` / `251` (`1..251`)
- **Missing National Dex IDs:** `0`
- **Duplicate Dex IDs / String IDs:** `0`
- **Invalid References:** `0`
- **Missing Required Fields:** `0`
- **Capture Balls:** `34` (`16` standard + `18` type), `0` missing textures in `item_texture.json`
- **Excluded Cross-Gen Evolutions:** `38` edges crossing outside Gen 1–2 (e.g., `52 meowth -> 863 perrserker`, `133 eevee -> 470 leafeon`) recorded explicitly.
- **Documented Source Gaps:** `moves`, `encounters`, `trainers`, and non-ball `items` lack raw JSON/Lua tables in workspace and were not fabricated.

---

## 3. Unit Test Breakdown

- `test/config.test.ts` (2 tests): `DEFAULT_CONFIG` defaults & `createConfig(true)` timer scaling.
- `test/data-generator.test.ts` (5 tests): 251 species integrity, 34 balls, duplicate Dex ID detection, missing species detection, cross-gen evolution exclusion.
- `test/manifest-and-build.test.ts` (3 tests): BP/RP manifest format & UUIDs, stable Minecraft APIs (`2.11.0` / `2.3.0`, zero beta), compiled `behavior_pack/scripts/main.js` & `roria_rpg:selftest`.
