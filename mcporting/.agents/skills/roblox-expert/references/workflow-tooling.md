# Workflow and tooling

Studio MCP for live work, Rojo and Git for files, Open Cloud for CI. Read this when setting up a toolchain, connecting to Studio, debugging, or planning verification.

Versions below are "as of November 2026, verify current". The official external-tools page says third-party tools "are not maintained by Roblox and can change or stop working at any time".

## Contents

- Choosing a workflow
- Studio MCP
- Script Sync
- Rojo
- Toolchain: Rokit, StyLua, luau-lsp, Selene, package managers
- Testing
- Open Cloud and CI
- Debugging method
- Git hygiene
- UNVERIFIED

## Choosing a workflow

| Situation | Default |
|---|---|
| Studio is open and a Studio MCP server is connected | Work live: read, edit, run, playtest through the MCP tools |
| The project is a Rojo project (`default.project.json`) | Edit files on disk, let Rojo sync, use Studio for playtest |
| Loose exported files only | Read and reason on files. Offer a Rojo project if the user wants to keep working |
| A single pasted script | Answer in the reply. Do not build a project around it |

Do not mix two writers on the same script (MCP edits and Rojo sync). Pick one. Whether they conflict is UNVERIFIED, so test on a scratch place.

## Studio MCP (VERIFIED, docs page `studio/mcp`)

Roblox Studio ships a built-in MCP server. It needs the latest Studio and an MCP client such as Claude Code.

Setup: Studio > Assistant > "..." > Manage MCP Servers > enable "Enable Studio as MCP server". Assistant Settings > MCP Servers > Quick connect > Claude Code. Restart Claude Code. A green indicator shows the connection. Manual command: macOS `/Applications/RobloxStudio.app/Contents/MacOS/StudioMCP`, Windows `cmd.exe /c %LOCALAPPDATA%\Roblox\mcp.bat`.

Tool categories: read, edit and search scripts; generate meshes, materials and procedural models; search and insert assets; upload images; explore and inspect the hierarchy; launch subagents; run Luau in Edit, Client or Server contexts; check Studio state, start and stop play, read the console, capture the viewport; move the character and simulate keyboard and mouse; fetch allowed Roblox docs; list connected Studio instances.

Typical tool names (the server name and tool names vary by configuration, so list the tools first): `execute_luau`, `script_read`, `script_grep`, `script_search`, `multi_edit`, `search_game_tree`, `inspect_instance`, `start_stop_play`, `get_console_output`, `screen_capture`, `insert_asset`, `list_roblox_studios`.

Use it to:

1. Map the game tree and grep scripts before changing anything.
2. Read the code you will touch.
3. Check an API exists with a small `execute_luau` snippet.
4. Edit, then read the console for errors.
5. Playtest, and for multiplayer features run with more than one client.
6. Take a screenshot of UI and VFX work and look at it.

Do not pre-approve write tools such as `execute_luau` in a skill's `allowed-tools`. That would weaken the user's permission prompts. This skill does not.

When no Studio connection exists, say so, work from files, and mark everything that you could not run as untested.

## Script Sync (VERIFIED)

Built into Studio: right-click a folder in Explorer > "Sync to...", or a script > "Open in External Editor". File mapping is in `architecture.md`. Limits: 10,000 scripts per synced instance, 128 top-level instances, only Script, LocalScript, ModuleScript and Folder sync, attributes and tags are not handled (data-loss risk). Conflict dialog offers Keep Studio or Keep Disk. No external debugger. For whole-project version control the docs recommend third-party tools such as Rojo.

## Rojo (VERIFIED, repository and docs)

