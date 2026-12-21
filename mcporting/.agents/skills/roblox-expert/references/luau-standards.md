# Luau standards

Read this before writing or reviewing any non-trivial Luau. The goal is code that a careful senior Roblox developer would write and that another developer can read in one pass.

## Contents

- Philosophy
- Anatomy of a module
- Names, formatting, comments
- Types
- Errors and yielding
- Connections and cleanup
- Patterns: classes, signals, per-player state
- When to use heavier architecture
- What makes code look machine-generated
- Modern syntax worth using
- Performance idioms
- Pre-finish checklist

## Philosophy

- Write the smallest thing that solves the actual problem and reads clearly. Abstraction is paid for after the second or third real duplicate, not before the first.
- One module, one cohesive responsibility. Two modules that always change together are one module.
- Prefer plain functions and plain tables. Reach for a class when there are many instances with their own state and methods.
- Follow the project. If the codebase uses tabs, camelCase locals and a particular module layout, match it even when these defaults differ.
- Do not rewrite code that works. Improve it where there is a concrete reason (a bug, a measured cost, a change you are making anyway).

## Anatomy of a module

A small server module written the way a person would write it:

```lua
--!strict
local Players = game:GetService("Players")

local lastUse: { [Player]: { [string]: number } } = {}

local Cooldowns = {}

-- Returns true and starts the cooldown if the action is available.
function Cooldowns.tryUse(player: Player, action: string, duration: number): boolean
	local now = os.clock()
	local actions = lastUse[player]
	if not actions then
		actions = {}
		lastUse[player] = actions
	end

	local last = actions[action]
	if last and now - last < duration then
		return false
	end

	actions[action] = now
	return true
end

Players.PlayerRemoving:Connect(function(player)
	lastUse[player] = nil
end)

return Cooldowns
```

What to notice: services at the top, state close to its use, one exported table, early return, per-player state cleared on leave, a single comment that explains the contract and not the syntax.

A remote handler that validates input:

```lua
--!strict
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Cooldowns = require(script.Parent.Cooldowns)

local attackRemote = ReplicatedStorage.Remotes.Attack :: RemoteEvent

attackRemote.OnServerEvent:Connect(function(player: Player, comboIndex: unknown)
	if typeof(comboIndex) ~= "number" or comboIndex ~= math.floor(comboIndex) or comboIndex < 1 or comboIndex > 3 then
		return
	end

	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not humanoid or humanoid.Health <= 0 then
		return
	end

	if not Cooldowns.tryUse(player, "attack", 0.4) then
		return
	end

	-- server-side hit detection and damage go here
end)
```

The `comboIndex ~= math.floor(comboIndex)` check also rejects `NaN`, because `NaN ~= NaN`. The upper bound rejects `math.huge`.

## Names, formatting, comments

Naming (Roblox Lua Style Guide, used as a baseline):

- PascalCase for classes and module tables that behave like types. camelCase for locals, functions and members. LOUD_SNAKE_CASE for real constants. `_leadingUnderscore` for private members.
- Booleans read as questions: `isStunned`, `hasShield`, `canDash`.
- Functions are verbs: `applyDamage`, `findNearestTarget`. Values are nouns.
- Use the full word unless the abbreviation is universal (`dt`, `cf` in tight math is acceptable, `plr` is not).
- Avoid `Manager`, `Handler`, `Helper`, `Utils`, `Data`, `Info`, `Stuff`, `Thing` unless the name is accurate.
- Do not encode the type in the name (`playerInstance`, `damageNumber`).

Formatting:

- Tabs, double quotes, no semicolons, trailing commas in multiline tables, parentheses on every call, lines under about 100 columns. The style guide is a 2018-era baseline that predates string interpolation and `continue`; StyLua is the common formatter. If the project has a `stylua.toml`, it wins.
- Requires at the top, grouped (services, then modules), alphabetized within each group.
- Prefer `if-then-else` expressions over `x and y or z` (the latter breaks when `y` is falsy).

Comments:

- Explain why, a hidden constraint, or an invariant. Do not narrate what the next line does.
- Mark guesses: `-- ASSUMED: ...`. Mark known limits: `-- Roblox clamps this to 20 s`.
- No banners (`-- ======`), no docblock on every function, no commented-out code.

## Types

