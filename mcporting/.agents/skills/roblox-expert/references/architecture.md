# Architecture and project organization

Where a script lives decides who can read it and who runs it. Read this when laying out a project, choosing where code goes, or deciding whether a framework is warranted.

## Contents

- Containers and replication
- RunContext
- Default layout
- Rojo and Script Sync
- Modules and dependencies
- Choosing structure
- StreamingEnabled
- Parallel Luau
- Component binding with tags
- UNVERIFIED

## Containers and replication (VERIFIED)

| Container | Replicated to clients | Notes |
|---|---|---|
| `ServerScriptService` | Never | Server Scripts. Put logic, tuning and secrets here. |
| `ServerStorage` | Not at join | Scripts do not run here. Server ModuleScripts can live here. |
| `ReplicatedStorage` | Yes | Shared ModuleScripts, assets and remotes. Anything here is readable by an exploiter. |
| `ReplicatedFirst` | Yes, first | Loading screen only. Keep it tiny. |
| `StarterPlayerScripts`, `StarterCharacterScripts`, `StarterGui`, `StarterPack` | Copied to each player | Client scripts and UI. |
| `Workspace` | Yes (subject to streaming) | Do not store server-only logic here. |

Rule: if a client could be harmed by reading a value, it does not belong in a replicated container. Reward tables, price tables, anti-cheat thresholds, webhook URLs and hidden formulas go in `ServerScriptService` or `ServerStorage`. Exploiters can decompile any replicated LocalScript or ModuleScript even if it never runs.

## RunContext (VERIFIED)

- **Legacy** is the default for new Scripts. Runs only in server containers (`ServerScriptService`, `Workspace`).
- **Server** runs in `ServerScriptService`, and also in `ReplicatedStorage` (the docs advise against it).
- **Client** runs in `ReplicatedStorage`, `StarterCharacterScripts`, `StarterPlayerScripts`.
- `LocalScript` does not run in `ReplicatedStorage`.
- ModuleScripts have no run context. They run only when required, on whichever side requires them.

CONVENTION: set RunContext explicitly (Server or Client) on new Scripts rather than relying on Legacy. A Server-context Script placed in `ReplicatedStorage` is still replicated, so its source is readable by clients. Put server scripts in `ServerScriptService`.

## Default layout

When there is no existing structure to follow, this is a reasonable default. Adjust to what the project already does.

```
ServerScriptService/
	Main.server.luau            -- requires and starts services
	Services/
		Combat.luau
		Data.luau
ServerStorage/
	Assets/                     -- server-only templates
ReplicatedStorage/
	Remotes/                    -- RemoteEvents grouped by system
	Shared/                     -- types, constants the client needs, pure functions
	Effects/                    -- VFX templates cloned by the client
StarterPlayer/
	StarterPlayerScripts/
		Main.client.luau
		Controllers/
			CombatController.luau
			CameraController.luau
StarterGui/
```

Keep tuning the client must not see on the server. Keep UI-visible numbers (a cooldown duration for a button) in `Shared`, and have the server enforce its own copy.

## Rojo and Script Sync

Studio's built-in Script Sync (VERIFIED, docs page `scripting/sync`):

- `name.luau` is a ModuleScript, `name.server.luau` a Script with RunContext Server, `name.client.luau` a Script with RunContext Client, `name.local.luau` a LocalScript. A directory becomes a Folder.
- Only Script, LocalScript, ModuleScript and Folder sync. Attributes and tags are not handled.
- Limits: 10,000 scripts per synced top-level instance, 128 top-level instances.
- For whole-project version control the docs recommend third-party tools such as Rojo.

Rojo v7 (VERIFIED, rojo.space docs and changelog):

- Directories become Folders. `*.server.lua` becomes a Script, `*.client.lua` a LocalScript, plain `*.lua` a ModuleScript. `init.lua`, `init.server.lua`, `init.client.lua` turn the parent directory into that script.
- `.luau` extensions are supported since 7.2.0.
- `*.model.json`, `*.meta.json`, `default.project.json`, `*.json`/`*.toml` (ModuleScript returning a table), `*.csv` (LocalizationTable), `*.txt` (StringValue).
- `emitLegacyScripts` defaults to true: `.server` is a Script with RunContext Legacy and `.client` a LocalScript. When false they become Scripts with RunContext Server and Client. So the same `.client.luau` suffix means different instances in Rojo's default and in Script Sync. Check the project's `default.project.json`.
- Some properties cannot live-sync (Terrain and CSG binary data, `MeshPart.MeshId`, `HttpService.HttpEnabled`). Use `rojo build` and open the place.
- `rojo syncback` exists as of 7.7.x for pulling a place file into a project tree. See `reverse-engineering.md`.
- Studio MCP script edits and Rojo live sync may fight over the same script. Pick one writer per script. UNVERIFIED how they coexist, so test on a scratch place first.

