# Milestone 1 Foundation Audit

> **Project:** Roria RPG (`mcporting/bedrock_addon/`)  
> **Audit Date:** 2026-12-21  
> **Authoritative Decisions:** `PROJECT/RORIA_RPG_DECISION_REGISTER.md` (`DEC-001`..`DEC-016`)  
> **Scope:** Package configuration, TypeScript build pipeline, ESLint, data generator, manifests, and documentation.

---

## Baseline Tooling Check

Ran `python mcporting/.agents/skills/minewright-checks/scripts/mw_check.py mcporting/bedrock_addon`:
- `json`: `pass` (38 files)
- `manifest`: `pass` (`behavior_pack`, `resource_pack`)
- `identifiers`: `pass` (`roria_rpg`, 5 entities)
- `components`: `pass`
- `typescript`: `skip` (`node_modules missing`)
- `lint`: `skip` (`node_modules missing`)
- `test`: `skip` (`node_modules missing`)
- `mct`: `skip` (opt-in)

Environment: Node.js `v26.11.1`, npm `11.20.0`, Windows (`win32`).

---

## Findings Inventory

| Finding ID | File Path | Problem | Impact | Severity | Proposed Fix | Validation Method |
|---|---|---|---|---|---|---|
| **AUD-001** | `mcporting/bedrock_addon/package.json` | `node_modules` is not installed and no lockfile (`package-lock.json`) exists. | `tsc`, `eslint`, `esbuild`, and `mw_check.py` TS/lint/test checks cannot run. | **Critical** | Run `npm install` after fixing `package.json` dependencies and commit `package-lock.json` if appropriate (or verify clean install). | `npm ci` / `npm install` + `mw_check.py` |
| **AUD-002** | `mcporting/bedrock_addon/package.json`, `eslint.config.mjs` | `eslint.config.mjs` imports `globals` (`import globals from "globals"`), but `globals` is missing from `devDependencies`. | `npm run lint` fails with `ERR_MODULE_NOT_FOUND: Cannot find package 'globals'`. | **High** | Add `"globals"` to `devDependencies` in `package.json`. | `npm run lint` exits `0` |
| **AUD-003** | `mcporting/bedrock_addon/package.json` | `scripts.lint` uses `"eslint src --ext .ts"`. ESLint 9 flat config rejects `--ext`. | `npm run lint` fails with `Invalid option '--ext'`. | **High** | Change `scripts.lint` to `"eslint src"`. | `npm run lint` exits `0` |
| **AUD-004** | `mcporting/bedrock_addon/package.json` | `scripts.generate-data` points to `node scripts/generate-data.js`, which does not exist (`scripts/generate-data.ts` exists). | `npm run generate-data` fails with `MODULE_NOT_FOUND`. | **High** | Point `scripts.generate-data` to `node scripts/generate-data.ts` (supported natively in Node `v26.11.1` type-stripping). | `npm run generate-data` exits `0` |
| **AUD-005** | `mcporting/bedrock_addon/package.json` | `scripts.clean` uses POSIX `rm -rf dist && rm -f behavior_pack/scripts/*.js`. | Fails on Windows PowerShell/CMD (`'rm' is not recognized`). | **High** | Replace with cross-platform Node script (`node -e` using `fs.rmSync`). | `npm run clean` exits `0` on Windows |
| **AUD-006** | `mcporting/bedrock_addon/package.json` | Missing `typecheck` and `validate` scripts; `postbuild` silently runs `npm run lint`. | No standard standalone typecheck or full validation entrypoint. | **Medium** | Add `typecheck` (`tsc --noEmit`) and `validate` scripts; remove implicit `postbuild` hook or keep build focused. | `npm run typecheck` and `npm run validate` exit `0` |
| **AUD-007** | `mcporting/bedrock_addon/src/`, `package.json`, `scripts/copy-scripts.js` | `src/main.ts` does not exist. `npm run build` runs `tsc` on `src/config.ts` only and copies `dist/config.js` to `behavior_pack/scripts/config.js`, leaving `behavior_pack/scripts/main.js` as a hardcoded 7-line Milestone 0 stub. | Build pipeline does not produce `behavior_pack/scripts/main.js` from TypeScript source; `src/config.ts` is dead code at runtime. | **Critical** | Create `src/main.ts` preserving `/scriptevent roria_rpg:selftest` and importing `DEFAULT_CONFIG`; bundle `src/main.ts` with `esbuild` (externalizing `@minecraft/server` and `@minecraft/server-ui`) to `dist/main.js` and copy to `behavior_pack/scripts/main.js`. | `npm run build` produces `behavior_pack/scripts/main.js` containing `roria_rpg:selftest` and config |
| **AUD-008** | `mcporting/bedrock_addon/scripts/copy-scripts.js` | Only reads top-level `readdirSync(srcDir).filter(f => f.endsWith(".js"))`. Does not recurse into nested directories, and does not filter out test files if present. | Nested compiled modules would be silently dropped if non-bundled build is used. | **Medium** | Update `copy-scripts.js` to recursively copy `.js` files preserving directory structure, excluding `*.test.js` and `*.map`, or copy only the production bundle cleanly. | Unit/build check verifies nested path preservation & no `.map`/test files |
| **AUD-009** | `mcporting/bedrock_addon/scripts/generate-data.ts` | Uses CommonJS `__dirname` inside an ESM package (`"type": "module"`), and is a stub writing empty `[]` arrays to `src/data/*.json`. | Throws `ReferenceError: __dirname is not defined` in ESM; would overwrite `src/data/*.json` with empty arrays. | **Critical** | Rewrite `generate-data.ts` using `import.meta.url`, reading `D:\POKEMON_BEDROCK_PROJECT\BLOCK_01_POKEMON\DATABASE\` (`species.json`, `pokemon.json`, `forms.json`, `evolution.json`) + `resource_pack/textures/item_texture.json`, normalizing Gen 1–2 (251 species), validating Dex IDs/duplicates/missing fields, and writing `src/data/*.json` + validation report. | `npm run generate-data` produces 251 species and passes data integrity tests |
| **AUD-010** | `mcporting/bedrock_addon/test/` | No `test/` directory or unit test files exist, despite `package.json` having `"test": "node --test"` and `ONE-PAGER.md` citing `node --test test/*.test.ts`. | `npm test` runs 0 tests. | **High** | Create `test/` with TypeScript unit tests (`node --test test/*.test.ts`) covering data generator, Dex ID integrity, duplicate/missing detection, config defaults, testMode timer scaling, manifest validation, and build output. | `npm test` executes and passes all unit tests |
| **AUD-011** | `mcporting/bedrock_addon/docs/ONE-PAGER.md` | States `Gen 1–7 creature database (950 entries / 802 species)` and `31 Capture Balls`, and describes planned BattleEngine/systems without distinguishing PLANNED vs IMPLEMENTED. | Contradicts `DEC-013` (Gen 1–2 / 251 species) and `DEC-015` (34 Capture Balls). | **Medium** | Update `ONE-PAGER.md` to 251 species (Gen 1–2), 34 Capture Balls (16 Standard + 18 Type), and explicit status labels. | Documentation inspection |
| **AUD-012** | `mcporting/bedrock_addon/docs/ASSET_MANIFEST_PLAN.md` | States `31` Capture Balls and contains stale `file:///d:/Code/UjiCoba/mcporting/...` link. | Contradicts `DEC-015` (34 Capture Balls) and uses machine-specific stale path. | **Medium** | Update ball count to `34` (16 Standard + 18 Type) and fix relative link to `../../REVERSE_ENGINEERING/09_ASSETS/ASSET_INVENTORY.md`. | Documentation inspection |
| **AUD-013** | `PROJECT/RORIA_RPG_DEVELOPMENT_STATUS.md` | Outdated (`2026-12-16`): claims `package.json`, `tsconfig.json`, `eslint.config.mjs`, `src/data/`, `test/` do not exist, claims `generate_tier1_assets.py` has stale path, and lists micro-expressions as pending. | Contradicts current repo state and `DEC-012`..`DEC-016`. | **Medium** | Synchronize `PROJECT/RORIA_RPG_DEVELOPMENT_STATUS.md` with canonical status terminology (`PLANNED`, `IN PROGRESS`, `IMPLEMENTED`, `STATICALLY VALIDATED`, `RUNTIME VERIFIED`, `OWNER APPROVED`). | Documentation inspection |