- Put `--!strict` on new modules. Existing `--!nonstrict` code does not need converting unless you are rewriting it.
- Annotate public function signatures, exported types and table fields. Let locals infer.
- Avoid `any`. If a value really is dynamic (remote arguments), type it `unknown` and narrow with `typeof` checks.
- Cast Instances after you have verified them: `local remote = folder.Attack :: RemoteEvent`.
- Export a type to use it in another module: `export type Hit = { target: Model, damage: number }`.
- Generics and type functions exist, but most game code does not need them. Whether `const` bindings and type function definitions work in Roblox Studio is unverified, so do not use them without testing.

```lua
export type AbilityDefinition = {
	name: string,
	cooldown: number,
	staminaCost: number,
	animationId: string,
}
```

## Errors and yielding

- `pcall` around operations that can fail for outside reasons: DataStore and MemoryStore calls, `HttpService`, `MarketplaceService`, asset and content loading. Not around your own pure logic.
- Do not swallow errors. `warn(`Failed to save {player.Name}: {err}`)` is the minimum, with enough context to act on.
- Retry with capped exponential backoff and jitter for DataStore calls. Never retry invalid requests.
- Client code: `WaitForChild(name, timeout)` and handle the nil result. Under StreamingEnabled, instances may not exist yet.
- Event handlers run in their own threads and may yield, but do not put long yields inside `RunService` callbacks. Use `task.spawn` or `task.defer` to start work that waits.
- `task.wait()` in a loop is acceptable for a slow background job. For per-frame work use a `RunService` event. For "do this later" use `task.delay`. For "after the current handler finishes" use `task.defer`.

## Connections and cleanup

- Every `:Connect` needs an owner. Connections made on an instance are cleaned when it is destroyed. Connections made on a service or a long-lived object are not, so disconnect them or collect them.
- Collect connections per owner (per player, per character, per component) and disconnect them together:

```lua
local function trackCharacter(player: Player, character: Model)
	local connections: { RBXScriptConnection } = {}

	local humanoid = character:WaitForChild("Humanoid") :: Humanoid
	table.insert(connections, humanoid.Died:Connect(function()
		for _, connection in connections do
			connection:Disconnect()
		end
		table.clear(connections)
	end))

	-- more connections inserted here
end
```

- A maintained cleanup library (Janitor) is fine when the project already uses one. Do not add a dependency for three connections.
- Player and character objects persist in memory after leave, so clear per-player table entries on `Players.PlayerRemoving` and per-character state when the character is removed.

## Patterns

### Classes

Use the metatable pattern with an explicit type when you have many instances with state:

```lua
--!strict
local Projectile = {}
Projectile.__index = Projectile

export type Projectile = typeof(setmetatable(
	{} :: {
		position: Vector3,
		velocity: Vector3,
		lifetime: number,
	},
	Projectile
))

function Projectile.new(position: Vector3, velocity: Vector3): Projectile
	return setmetatable({
		position = position,
		velocity = velocity,
		lifetime = 3,
	}, Projectile)
end

function Projectile.step(self: Projectile, dt: number)
	self.position += self.velocity * dt
	self.lifetime -= dt
end

return Projectile
```

Put methods in the class table and point `__index` straight at it (not at a function). Call methods with `:`. Keep all instances of a class the same shape (build with one table literal).

If a "class" has one instance, it is a module with local state, not a class.

### Signals

- One listener, same script: a plain callback parameter.
- Several listeners within Luau code: a `BindableEvent` or a small signal module. The project may already have one.
- Across the client-server boundary: remotes. `BindableEvent` only works within one side.

### Per-player state

```lua
local sessions: { [Player]: Session } = {}

Players.PlayerAdded:Connect(function(player) sessions[player] = createSession(player) end)
Players.PlayerRemoving:Connect(function(player) sessions[player] = nil end)
```

Handle players who joined before the script connected (`for _, player in Players:GetPlayers() do ... end`).

### Data-driven definitions

Abilities, items and enemies are tables of data plus a small number of behavior functions. Keep the data in a module that both sides can read when the client needs it for UI. Keep tuning values that the client must not know, such as hidden formulas, on the server only.

## When to use heavier architecture

Add structure when the problem asks for it, not when it sounds professional:

- **Services/controllers split** pays off once there are many systems that talk to each other. For a handful of scripts, one module per remote group is enough.
- **A framework** (Knit is archived; Matter and JECS for ECS; react-lua, Fusion or Vide for UI) is a per-project decision. Never assume the project uses one without evidence, and never add one just to organize ten scripts.
- **Object pooling** pays off for objects spawned many times per second (projectiles, hit effects, damage numbers). Not for a door.
- **Parallel Luau** pays off for heavy, DataModel-free computation (pathfinding batches, procedural generation, simulations). Not for ordinary game logic.
- **A state machine** pays off for characters with many mutually exclusive states (combat). Not for a pickup.

