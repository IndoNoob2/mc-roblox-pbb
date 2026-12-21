# API facts

Verified signatures, deprecations and limits, plus a list of things that are not verified. Researched against Roblox Creator Hub, the `creator-docs` repository, luau.org and robloxapi.github.io as of November 2026. Label legend: VERIFIED (read in a primary source), CONVENTION (community practice), UNVERIFIED (check before use).

## Contents

- How to verify anything
- Deprecated, with replacements
- Scheduling and RunService
- Instances, attributes, tags
- TweenService
- Spatial queries
- Input
- Fonts and text
- Limits worth remembering
- UNVERIFIED: check before relying on it

## How to verify anything

1. Live Studio through the Studio MCP: `execute_luau` to test that a member exists, `inspect_instance` for properties and defaults.
2. `https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/<Class>.yaml` (also `enums/<Enum>.yaml`). More complete than the rendered pages.
3. `https://robloxapi.github.io/ref/` for members the docs have not caught up with.
4. Otherwise: say it is unverified and write code that does not depend on it.

Quick existence test in Studio:

```lua
print(pcall(function() return Enum.EasingStyle.Spring end))
```

## Deprecated, with replacements

VERIFIED as marked Deprecated in the API reference:

| Deprecated | Use |
|---|---|
| `wait`, `spawn`, `delay`, `elapsedTime()`, `version()`, `stats()`, `printidentity()`, `DebuggerManager()`, `ypcall()` | `task.wait`, `task.spawn`, `task.delay`, `task.defer` (the others have no one-line replacement) |
| `Instance:children()`, `clone()`, `destroy()`, `findFirstChild()`, `getChildren()`, `isDescendantOf()`, `Remove()`, `remove()`, `.childAdded`, `.archivable`, `.RobloxLocked` | PascalCase members: `GetChildren`, `Clone`, `Destroy`, `FindFirstChild`, `IsDescendantOf`, `ChildAdded`, `Archivable` |
| `Debris:addItem`, `Debris.MaxItems` | `Debris:AddItem` (not deprecated) |
| `Humanoid:LoadAnimation` | `Animator:LoadAnimation` |
| `AnimationTrack.KeyframeReached` | `AnimationTrack:GetMarkerReachedSignal(name)` |
| `KeyframeSequenceProvider` | `AnimationClipProvider` |
| `BodyVelocity`, `BodyPosition`, `BodyGyro`, `BodyAngularVelocity` | `LinearVelocity`, `AlignPosition`, `AlignOrientation`, `AngularVelocity` |
| `WorldRoot:FindPartOnRay` and the other `FindPart*` methods | `Raycast`, `Blockcast`, `Spherecast`, `Shapecast`, `GetPartBoundsInBox`, `GetPartBoundsInRadius`, `GetPartsInPart` |
| `HumanoidStateType.Ragdoll` | manual ragdoll (see `animation.md`) |
| `CollectionService:GetCollection`, `ItemAdded`, `ItemRemoved` | `GetTagged`, `GetInstanceAddedSignal`, `GetInstanceRemovedSignal` |
| `ParticleEmitter.VelocitySpread` | `SpreadAngle` |
| `TextService:FilterAndTranslateStringAsync` | `FilterStringAsync` family |
| `Lighting.Technology` | replacement not identified, avoid setting it |
| `Roact` (repository archived) | plain Instances, react-lua, Fusion, Vide |
| `ProfileService` (README says use ProfileStore for new projects) | ProfileStore |
| `Knit` (archived 2024-07-31) | plain modules; do not start new projects on it |
| `Remodel` (archived) | Lune |

NOT deprecated, so do not "fix" them: `tick`, `time()`, `typeof`, `warn`, `RunService.RenderStepped`, `RunService.Stepped`, `Debris:AddItem`, `TextService:GetTextSize`, `ScreenGui.IgnoreGuiInset`. In new UI still prefer `GetTextBoundsAsync` (takes a `Font`) and `ScreenGui.ScreenInsets`.

## Scheduling and RunService

VERIFIED signatures:

```
task.spawn(functionOrThread, ...): thread
task.defer(functionOrThread, ...): thread
task.delay(duration, functionOrThread, ...): thread
task.wait(duration = 0): number
task.cancel(thread)
task.desynchronize()   task.synchronize()
```

- `task.delay` returns a thread you can cancel with `task.cancel`. `Debris:AddItem` is fire-and-forget.
- RunService events: `Heartbeat(dt)`, `PostSimulation(dt)`, `PreAnimation(dt)`, `PreRender(dt)` (client), `PreSimulation(dt)`, `RenderStepped(dt)`, `Stepped(time, dt)`. Checks: `IsClient`, `IsServer`, `IsStudio`, `IsRunning`.
- Frame order from the docs: PreRender (client), PreAnimation, PreSimulation, PostSimulation, Heartbeat.
- Documentation text says PreRender replaces RenderStepped and PreSimulation replaces Stepped. Neither old event is marked deprecated. Use the new ones in new code, leave existing code alone.
- `RunService:BindToRenderStep(name, priority, fn)` pairs with `UnbindFromRenderStep(name)`. `Enum.RenderPriority`: First 0, Input 100, Camera 200, Character 300, Last 2000. Lower runs sooner.
- Frame budget: 16.67 ms at 60 FPS, 8.33 ms at 120.
- `game:BindToClose(fn)`: the server waits up to 30 s for bound functions, then shuts down regardless.

## Instances, attributes, tags

