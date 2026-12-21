# 01 — Pilot Baseline Audit (Stage 0)

Date: 2026-12-16
Status: Verified (Offline Read-Only Inspection)

## Status Classification
- Verified: Add-on inventory, manifests, fallback entity, approved asset manifest, source `.mcpack` SHA-256, pilot 4 source asset files, Git status, baseline `mw_check.py`.
- Skipped: `typescript`, `lint`, `mct`, `test` in `mw_check.py` (no `package.json`, `mct` opt-in).
- Owner-tested: None at Stage 0.

## Inspected Locations
- Target add-on: `D:\ATLAS\mcporting\bedrock_addon` (121 files at baseline)
- Approved pipeline: `D:\POKEMON_BEDROCK_PROJECT\BLOCK_01_POKEMON\APPROVED\STAGE_B_V005_APPROVAL.json`
- Approved runtime package: `D:\POKEMON_BEDROCK_PROJECT\BLOCK_01_POKEMON\RUNTIME_PACKAGE\resource_pack`
- Standalone archive: `D:\POKEMON_BEDROCK_PROJECT\BLOCK_01_POKEMON\CONVERTED_ASSETS\pokemon_block01_prototypes_rp.mcpack`

## Baseline Manifests & Architecture
- Behavior Pack UUID: `284b7151-0385-4865-9e69-e0fb53cdecef` | version `[1, 0, 0]` | `min_engine_version: [1, 26, 60]`
- Script dependencies: `@minecraft/server` `2.11.0`, `@minecraft/server-ui` `2.3.0` (stable only, zero beta APIs)
- Resource Pack UUID: `4527711e-2743-49dc-af46-a7cc1fd683c5` | version `[1, 0, 0]` | `min_engine_version: [1, 26, 60]`
- Existing fallback entity: `roria_rpg:creature` (BP + RP + geo + 2 animations + render controller + 36 type textures)
- Synced properties on fallback entity: `roria_rpg:type_index` (int 0..17, `client_sync: true`), `roria_rpg:is_shiny` (bool, default `false`, `client_sync: true`)

## Baseline `mw_check.py` Result
Command:
`python3 "D:/ATLAS/mcporting/.agents/skills/minewright-checks/scripts/mw_check.py" "D:/ATLAS/mcporting/bedrock_addon"`
Exit code: `0`
- PASS: `json` (14 files), `manifest` (2 packs), `identifiers` (namespace `roria_rpg`, entity `roria_rpg:creature`), `components`
- SKIP: `typescript` (no `package.json`), `lint` (no `package.json`), `mct` (opt-in), `test` (no `package.json`)
- FAIL: `0`

## Approved Source Verification
- `STAGE_B_V005_APPROVAL.json`: `status = APPROVED_BY_OWNER`, `version = V005`, 20 species, 20 shinies, 253 total animation clips across 20 files.
- `pokemon_block01_prototypes_rp.mcpack`: 8,803,587 bytes (8.40 MB), SHA-256 `816cd95c1178cb3faab751844f3612277cbea64bcdec8c5f52a0b0d9f8d43ed4` (matches approved prefix `816cd95c1178cb3f`).

## Git Status (Read-Only)
- `D:\ATLAS`: branch `master`; untracked `mcporting/`, `PROJECT/RORIA_RPG_*.md`, `SYSTEMS/DISCORD_MANAGER/`, `SYSTEMS/logs/`, `SYSTEMS/state/`.
- `D:\ATLAS\mcporting`: no nested `.git`.
- `D:\POKEMON_BEDROCK_PROJECT`: no nested `.git`.
