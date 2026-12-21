# Combat and gameplay systems

Server decides, client predicts. Read this for melee and ranged combat, hitboxes, movement, NPCs, inventory and progression. Roblox publishes little on combat design itself, so most of the numbers here are CONVENTION and tunable.

## Contents

- Architecture
- Combat state machine
- Hitboxes
- Latency and lag compensation
- Hit-stop, parry, dodge, stamina
- Movement
- NPCs and pathfinding
- Inventory, abilities, progression
- UNVERIFIED

## Architecture

One documented design (DevForum "Combat System with Rollback", read in full):

- The attacker's client plays animation, sound and VFX immediately. It sends intent ("I started attack 2").
- The server validates the attack start (cooldown, stun, state), records the attacker's position and time itself, and makes the final hit decision.
- Server confirmation drives shared reactions (damage, hit reactions, knockback) and cosmetics for other players.
- The server ignores client timestamps. The client may send a relative animation phase.
- Warning from the same thread: a cheat tool can spam hit events, so validation must be strict.

An expert reply in a second thread says Roblox gives little control over replication rate and buffering, and recommends custom replication (entity ids, a buffer library) for latency-sensitive combat. Do that only when measured need appears.

Default split:

| Concern | Authority |
|---|---|
| Can I attack now (state, cooldown, stamina) | Server |
| Animation, sound, VFX for the attacker | Client, immediately (prediction) |
| Which targets were hit, damage | Server |
| Hit reaction on the victim, knockback | Server decides, victim client plays |
| Camera shake, hit-stop feel | Client |

If the project uses Server Authority mode, follow `networking-security.md` and let the engine handle prediction.

## Combat state machine (CONVENTION)

Model the character as an explicit state with a transition table, not scattered booleans.

```lua
--!strict
export type State = "Idle" | "Attacking" | "Blocking" | "Dodging" | "Stunned" | "Dead"

local transitions: { [State]: { [State]: boolean } } = {
	Idle = { Attacking = true, Blocking = true, Dodging = true, Stunned = true, Dead = true },
	Attacking = { Idle = true, Stunned = true, Dead = true },
	Blocking = { Idle = true, Stunned = true, Dead = true },
	Dodging = { Idle = true, Dead = true },
	Stunned = { Idle = true, Dead = true },
	Dead = {},
}

local function canTransition(from: State, to: State): boolean
	return transitions[from][to] == true
end
```

Store state per character on the server. The client mirrors it for UI and animation only. Reconstructed games: fill the table from evidence and mark guessed rows.

Frame framing (CONVENTION): attacks have startup, active and recovery. Typical melee at 60 fps: startup 6 to 18 frames, active 3 to 8, recovery tuned by feel. Treat these as tunable starting points.

Input buffering: accept an input during the last part of the current action and run it when the action ends. Keep the buffer window short (about 0.1 to 0.2 s, tune by feel) and drop it when the state becomes Stunned.

## Hitboxes

Cast methods return one result. For melee that can hit several targets, use an overlap query and dedupe per swing.

```lua
--!strict
local overlapParams = OverlapParams.new()
overlapParams.FilterType = Enum.RaycastFilterType.Exclude
overlapParams.MaxParts = 64

-- Returns the Humanoid models in a box in front of the attacker.
local function queryHitbox(attacker: Model, size: Vector3, forwardOffset: number, alreadyHit: { [Model]: boolean }): { Model }
	local root = attacker:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not root then
		return {}
	end

	overlapParams.FilterDescendantsInstances = { attacker }
	local boxCFrame = root.CFrame * CFrame.new(0, 0, -(forwardOffset + size.Z / 2))
	local parts = workspace:GetPartBoundsInBox(boxCFrame, size, overlapParams)

	local hits: { Model } = {}
	for _, part in parts do
		local model = part:FindFirstAncestorOfClass("Model")
		if model and not alreadyHit[model] and model:FindFirstChildOfClass("Humanoid") then
			alreadyHit[model] = true
			table.insert(hits, model)
		end
	end
	return hits
end
```

Use a fresh `alreadyHit` set per swing. Reuse the `OverlapParams` object rather than allocating one per query.

Drive the active window from animation markers (`"HitStart"`, `"HitEnd"`), not `task.wait`. Query every frame during the window with `RunService.PreSimulation` (or Heartbeat), and stop when the window ends.

Options:

- **Box or radius overlap**: cheap, good for most melee.
- **Ray or blockcast sweeps** between the weapon's previous and current position: better for fast swings that skip through thin targets.
- **RaycastHitbox** is a widely used community module. I did not verify its API, so read its README before using it.
- Ranged: raycast from the muzzle on the server. For projectiles, simulate on the server (or a server-owned part) and let clients render a local copy.

Filter with `CollisionGroup` or tags so hitboxes only consider valid targets. Do not use `Touched` for combat, because it fires on client-owned parts the server may not see touching.

## Latency and lag compensation

CONVENTION, numbers differ between sources and none are official:

- Server records each character's CFrame on Heartbeat every 0.05 to 0.1 s and keeps a short history. Sources disagree on length: about 2 s in one design, about 1 s in another.
- On a hit request, estimate latency (`Player:GetNetworkPing()` is round-trip seconds, so half of it is one-way), rewind the target, and interpolate. Skip interpolation across a teleport.
- Clamp the rewind (200 to 300 ms is a common convention). Never trust raw client timestamps. Rate-limit hit requests.
- Rebuild the hitbox on the server from the recorded attacker position, the known shape, direction and timing.