- `WaitForChild(name, timeout)` yields and returns nil on timeout. `FindFirstChildWhichIsA(className, recursive = false)`. `FindFirstChildOfClass` and `FindFirstAncestorOfClass` exist.
- Attribute value types: string, boolean, number, UDim, UDim2, BrickColor, Color3, Vector2, Vector3, CFrame, NumberSequence, ColorSequence, NumberRange, Rect, Font. Setting nil deletes the attribute. Attributes replicate server to client. Order of replication across different kinds of change is not guaranteed.
- `Workspace:GetServerTimeNow()`: server-synchronized time.
- `Player:GetNetworkPing()`: round-trip latency in **seconds**.
- CollectionService: `AddTag`, `RemoveTag`, `HasTag`, `GetTags`, `GetAllTags`, `GetTagged(tag)`, `GetInstanceAddedSignal(tag)`, `GetInstanceRemovedSignal(tag)`. Instance also has `AddTag`/`HasTag`/`RemoveTag`/`GetTags`.
- Binding components by tag (CONVENTION, documented pattern):

```lua
local CollectionService = game:GetService("CollectionService")

local function bind(tag: string, setup: (Instance) -> ())
	for _, instance in CollectionService:GetTagged(tag) do
		task.spawn(setup, instance)
	end
	CollectionService:GetInstanceAddedSignal(tag):Connect(setup)
end
```

## TweenService

VERIFIED:

- `TweenService:Create(instance, tweenInfo, goals): Tween`.
- `TweenInfo.new(time, easingStyle, easingDirection, repeatCount, reverses, delayTime)`. `repeatCount = -1` loops forever. Defaults are Quad and Out. A newer tween on the same property overrides the older one.
- `TweenService:GetValue(alpha, easingStyle, easingDirection)`: alpha is clamped to 0..1. It errors for Bezier and Spring.
- `TweenService:SmoothDamp(current, target, velocity, smoothTime, maxSpeed?, dt?)`: returns the new value and new velocity. Supports number, Vector2, Vector3, CFrame. Does not support UDim2 or Color3.
- EasingStyle: Linear 0, Sine 1, Back 2, Quad 3, Quart 4, Quint 5, Bounce 6, Elastic 7, Exponential 8, Circular 9, Cubic 10, Bezier 11, Spring 12. Bezier and Spring appeared in the API mirror in build 0.744 (2026-10-19) but are absent from the docs enum page. The docs say `TweenInfo.new` and the `Tween*` methods error on them, and their intended use is UNVERIFIED, so do not use them without testing.

## Spatial queries

VERIFIED on `WorldRoot` (`workspace`):

```
Raycast(origin, direction, raycastParams?): RaycastResult?
Blockcast(cframe, size, direction, params?)
Spherecast(position, radius, direction, params?)
Shapecast(part, direction, params?, cframeOverride?, sizeOverride?)
GetPartBoundsInBox(cframe, size, overlapParams?): {BasePart}
GetPartBoundsInRadius(position, radius, overlapParams?): {BasePart}
GetPartsInPart(part, overlapParams?): {BasePart}
```

- `direction` is a vector. Its magnitude is the ray length.
- `RaycastResult`: `Instance`, `Position`, `Distance`, `Normal`, `Material`.
- `OverlapParams` defaults: `MaxParts = 0`, `Tolerance = 0`, `BruteForceAllSlow = false`, `RespectCanCollide = false`, `CollisionGroup = "Default"`, `FilterDescendantsInstances = {}`. Set `FilterType` explicitly.
- Cast methods return one hit. For multiple targets use an overlap query and dedupe per swing.

## Input

- `InputContext`, `InputAction`, `InputBinding` are stable. Enable with `Workspace.PlayerScriptsUseInputActionSystem`. `InputActionLabel` and the Input Action Manager are beta. `InputAction.Type` is `Enum.InputActionType` (Bool, Direction1D, Direction2D, Direction3D, ViewportPosition). Events: `Pressed`, `Released` (Bool only), `StateChanged`.

## Fonts and text

- The datatype is `Font`: `Font.new(family, weight?, style?)`, `Font.fromEnum`, `Font.fromName(name, weight, style)`, `Font.fromId(id, weight, style)`. Not `FontFace`.
- `TextService:GetTextBoundsAsync(params)` yields and returns a `Vector2`.
- RichText must be enabled (`RichText = true`). Supported tags: `b i u s br uppercase smallcaps mark stroke font`, plus HTML comments. Escape `< > " ' &` as entities.

## Limits worth remembering

- ParticleEmitter: 400 particles per second per emitter (100 on mobile), lifetime capped at 20 s, flipbook max 30 fps.
- Highlight: 255 simultaneous on the client (an older forum post says 31; docs win).
- EditableMesh: 60,000 vertices, 20,000 triangles.
- RemoteEvent payloads on `UnreliableRemoteEvent` over 1,000 bytes are dropped (an older forum post says 900).
- DataStore, MemoryStore and MessagingService numbers are in `networking-security.md`.
- Native codegen: 64K instructions per block, 32K blocks per function, 1M instructions per script.

## UNVERIFIED: check before relying on it

- `const`, type function definitions, `@checked` in Studio (tooling supports them, Studio runtime unconfirmed). `--!optimize` handling. Whether native `vector` is exposed.
- The Roblox Luau version number as of November 2026.
- Whether setting `Parent` in `Instance.new(class, parent)` has a documented pitfall. Safe default: configure first, parent last.
- Default values of most `ParticleEmitter` properties, `FlipbookMode` item names, whether `Emit()` obeys the per-second cap, `TimeScale` semantics.
- Spring and Bezier EasingStyle behavior.
- Attribute name, size and count limits in general (64/50/50 applies only inside Server Authority simulation).
- All 2025-2026 API additions not named in this file. When in doubt, query the live API.