- 7.7.0 added `syncback` and `syncbackRules`, `.jsonc` support, gitignore-style negation in `globIgnorePaths`, `serveAllowedHosts`, a websocket plus MessagePack `serve`, and Host/Origin validation. 7.7.1 fixed Windows `\\?\` paths and blocked `api.github.com` requests. Comments and trailing commas in JSON arrived in 7.6.1. `$schema` in 7.5.0.
- Plugin install: `rojo plugin install`, the attached `Rojo.rbxm`, or the plugin marketplace.
- Common commands: `rojo serve`, `rojo build -o game.rbxl`, `rojo sourcemap --watch default.project.json --output sourcemap.json`, `rojo syncback <project> --input <place>`.
- Mapping rules and caveats are in `architecture.md`.

## Toolchain

Default stack (CONVENTION, based on what the official third-party-tools page lists):

- **Rokit**: toolchain manager (drop-in compatible with Foreman and Aftman manifests, MIT). Install on macOS and Linux with `curl -sSf https://raw.githubusercontent.com/rojo-rbx/rokit/main/scripts/install.sh | bash`. On Windows: `Invoke-RestMethod https://raw.githubusercontent.com/rojo-rbx/rokit/main/scripts/install.ps1 | Invoke-Expression`. Or `cargo install rokit --locked` then `rokit self-install`.
- **StyLua**: formatter. Latest seen 2.5.2 (2026-05-16). 2.5.0 added `const` support. Honor an existing `stylua.toml`.
- **luau-lsp**: language server and CLI. `luau-lsp analyze` with a `sourcemap.json` from Rojo type-checks a project. Latest seen 1.69.0 (2026-07-14).
- **Selene**: linter. Latest seen 0.32.0 (2026-10-01). No archive notice. Whether to use Selene or luau-lsp analysis (or both) is a per-project choice.
- **Wally** (`wally.toml`, v0.3.2 stable, 0.4.0 alpha exists) and **pesde** (v0.7.4) are community package managers. Use whichever the project already uses. Do not add one to a project that has neither unless asked.
- **Lune**: standalone Luau runtime for scripts and pure-logic tests. Has a limited Roblox library for reading place files.

If any of these is not installed, say what is missing. Do not install global tools without asking.

## Testing

- **Jest Lua** (`jsdotlua/jest-lua`, fork of Roblox's jest-roblox): runs only inside Roblox. A Wally example uses `jsdotlua/jest-globals`. `Roblox/testez` is archived (last release 2022), so use Jest Lua in new projects and follow what the project already uses otherwise.
- Pure-logic modules (cooldowns, state machines, math) can be tested outside Roblox with Lune if they do not touch the DataModel.
- For remote handlers and gameplay, use a stub client that fires valid, boundary and malicious payloads, and multi-client Studio tests.
- Run the playtest and read the console. "It compiles" is not verification.

## Open Cloud and CI (VERIFIED, docs `cloud/reference/features/luau-execution`)

The Luau Execution API (stable) runs Luau headlessly with DataModel access and can `SavePlaceAsync`. Endpoint family: `/cloud/v2/universes/{universe_id}/places/{place_id}/luau-execution-session-tasks`. Up to 5 minutes per task, 10 concurrent tasks per place, API key auth. Reference CI/CD repo: `Roblox/place-ci-cd-demo`.

CI shape (CONVENTION): `rokit install`, `stylua --check`, `rojo sourcemap`, `luau-lsp analyze`, `selene`, `rojo build`, then run tests through Luau Execution. Keep API keys in CI secrets, never in the repo.

Open Cloud DataStore endpoints, place publishing endpoints, Team Create and version history restore are UNVERIFIED.

## Debugging method

1. **Reproduce.** Which side (client or server)? Which input?
2. **Read the actual error**: the console, the stack trace, the script and line. In Studio use `get_console_output`.
3. **Isolate.** Smallest case. Remove variables.
4. **Form a hypothesis from evidence**, then test it with a print, a breakpoint or an `execute_luau` probe. Do not change code at random.
5. **Fix the root cause**, not the symptom. A `pcall` that hides an error is not a fix.
6. **Verify** the original reproduction, and check nearby behavior you might have affected.
7. **Report**: cause, fix, how you verified, anything still unverified.

Common Roblox causes: a script in the wrong container or with the wrong RunContext, a `WaitForChild` on a streamed-out instance, a remote fired before its handler connected, a client-only value read on the server, an attribute set on the wrong side, an unreplicated change, a deprecated API behaving differently, leaked connections, a race between `PlayerAdded` and a script that connected late (handle players already in the game).

## Git hygiene

- Commit small and coherent. Do not commit place files with generated or secret content. Add `*.rbxl.lock`, `sourcemap.json`, `Packages/` or similar to `.gitignore` when appropriate.
- Rename-only commits when cleaning decompiled code. Never rewrite reconstructed files without updating the ledger.
- Do not commit API keys, cookies or webhook URLs.

## UNVERIFIED: check before relying on it

- run-in-roblox status. Rojo's newest release beyond 7.7.1. Syncback docs. Wally maintenance level. Fusion versions beyond 0.3. react-lua package names for Wally or pesde.
- Open Cloud DataStore and place publishing endpoints. Team Create. Version history restore. The Studio command bar.
- Whether luau-lsp's Studio-plugin sync matches its claims. Lune, Rokit and Aftman version and last-release dates.
- How Studio MCP script edits interact with Rojo live sync.