Start without rewinding. Add it only when playtests with real latency show it is needed. Every rewind window is also an exploit surface.

## Hit-stop, parry, dodge, stamina (CONVENTION)

- Hit-stop: set the attacker's animation track speed to about 0 for 3 to 6 frames (about 50 to 100 ms) with `AdjustSpeed`, then restore. Client-side. Do not freeze physics.
- Parry: a short window at the start of a block where an incoming hit is negated and the attacker is staggered. Decide the window on the server from the server-recorded block start time.
- Dodge: invulnerability frames are a server flag with an expiry timestamp, not a client claim.
- Stamina and posture: server-side numbers with regeneration computed lazily from timestamps rather than ticking every player every frame.
- Feints: allow cancelling the startup phase into another action. Server validates that the cancel occurs inside the allowed window.

None of these have a Roblox primary source. They are patterns from combat design.

## Movement

VERIFIED:

- `Humanoid.JumpHeight` (studs, from `StarterPlayer.CharacterJumpHeight`, default 7.2) is used when `UseJumpPower` is false. `JumpPower` (default 50, range 0 to 1000) is used when `UseJumpPower` is true (the default). To disable jumping use `Humanoid:SetStateEnabled(Enum.HumanoidStateType.Jumping, false)`, not 0.
- Mover constraints replace BodyMovers: `LinearVelocity` (constant velocity, `VelocityConstraintMode` Line/Plane/Vector, `RelativeTo`), `AlignPosition`, `AlignOrientation`, `AngularVelocity`, `VectorForce` (constant force, unbounded speed without opposition). For an initial velocity only, set `AssemblyLinearVelocity`.
- Character Controller Library (beta, per its docs page): a Luau abilities framework (`AbilityManager`) enabled through Beta Features and then Avatar Settings. It drives the separate engine classes `ControllerManager`, `GroundController` (`AccelerationTime`, `DecelerationTime`, `MoveSpeedFactor`), `AirController`, `ClimbController` and `SwimController`, which carry no beta or deprecated tag. It changes feel relative to Humanoid (friction, acceleration curves, momentum). Humanoid remains the default; do not replace it by default.

CONVENTION for dashes: attach a `LinearVelocity` with a force limit for a short time (0.1 to 0.25 s), remove it on expiry, and have the server own the decision. Re-validate the end position on the server. Clean the constraint up on death and on state change.

## NPCs and pathfinding

VERIFIED (`characters/pathfinding`):

- `PathfindingService:CreatePath({ AgentRadius = 2, AgentHeight = 5, AgentCanJump = true, AgentCanClimb = false, WaypointSpacing = 4, Costs = {...} })`. `WaypointSpacing = math.huge` removes intermediate waypoints. `Costs` set to `math.huge` makes a material or label non-traversable.
- `PathfindingModifier` (anchored, non-collidable part; `Label` keys into `Costs`; `PassThrough`) and `PathfindingLink` (`Attachment0`, `Attachment1`, `Label`) shape routes.
- `Path.Blocked` fires with a waypoint index. Recompute only if the blocked waypoint is ahead of the one you are walking to.
- `PathWaypoint` has `Position`, `Action`, `Label`.
- Limits: 3,000 studs start to end line of sight, a 20,000-node budget, waypoints outside -65,536 to 65,536 studs ignored. Streaming can block or unblock paths.

Practice (CONVENTION): throttle repathing; recompute only when the target moved far enough; give NPCs `SetNetworkOwner(nil)` so physics stay on the server (watch for jitter); use `AnimationController` for static NPCs; animate only nearby NPCs; pool NPCs; disable unused `Humanoid` states with `SetStateEnabled`. Aggro and leash logic, behavior trees and enemy archetypes have no primary source here. Build the simplest state machine that fits the game (idle, chase, attack, return).

## Inventory, abilities, progression (CONVENTION)

- Items and abilities are data tables keyed by id, plus a small number of behavior functions. The server holds the authoritative definitions. The client may get a read-only copy of display fields (name, icon, cooldown for the button).
- Inventory state lives on the server per player. The client sends intent (`equip itemId`, `use slot`). The server checks ownership and rules, then updates and replicates.
- `Tool` instances are fine for simple games. Custom item models in a table give more control for larger systems. Choose based on what the project already uses.
- Progression (XP, levels): compute levels from total XP with a pure function. Store the total, derive the rest.
- Currency and inventory writes use `UpdateAsync`. See `networking-security.md`.
- Multiplayer interactions (trade, party, duels) are state machines with server-owned sessions, confirmations from both sides, and timeouts.

## UNVERIFIED: check before relying on it

- Stamina, posture, parry windows, feints, i-frames, hitstun, knockback and combo buffering numbers. Open-source combat frameworks. Inventory and equipment data model recommendations. NPC behavior trees, aggro and leash logic.
- RaycastHitbox API details. Whether `Shapecast` runs in parallel.
- Official lag-compensation guidance, engine interpolation behavior, and the 900 versus 1,000 byte unreliable payload limit.
- Dash, slide and wall-run implementation recipes. Humanoid-state ragdoll handling. The exact `Costs` table syntax in each use.