## Modules and dependencies

- One responsibility per module. If two modules always change together, merge them.
- No circular requires. If A needs B and B needs A, extract the shared part into C, or pass a callback.
- Requires at the top of the file. Do not `require` inside hot paths (the result is cached after the first call, but it hides dependencies).
- A module with one instance is a module with local state. Do not wrap it in a class.
- Expose a small surface. Internal helpers stay `local`.
- Share types through `export type` in a `Shared` module. Type aliases must be exported to be used from another module.

Startup order: a single `Main` script requires services in dependency order and calls their start functions. Avoid scripts that wait on each other with `WaitForChild` polling loops.

## Choosing structure

Pick by evidence and size, not by taste.

| Situation | Use |
|---|---|
| Small game, a handful of systems | One module per system, one `Main` script. No framework. |
| Many cross-talking systems | Services and controllers split, explicit startup order, typed interfaces |
| Thousands of homogeneous entities | An ECS (Matter or JECS) may pay off. Measure first. |
| Large UI with shared state | react-lua, Fusion or Vide, only if the team knows it. Plain Instances for HUDs under roughly 10 screens. |
| Heavy DataModel-free computation | Parallel Luau (below) |

Facts about community frameworks (VERIFIED from their repositories): Knit is archived (2024-07-31) and auto-creates a RemoteFunction per method on a service's `Client` table. Matter is an MIT ECS. JECS is an MIT archetype ECS (its 800k-entities figure is the maintainers' own claim). Janitor provides cleanup objects. Never assume a project uses one of these without seeing it in the tree.

When the project already uses a framework, follow it. Do not add a second one.

## StreamingEnabled (VERIFIED, docs page `workspace/streaming`)

- Property on `Workspace`. Default on for new places. Not settable from script.
- `StreamingMinRadius` default 64, `StreamingTargetRadius` default 1024 (must exceed the min radius), `StreamOutBehavior` default LowMemory (docs recommend Opportunistic), `ModelStreamingBehavior` default Legacy (docs recommend Improved), `StreamingIntegrityMode` recommended `PauseOutsideLoadedArea`.
- `Model.ModelStreamingMode`: Nonatomic (default), Atomic, Persistent, PersistentPerPlayer.
- Server scripts see the full world. The burden falls on LocalScripts: parts may not exist yet.
- Client code rules: `WaitForChild(name, timeout)` and handle nil. For Atomic models wait on the model, not on its descendants. For Persistent models wait for `Workspace.PersistentLoaded`. Client effects parented to a streamed-out part will not render, and the part's references go stale.
- `Player.ReplicationFocus` defaults to the character's PrimaryPart. Each extra focus costs server work and client memory.
- Streaming is the highest-impact option for client memory and load times. Reduce `Persistent` models.
- Debug view: Shift+F3 in a live client, Shift+Ctrl+F3 in a Studio playtest.

## Parallel Luau (VERIFIED, docs page `scripting/multithreading`)

- Actors are isolated execution units. Scripts under one Actor run serially. A script belongs to its nearest ancestor Actor. Do not nest Actors.
- `task.desynchronize()` starts a parallel phase, `task.synchronize()` ends it. `require()` cannot be called in a parallel phase. `RBXScriptSignal:ConnectParallel(fn)` runs the callback in parallel.
- Thread safety levels on members: Unsafe, Read Parallel, Local Safe, Safe. Unlisted members default to Unsafe.
- `SharedTable` shares data across actors without copying. `Actor:SendMessage(topic, ...)` and `Actor:BindToMessage(topic, fn)` (or `BindToMessageParallel`) pass data. `script:GetActor()` gets the actor.
- Use it for DataModel-free heavy work (pathfinding batches, procedural generation, simulation). Do not use it for ordinary game logic. The queries `GetPartBoundsInBox`, `GetPartBoundsInRadius`, `GetPartsInPart`, `Raycast`, `Blockcast`, `Spherecast` are tagged Write Parallel in the reference.

## Component binding with tags (VERIFIED pattern)

CollectionService tags plus `GetInstanceAddedSignal` bind behavior to instances without hard-coded paths. See the `bind` helper in `api-facts.md`. Clean up per-instance state in `GetInstanceRemovedSignal` or `AncestryChanged`.

## UNVERIFIED: check before relying on it

- How Rojo and Studio Script Sync coexist, and whether MCP edits conflict with Rojo sync.
- `SharedTableRegistry` details, exact `WaitForChild` infinite-yield warning behavior.
- Conventions used by professional studios. Only project READMEs were found, not a primary source.
