# Performance and profiling

Measure frame consistency first, then cut per-frame work. Read this for lag, memory, profiling, physics and rendering cost.

## Contents

- Budgets
- Profiling tools
- Scripting fixes
- Memory and leaks
- Physics
- Rendering
- Humanoids and NPCs
- Networking and streaming
- Load time
- A workflow
- UNVERIFIED

## Budgets (VERIFIED, `performance-optimization/identify`)

- 16.67 ms per frame is 60 FPS, 8.33 ms is 120, 33.33 ms is 30. The server heartbeat is capped at 60. The default client cap is 60 FPS.
- Keep server memory below 50% of 6.25 GiB + 100 MiB x max players (30 players: about 9.18 GiB). Server memory does not fall when players leave.
- Investigate when crash rates exceed 2 to 3%.
- Use a real client, not Studio, for accurate memory. Profile a mid-range phone.
- Consistent frame times matter more than average FPS.

## Profiling tools (VERIFIED)

- **MicroProfiler**: shortcut is `Ctrl+F6` (`Cmd+F6`) on the main docs pages. One walkthrough page still says `Ctrl+Alt+F6` (`Cmd+Opt+F6`), so try that if the first does nothing (neither tested in Studio). Mobile: toggle in settings and connect to the shown IP:port (30 frames by default). Pause in Studio with `Ctrl+P`. Frame graph colors: orange means Jobs time exceeds Render time, blue means Render exceeds Jobs, red means Render exceeds Jobs and GPU wait exceeds 2.5 ms. Threads: "RBX Main", "RBX Worker", "GPU". Add custom labels with `debug.profilebegin("Label")` and `debug.profileend()`. Do not combine dumps from different places.
- **Script Profiler**: Developer Console tools dropdown. Client or Server. 1 KHz default or 10 KHz. Callgraph and Functions views, sorted by CPU time. Records only CPU-consuming calls. Export JSON.
- **Developer Console** `F9` (Server Jobs, Server Stats, Memory). **Scene Analysis**. **Performance Stats** `Ctrl+Alt+F7`. Debug stats overlays `Shift+Ctrl+F1` to `F5`. `Shift+F2` render stats. `Shift+F5` FPS summary. `Shift+F3` data ping. **Network Simulation** `Alt+S`. **Creator Dashboard** Performance page. "Print Join Size Breakdown" in Studio Settings > Network.
- Memory labels: `PlaceMemory` with `GraphicsMeshParts`, `GraphicsTexture`, `Sounds`. Also watch `LuaHeap`, `InstanceCount`, `PlaceScriptMemory`.

Balanced `debug.profilebegin` and `debug.profileend` on one thread, without yielding between, is general practice (CONVENTION).

## Scripting fixes (VERIFIED guidance)

- Limit work in `PreAnimation`, `PreRender`, `PreSimulation`, `PostSimulation` and `Heartbeat`. Reserve them for high-frequency work (camera, movement).
- Split large tasks across frames. Multithread DataModel-free work (Parallel Luau). Consider native codegen for CPU-bound server scripts, after profiling.
- Avoid repeated deep clones of large tables.
- Luau-level rules: uniform table shapes, methods in the metatable, `table.create` for known sizes, no temporary tables in hot loops, locals not globals, no `loadstring`/`getfenv`/`setfenv`.

CONVENTION: events beat polling (signals, attributes, `GetPropertyChangedSignal` on one property). One shared Heartbeat dispatcher with per-system throttles beats many connections.

```lua
-- one connection, many systems, each with its own interval
local systems: { { interval: number, accumulated: number, run: (dt: number) -> () } } = {}

game:GetService("RunService").Heartbeat:Connect(function(dt)
	for _, system in systems do
		system.accumulated += dt
		if system.accumulated >= system.interval then
			system.run(system.accumulated)
			system.accumulated = 0
		end
	end
end)
```

## Memory and leaks (VERIFIED)