## What makes code look machine-generated

Avoid these. They are the usual tells:

- Banner comments, a comment on every line, docblocks restating the signature.
- A `CONFIG` or `SETTINGS` table holding three values that are each used once.
- `Utils`, `Helpers`, `Manager` modules with unrelated functions.
- Redundant defensiveness: nil-checking values that cannot be nil, `or {}` everywhere, `pcall` around local logic.
- Wrapper functions that only forward to another function.
- Overlong names (`playerCharacterHumanoidRootPartInstance`).
- `Init` / `Start` / `Destroy` ceremony on modules that need none.
- Return shapes such as `{ success = true, error = nil }` where a boolean or an error would do.
- Unused parameters and variables, unused services at the top.
- Uniform, perfectly symmetrical structure across unrelated files.

Before and after, same behavior:

```lua
-- machine-looking
local CONFIG = {
	DEFAULT_PICKUP_RESPAWN_TIME_IN_SECONDS = 5,
}

local function GetPlayerFromHitPart(hitPart)
	local ok, result = pcall(function()
		return game:GetService("Players"):GetPlayerFromCharacter(hitPart.Parent)
	end)
	if ok then
		return result
	end
	return nil
end
```

```lua
-- human-looking
local Players = game:GetService("Players")

local function playerFromPart(part: BasePart): Player?
	local model = part:FindFirstAncestorOfClass("Model")
	return model and Players:GetPlayerFromCharacter(model)
end
```

## Modern syntax worth using

Verified in the Luau documentation (luau.org/syntax, luau.org/types, luau.org/library):

- `continue` in loops. It must be the last statement in its block.
- Compound assignment: `+=`, `-=`, `*=`, `/=`, `//=`, `%=`, `^=`, `..=`.
- `if cond then a else b` as an expression (needs `else`, no `end`).
- String interpolation with backticks: `` `Hit {target.Name} for {damage}` ``. `{{` is a parse error, and interpolation is not allowed inside type annotations.
- Generalized iteration: `for key, value in tbl do` (no `pairs` or `ipairs` needed).
- Floor division `//`, number literals like `1_000_000`, `0xFF`, `0b1010`.
- Optional types `number?` and array types `{ string }`.
- `table.create(n, value)`, `table.find`, `table.clear`, `table.clone`, `table.freeze`, `table.move`.
- The `buffer` library for compact binary data and `bit32` for bit operations.
- Newer math helpers from the Luau 2025 recap: `math.map`, `math.isnan`, `math.isinf`, `math.isfinite`. Confirm they exist in your Studio build before relying on them.
- Attributes: `@native` (compile a hot function natively) and `@deprecated`. `--!native` per file exists, but Roblox guidance is to profile first: native code costs startup time and memory, runs on servers (and Android clients), and helps numeric, per-frame code with few calls into heavy libraries.

## Performance idioms

From luau.org/performance (the language-level rules):

- Keep table shape uniform. Build objects with one table literal rather than adding fields one by one.
- Methods live in the metatable with `__index` pointing at a table. Avoid `__index` functions and deep inheritance chains on hot paths.
- Call methods with `obj:Method()`.
- `table.create(n)` when the final size is known.
- Avoid creating temporary tables in hot loops.
- Builtins are fast when called directly or through a local alias (`math.floor(x)` rather than `x:floor()` patterns). Caching them in locals is not a meaningful win on its own.
- Never use `loadstring`, `getfenv` or `setfenv` in code you care about (they disable optimizations).
- Use locals, not globals.

## Pre-finish checklist

- [ ] No deprecated APIs (see `SKILL.md` and `api-facts.md`).
- [ ] Typed public signatures; no stray `any`.
- [ ] Every connection has an owner and cleanup.
- [ ] Every per-player table is cleared on `PlayerRemoving`.
- [ ] Remote input is validated (see `networking-security.md`).
- [ ] No constants or modules that exist only to look organized.
- [ ] Comments explain why, not what.
- [ ] You ran it, or you said you could not.

## UNVERIFIED: check before relying on it

- `const` bindings and type function definitions in Studio.
- `math.map`, `math.isnan`, `math.isinf` and `math.isfinite` in your Studio build.
- The code samples in this file have not been run in Studio.
