# Reverse engineering and server-side reconstruction

For projects the user owns or is authorized to analyze. Read this when given a decompiled place, exported scripts, or a client-side copy with the server logic missing.

## Contents

- Authorization gate
- The core fact: what a client copy can and cannot contain
- Evidence you can expect
- The method (8 steps)
- Labels: CONFIRMED, INFERRED, ASSUMED
- Writing the reconstruction
- Decompiler artifacts and cleanup
- Testing
- Templates and scripts
- UNVERIFIED

## Authorization gate

The method below is a synthesis built on documented behavior. It is not an industry standard.

Before analyzing anything:

1. Ask who owns the project and how it can be shown: the user is the creator or group owner, has written permission, the work is open source or permissively licensed and the license is respected, or a contract grants audit rights. If the user states they own it, take them at their word and proceed. Keep a note of the basis in `docs/`.
2. Decline, and offer alternatives, when ownership is clearly not theirs, or when asked to bypass protections, extract assets or code from a live game they do not own, or defeat anti-cheat. Alternatives: ask the owner, use an uncopylocked or open-source place under its license, or rebuild from public behavior.
3. Roblox Terms of Use (VERIFIED, effective November 1, 2026, https://en.help.roblox.com/hc/en-us/articles/115004647846). Section 9.2 says users will not "reverse engineer, disassemble, decompile, decode, adapt" or otherwise try to derive or access source code, and will not circumvent any part of the Service or gain unauthorized access. Section 4.3 has a similar bar for the APIs, except where the law prohibits that restriction. Section 5.4 bars reverse engineering to obtain personal information about users. Creators retain ownership of their content, but section 9.2 states no exception for it, so ownership does not settle the question. Say so plainly before working from decompiler output, prefer the owner's own files, and say this is not legal advice.
4. Suggest an owner's first recovery step: Studio version history and autosave. It may make reconstruction unnecessary.

## The core fact (VERIFIED, data model docs)

Scripts in `ServerScriptService` are never replicated to clients. `ServerStorage` holds objects only meant for the server and is not replicated at join. Therefore a copy obtained from a client cannot contain server script sources. What is missing is **reconstructed from evidence**. It is never "recovered".

If the user owns the project, the real server source may exist in their own place file, version history, or Rojo repository. Ask before reconstructing.

## Evidence you can expect

Inferred from the replication rules (CONVENTION):

- Remote instances and their names, paths and classes.
- ReplicatedStorage ModuleScripts: config, shared types, item and ability data, constants, network wrappers.
- LocalScript logic: every `FireServer`, `InvokeServer`, `OnClientEvent`, with argument shapes.
- UI trees and what they display, which hints at server state.
- Attributes and Value objects on replicated instances. CollectionService tags.
- Animation, Sound and KeyframeMarker ids.
- Runtime-only replicated state (leaderstats, server-created parts) visible in a live session.

Static files contain nothing about DataStore keys, product handlers, admin lists, anti-exploit logic or MemoryStore usage unless a replicated module mirrors them. Mark those ASSUMED.

Whether a client-obtained copy stores script `Source` or only bytecode is UNVERIFIED. Do not state it as fact. If the files you were given contain only bytecode or garbled output, say so and ask for the source the user holds.

## The method (8 steps)

1. **Freeze the evidence.** Make the input read-only, record a hash (`sha256sum`), work on copies. Never edit the original.
2. **Inventory every instance**: path, ClassName, attributes, tags, key properties, script size and RunContext, whether `Source` is present.
3. **Build the `require` graph.** Flag dynamic requires. Run `scripts/require_graph.py <dir>`.
4. **Build the remote table**: name, path, class, every call site with file:line, argument shapes, client preconditions, what the client does with replies, UnreliableRemoteEvent flagged. Run `scripts/scan_remotes.py <dir>`.
5. **List state sources**: attributes, Value objects, leaderstats, tags that the client reads.
6. **Derive server responsibilities** for each remote: what decision the server makes, what it replicates back, how the client reacts to rejection.
7. **Reuse shared ReplicatedStorage modules verbatim.** They are real code.
8. **Write the ledger and contract, then implement, then test.**

Suggested pipeline for a place file (synthesis): `rbxl`/`rbxlx` to an instance inventory (Lune or rbx-dom) to a Rojo syncback tree to `rojo sourcemap` to `luau-lsp analyze`. Prefer `rbxlx` (XML) for diffing. Treat syncback output as a lossy view and diff it against the direct inventory.

Tools (VERIFIED, repos and releases):

- `rojo syncback path/to/project --input path/to/file.rbxl` exists since 7.7.0. Only instances under a node already present in the project file are pulled. `syncbackRules` keys: `ignoreTrees`, `ignorePaths`, `ignoreProperties`, `syncCurrentCamera`, `syncUnscriptable`, `ignoreReferents`. Remote and Bindable instances and Actors sync back as JSON files.
- `rojo sourcemap --watch default.project.json --output sourcemap.json` then `luau-lsp analyze` for type checking.
- Lune: standalone Luau runtime with an optional Roblox library for reading place and model files. Remodel is archived.
- rbx-dom: `rbx_binary` reads and writes rbxm and rbxl, `rbx_xml` reads and writes rbxmx and rbxlx. Region3 and Region3int16 are unimplemented in both.
- Luau bytecode is not a durable storage format (`LBC_VERSION_MIN = 3`, `MAX = 14`, `TARGET = 13` in `Bytecode.h`).

## Labels

Every claim and every reconstructed file carries one:

- **CONFIRMED**: read directly in recovered code or file data (a remote name, a string key, a constant present verbatim).
- **INFERRED**: follows from client behavior. Write the reasoning and evidence id next to it. Example: a 0.5 s cooldown deduced from a UI timer.
- **ASSUMED**: no evidence. A design decision made to make the system work. Example: DataStore keys, product handlers, admin lists, anti-exploit logic, schema.

Never claim a framework (Knit, Matter, JECS) without evidence. Knit leaves predictable remote names (one RemoteFunction per `Client` method), so it is detectable.

## Writing the reconstruction

- Write the remote contract first (`templates/remote-contract.md`).
- Preserve observed remote names, attribute names and payload shapes **exactly**. Otherwise the original client breaks.
- Reconstructed code goes in a separate tree, for example `src/server_reconstructed/`.
- Every reconstructed file starts with:

```lua
--!RECONSTRUCTED: not original source. Evidence: E12, E15. Confidence: INFERRED. See docs/ledger.md
```

- Mark every guessed constant:

```lua
local DASH_COOLDOWN = 0.5 -- ASSUMED: client button disables for 0.5s (E31)
```

- Each handler validates types, ranges, player state, cooldown and rate (see `networking-security.md`), computes with the shared modules, and replies on the channel the client already listens to.
- Keep constants from client UI hints, and mark them.
- Persist data only where evidence implies it. Mark the schema ASSUMED.
- Combat state machines: an explicit transition table with a CONFIRMED/INFERRED/ASSUMED column.
- Add logging so mismatches between client expectations and the reconstruction are visible.
- The goal is to restore functionality and architecture as faithfully as the evidence allows, not to invent a new system.

## Decompiler artifacts and cleanup

Typical of decompiled output (UNVERIFIED for Luau specifically): lost or synthetic local names, folded constants, inlined small functions, restructured control flow, no comments, no type annotations.

Cleanup rules:

- Keep the raw file untouched next to the cleaned one.
- Rename one name at a time, in rename-only commits.
- Run `luau-lsp analyze` after each batch.
- Keep a mapping from generated to chosen names, with the evidence for each.
- Cross-check behavior at runtime in the user's own game.
- Do not present cleaned-up code as the original author's code.

## Testing

- A stub client script that fires each remote with valid, boundary and malicious payloads (wrong types, NaN, `math.huge`, oversized strings, missing instances). Assert the server rejects the bad ones and replies correctly to the good ones.
- Studio multi-client tests for flows that involve two players.
- Lune for pure-logic modules.
- Compare a trace of remote calls from the original client against the reconstructed server.

## Templates and scripts

- `templates/evidence-table.md`: `ID | Claim | Source | Label | Notes`.
- `templates/remote-contract.md`: one block per remote.
- `templates/reconstruction-ledger.md`: one block per reconstructed file.
- `scripts/scan_remotes.py <dir>`: markdown table of remote call sites.
- `scripts/require_graph.py <dir>`: markdown of module dependencies, with dynamic requires flagged.

Both scripts are regex-based. They find most call sites but not all (dynamic names, wrappers). Read the output as a starting point and confirm hits in the file.

## UNVERIFIED: check before relying on it

- Whether a client copy stores `Source` or bytecode only. How StreamingEnabled affects a client dump. Whether tags and attributes replicate in every case.
- `.server.luau`/`.client.luau` mapping in Rojo, and the final syncback instance-to-file mapping (release notes called it "still up in the air").
- What the "Bytecode" row in the rbx-dom table means. Lune's exact place-file formats. Studio menu names for saving to file.
- Whether Luau bytecode keeps local names or debug info, and the accuracy of any Luau decompiler.
- How Roblox applies section 9.2 to a creator's own content. Official guidance on uncopylocked places.
- The eight-step method itself has no primary source. It is a synthesis.