- Connections are cleaned only by `Disconnect()`, by destroying the instance they belong to, or by destroying the script they trace to.
- Player and character objects persist after leave. Enable `Workspace.PlayerCharacterDestroyBehavior`, or destroy on `PlayerRemoving` and `CharacterRemoving` with `task.defer`, and remove per-player table entries.
- Watch for: per-player tables never cleared, connections made inside event handlers without cleanup, signals connected on services, `Instance.new` per effect without cleanup, growing caches.
- Pool objects spawned many times per second (projectiles, effects, damage numbers).

## Physics (VERIFIED)

- Adaptive stepping runs at 60, 120 or 240 Hz. Fixed forces 240 Hz (4x per frame, expensive).
- Anchor parts that do not simulate. Use fewer constraints. Set `CanCollide`, `CanTouch`, `CanQuery` to false when unneeded.
- Collision geometry stays in memory. `CollisionFidelity` `Box` is cheapest, `Default` and `Precise` the most expensive. In the Explorer, filter `CollisionFidelity=PreciseConvexDecomposition` to find expensive meshes.
- `SetNetworkOwner(nil)` on server-critical parts costs server physics and can make motion jittery.

## Rendering (VERIFIED)

- Draw calls matter most. Instancing needs the same `MeshContent` and identical `SurfaceAppearance`, `TextureContent` or materials.
- `MeshPart.RenderFidelity` Automatic or Performance over Precise. SLIM LOD: `Model.LevelOfDetail = SLIM` with streaming, and `Workspace.EnableSLIMAvatars`.
- `BasePart.CastShadow = false` on small or distant parts. Shadows are disabled below graphics quality 4.
- Skinned MeshParts without a Humanoid force cluster rebuilds. Avoid size or scale changes during gameplay (`updateInvalidatedFastClusters` above 4 ms signals excess invalidation).
- Baselines: under 1,000 draw calls and 1,000,000 triangles on the baseline device (from the design docs). Use transparency 0 or 1 where possible.
- Particle, Highlight and light limits are in `vfx.md`.

## Humanoids and NPCs (VERIFIED)

Disable unused states with `Humanoid:SetStateEnabled`. Use `AnimationController` for static NPCs. Create Animators on the client and animate only nearby NPCs. Pool NPCs. Update `Motor6D.Transform` instead of `C0` or `C1`.

## Networking and streaming (VERIFIED)

- Replicate only changes. Throttle input-driven remotes. Chunk large instance trees. Keep visual effects and tweens on the client.
- Streaming is the highest-impact option for client memory and load times. Reduce `Persistent` models. Lower `StreamingMinRadius` and `StreamingTargetRadius`.
- Avoid moving assemblies with huge instance counts.

## Load time (VERIFIED)

Keep `ReplicatedStorage` lean. Use `ReplicatedFirst` only for a loading screen. Use `ContentProvider:PreloadAsync()` only for the loading screen or the start area, and give the player a Skip option.

## A workflow

1. Reproduce on the weakest target device. Check whether the problem is server or client (Developer Console, MicroProfiler server dump).
2. Read the frame: is it Jobs time (scripts, physics) or Render time (draw calls, GPU)? Use the MicroProfiler colors above.
3. Find the owner: Script Profiler for scripts, Scene Analysis and `Shift+F2` for rendering, Memory tab for leaks.
4. Change one thing. Measure again with the same method.
5. Report the numbers before and after. If you cannot run the tools (no Studio connection), say what you recommend measuring instead of claiming an improvement.

Do not guess. Do not apply blanket `--!native`, pooling everywhere or `Precise` replacements without a measurement.

## UNVERIFIED: check before relying on it

- The `Stats` service API (`Stats.Heartbeat` and others), the Studio Assistant and MicroProfiler integration.
- Numeric thresholds for draw calls, instance counts and streaming radii beyond the baselines above.
- `Instance:Remove()` versus `Destroy()` guidance. `Massless`, the cost of `GetPropertyChangedSignal`, weak-table patterns.
- `PhysicsSteppingMethod` enum values. A separate server physics step budget. The `Lighting.Technology` replacement. Maid and Trove as libraries (existence from general knowledge only).
- FastFlags are not developer-controllable in production (common knowledge, not verified). Do not rely on them.
