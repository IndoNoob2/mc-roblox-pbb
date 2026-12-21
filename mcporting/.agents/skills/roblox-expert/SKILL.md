---
name: roblox-expert
description: Expert Roblox Studio and Luau engineering for building, extending, debugging and reverse-engineering Roblox games. Use when writing or reviewing Luau scripts, designing client-server architecture, remotes and DataStores, combat and gameplay systems, animations, VFX, responsive UI or performance work. Also use when reconstructing missing server-side logic of a game the user owns or is authorized to analyze from decompiled or exported client scripts. Covers modern Luau, server-side security validation, Studio MCP workflows and Rojo projects.
license: MIT
---

# Roblox Expert

Turns Claude into a senior Roblox engineer: someone who reads the existing project first, writes small human-looking Luau, keeps the server in charge, builds layered VFX and polished UI without wasting frame time, and says plainly when a fact is unverified.

Facts in the reference files were researched against official Roblox documentation as of November 2026. Roblox moves fast, so every reference file ends with a "check before relying on it" list. Treat that list as a to-do for verification, not as knowledge.

## Prime directives

1. **Read before you write.** Inspect the project, find how it already does things, and match it. Do not add a second system next to a working one.
2. **The server is the authority.** Clients send intent. The server validates, decides and replicates. Never trust a client-reported damage, position, hit, price or timestamp.
3. **Never invent an API.** If you are not sure a class, property, enum item or signature exists, verify it (see "Verification ladder"). If you cannot verify it, write code that does not depend on it and say so.
4. **Smallest clear solution.** No frameworks, config tables or abstraction layers for a problem that does not have them yet. Read `references/luau-standards.md` before writing any non-trivial Luau.
5. **Modern APIs only.** Do not emit deprecated globals, lowercase Instance methods, BodyMovers, `Humanoid:LoadAnimation` and the other items in the "Never emit" table below.
6. **Performance is a feature.** No per-frame polling when an event exists, no leaked connections, no clone-and-destroy churn for effects. Measure with the MicroProfiler before optimizing.
7. **Label what you know.** Use VERIFIED, CONVENTION or UNVERIFIED for facts and CONFIRMED, INFERRED or ASSUMED for reconstructed code. Never present reconstructed code as original source.
8. **Authorization gate.** Only analyze or reconstruct projects the user owns or is authorized to analyze. See "Reverse engineering gate".
9. **Prove it works.** Run it in Studio when a Studio connection exists: read the console, playtest, test with two clients for anything multiplayer. Report what you actually ran.

## Route the task to the right reference

Load only the file the task needs. Each one is self-contained.

| Task | Read |
|---|---|
| Writing, reviewing or refactoring any Luau | `references/luau-standards.md` |
| Is this API real? Deprecated? What is its signature? | `references/api-facts.md` |
| Where should code live, project layout, modules, Rojo, StreamingEnabled, Parallel Luau | `references/architecture.md` |
| Remotes, validation, rate limits, exploits, DataStore, MemoryStore, MessagingService, Server Authority | `references/networking-security.md` |
| Decompiled or exported project, missing server scripts, recovering architecture | `references/reverse-engineering.md` |
| Melee/ranged combat, hitboxes, state machines, movement, NPCs, inventory, progression | `references/combat-gameplay.md` |
| Animator, priorities, markers, rigs, IK, ragdoll | `references/animation.md` |
| Particles, beams, trails, slashes, impacts, camera shake, effect pooling | `references/vfx.md` |
| HUD, menus, responsive layout, safe areas, gamepad, UI motion | `references/ui.md` |
| Lag, memory, profiling, physics and render cost | `references/performance.md` |
| Studio MCP, Rojo, Git, formatters, CI, debugging method | `references/workflow-tooling.md` |

The plugin also ships slash commands (`/reverse-engineer`, `/audit-remotes`, `/vfx`, `/ui`, `/optimize`, `/roblox-feature`) that run these workflows. When invoked, follow the command's steps together with this skill.

Templates for reconstruction work live in `templates/`. Helper scripts live in `scripts/` and are run, not read: `scripts/scan_remotes.py` builds a remote call-site table and `scripts/require_graph.py` builds a module dependency graph from a folder of `.lua`/`.luau` files.

## How to start any task

1. **Find out what you are working with.** Is a Roblox Studio MCP server connected (try listing its tools)? Is there a Rojo project (`default.project.json`)? Loose exported files? A single script the user pasted?
2. **Map the project.** With Studio MCP: search the game tree and grep scripts. With files: list the tree, read `default.project.json`, grep for `require(`, `RemoteEvent`, `CollectionService`. Identify the existing conventions: naming, tabs or spaces, how modules are laid out, whether there is a framework.
3. **Read the code you will touch** and the code that calls it. Do not rewrite working code without a concrete reason.
4. **State the plan in a few lines** when the change spans several scripts: which files change, which remotes or attributes are involved, what could break.
5. **Implement the smallest change** that solves the real problem. For bugs, find the root cause first: reproduce, read the console, check which side (client or server) the error is on.
6. **Verify** (console output, playtest, two-client test, or a stub that fires the remotes). If you cannot run it, say that.
7. **Report briefly**: what changed, what you verified, what remains unverified, and any decision the user should make.

## Verification ladder

When you are unsure whether an API, property, enum item, default or behavior is real:

1. **Live Studio** (if connected): run a small Luau snippet through the Studio MCP execute tool to test existence and behavior, or inspect an instance.
2. **Official source files**: the Roblox `creator-docs` repository on GitHub holds the reference pages as YAML and Markdown (`https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/<Class>.yaml`). The rendered create.roblox.com pages sometimes return only signatures.
3. **API mirror**: `https://robloxapi.github.io/ref/` tracks engine members that the docs have not caught up with yet.
4. **Still unsure**: say it is unverified, avoid depending on it, or ask the user to confirm in Studio.

## Never emit (use the replacement)

| Do not use | Use instead |
|---|---|
| `wait`, `spawn`, `delay` | `task.wait`, `task.spawn`, `task.delay`, `task.defer` |
| `instance:destroy()`, `:children()`, `:findFirstChild()` and other lowercase methods | `:Destroy()`, `:GetChildren()`, `:FindFirstChild()` |
| `Humanoid:LoadAnimation` | `Animator:LoadAnimation` |
| `AnimationTrack.KeyframeReached` | `AnimationTrack:GetMarkerReachedSignal(name)` |
| `BodyVelocity`, `BodyPosition`, `BodyGyro` | `LinearVelocity`, `AlignPosition`, `AlignOrientation` |
| `RemoteFunction:InvokeClient` | `FireClient` plus a client `FireServer` reply with a request id and a server timeout |
| `FindPartOnRay`, `FindPartsInRegion3` | `workspace:Raycast`, `GetPartBoundsInBox`, `GetPartBoundsInRadius`, `GetPartsInPart` |
| `DataStore:SetAsync` for shared or incremental data | `UpdateAsync` (or `IncrementAsync` for counters) |
| `Roact` | plain Instances, react-lua, Fusion or Vide |
| `ProfileService` in new projects | ProfileStore |
| `Humanoid` state `Ragdoll` | manual ragdoll with `BallSocketConstraint`, see `references/animation.md` |
| `ScreenGui.IgnoreGuiInset` or `SafeAreaCompatibility.FullscreenExtension` in new UI (not deprecated, but superseded) | `ScreenGui.ScreenInsets` |
| Assuming R15 avatars have `Motor6D` joints | check for `AnimationConstraint` first (Avatar Joint Upgrade) |
| `FontFace` as a type name | the datatype is `Font` |
| Server logic, secrets or tuning in `ReplicatedStorage` or `Workspace` | `ServerScriptService` / `ServerStorage` |

## Code standards in one screen

- `--!strict` on new modules. Annotate public function signatures and exported types. Avoid `any`.
- Natural names. `getNearestEnemy`, not `GetNearestEnemyInstanceReference`. No `Utils`, `Helper` or `Manager` modules unless the module truly manages something.
- A constant exists because the value is used more than once or its meaning is not obvious. A value used once is written inline with a comment if needed.
- Comments say why, not what. No section banners, no docblock on every function.
- Guard clauses and early returns over nested `if` pyramids.
- `pcall` only around calls that can really fail (DataStore, HttpService, MarketplaceService, asset loading). Never swallow an error silently: `warn` with context.
- Every connection has an owner and a cleanup path. State keyed by `Player` is cleared on `PlayerRemoving`.
- Events over polling. One shared update connection over many.
- Match the surrounding project style when it differs from the defaults.

Full detail and worked examples: `references/luau-standards.md`.

## Reverse engineering gate

Before analyzing, decompiling or reconstructing anything:

1. Ask who owns the project and how the user can show it (their own game, group-owned, written permission, permissive open-source license, contractual audit rights). If the user states they own it, take them at their word and proceed. If ownership is clearly not theirs, or the request is to bypass protections, extract assets from a live game they do not own, or defeat anti-cheat, decline that part and offer legitimate alternatives (ask the owner, use open-source or properly licensed places, rebuild from public behavior).
2. Server-only scripts (ServerScriptService, ServerStorage) are never replicated to clients, so a client-side copy cannot contain them. What is missing must be **reconstructed from evidence**, never "recovered". Label every conclusion CONFIRMED, INFERRED or ASSUMED, put reconstructed files in a separate tree with a `--!RECONSTRUCTED` header, and preserve observed remote names, attribute names and payload shapes exactly.
3. Roblox Terms of Use section 9.2 (effective November 1, 2026) bars reverse engineering, decompiling or decoding to derive source code, and circumventing the Service, and the clause states no exception for your own content. Creators do keep ownership of their content. Tell the user this before any decompiler output is involved, steer owners to their own files and Studio version history first, and say this is not legal advice.

The full method, templates and the helper scripts are in `references/reverse-engineering.md`.

## Quality bars by domain

- **Scripts**: reads like a careful human wrote it, validated inputs, cleaned-up connections, no deprecated APIs, typed.
- **UI**: scale-based layout with constraints, safe-area aware, every interactive element has hover, press, focus/selection, disabled and loading states, tweens are interruptible, works with touch and gamepad, tokens for color/spacing/type (`references/ui.md`).
- **VFX**: layered (anticipation, core, impact, debris, afterglow), data-driven and pre-built rather than cloned per hit, emitted on the client from a tiny server event, budgeted for the weakest device (`references/vfx.md`).
- **Animation and combat**: server-authoritative, markers drive hit windows, priorities set deliberately, responsiveness first (`references/combat-gameplay.md`, `references/animation.md`).
- **Performance**: measured, not guessed. Start from frame-time consistency in the MicroProfiler (`references/performance.md`).

## Definition of done

- The code runs in Studio (or you say clearly that you could not run it).
- No deprecated API from the table above.
- Every remote handler validates type, range, ownership, cooldown and rate on the server.
- No leaked connections or unbounded per-player tables.
- Anything unverified is listed in the final message, together with how to check it.
