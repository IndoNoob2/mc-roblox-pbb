# VFX

Build effects like a technical artist: layered, data-driven, pre-built, budgeted by overdraw. Read this for particles, beams, trails, slashes, impacts, camera effects and effect pooling.

## Contents

- Principles
- Tool reference (VERIFIED limits and properties)
- Layering a slash, with timing
- Data-driven emit
- Camera shake and screen effects
- Mesh and procedural effects
- Client and server split
- Pooling and cleanup
- Quality scaling and budget
- UNVERIFIED

## Principles

1. **Layer.** One ParticleEmitter is not an effect. A slash is anticipation, core shape, impact flash, sparks, debris or smoke, afterglow, plus camera and light response.
2. **Pre-build, then emit.** Build the effect once in Studio as a template with attributes. At runtime call `Emit`, do not clone and configure per hit.
3. **Client-side.** The server sends a tiny event. Clients play the visuals.
4. **Cheap by default.** Size times overlapping transparent particles is the cost. Spend on size and count only where the player looks.
5. **Sync to animation.** Trigger on animation markers, not timers.
6. **Clean up.** Everything an effect creates is pooled or destroyed with an owner.

## Tool reference

### ParticleEmitter (VERIFIED, docs and reference)

- Hard limits: **400 particles per second** per emitter (**100 on mobile**), lifetime capped at **20 s**, flipbook max **30 fps**. The docs say: keep `Rate` low and get the look from size and other properties. Larger particles cost more GPU fill. Overlapping transparent particles cause costly overdraw. Test at the lowest and highest Editor Quality Level.
- `Emit(count)` fires a burst (default count 16). `Clear()` removes live particles. Burst pattern: set `Enabled = false` and call `Emit`.
- Parent to an `Attachment` to spawn at a point, or to a `BasePart` to spawn within its volume. Sphere and Cylinder shapes do not display correctly on Attachments.
- Use a transparent .png. For grayscale without alpha, set `LightEmission = 1`. `LightEmission` 0 blends normally, 1 is additive.
- Changing `Speed` does not affect particles already alive. Use `Acceleration`, `Drag`, `VelocityInheritance` for motion over time.
- `Orientation`: `FacingCamera` (default), `FacingCameraWorldUp`, `VelocityParallel`, `VelocityPerpendicular`.
- `Squash`: positive shrinks horizontally and stretches vertically (rain recipe in the docs: invisible anchored part above the area, emitter facing Bottom, Squash about 3).
- Shapes: Box, Sphere, Cylinder, Disc. `ShapeStyle`: Volume or Surface. `ShapeInOut`: Inward, Outward, InAndOut.
- Flipbook layouts: None, Grid2x2 (4 frames), Grid4x4 (16), Grid8x8 (64), Custom (`FlipbookSizeX/Y`). Leave spacing between frames. Flipbooks use more memory and may be disabled on low-memory devices.
- Properties present in the reference: Acceleration, Brightness, Color, Drag, EmissionDirection, Enabled, FlipbookBlendFrames, FlipbookFramerate, FlipbookLayout, FlipbookMode, FlipbookStartRandom, Lifetime, LightEmission, LightInfluence, LockedToPart, Orientation, Rate, Rotation, RotSpeed, Shape, ShapeInOut, ShapePartial, ShapeStyle, Size, Speed, SpreadAngle, Squash, Texture, TimeScale, Transparency, VelocityInheritance, WindAffectsDrag, ZOffset. The page lists no default values.
- `TimeScale` animation is limited to 0 to 1 according to a third-party framework's docs (UNVERIFIED by Roblox docs).

### Beam and Trail (VERIFIED)

- **Beam**: a cubic Bezier between two Attachments. `Attachment0` and `Attachment1` must both be set and different. `CurveSize0/1`, `Segments`, `Width0/1`, `FaceCamera`, `TextureMode` (Wrap, Static, Stretch), `TextureSpeed`, `TextureLength`, `SetTextureOffset`. Width below 0 is reset to 0.
- **Trail**: width is the distance between its two Attachments. `Lifetime`, `MinLength`, `MaxLength`, `WidthScale` (NumberSequence), `Transparency`, `LightEmission`, `FaceCamera`, `Clear()`. `MinLength`/`MaxLength` semantics are UNVERIFIED.
- Trail popping mitigation (CONVENTION): short `Lifetime`, taper `WidthScale` to 0, fade `Transparency` to 1, small `MinLength`, and call `Clear()` when you reposition the trail's parent abruptly.

### Lights and Highlight (VERIFIED)

- `PointLight` (Range), `SpotLight` (Face, Angle up to 180, Range), `SurfaceLight` (Face, Angle, Range). Shared `Color`, `Brightness`, `Shadows`. Brightness is capped by Range. Dynamic lights and shadows cost real frame time. Their exact cost is UNVERIFIED, so test on a low-end device.
- `Highlight`: 255 simultaneous instances on the client are rendered (disabled ones still count; extras are ignored without error). The first highlight on screen costs the most (up to about 1 ms GPU on mobile). Adding or removing a Highlight can cause a geometry rebuild spike, so toggle properties (`Enabled` aside, set `FillTransparency` and `OutlineTransparency`) instead of creating and destroying. Properties: `Adornee`, `DepthMode`, `FillColor`, `FillTransparency`, `OutlineColor`, `OutlineTransparency`.

### Post-processing (VERIFIED existence)

`BloomEffect` (Intensity, Size, Threshold), `ColorCorrectionEffect` (Brightness, Contrast, Saturation, TintColor). Defaults and ranges for Blur, DepthOfField, SunRays and Atmosphere are UNVERIFIED. For hit flashes, keep one persistent effect and tween its values back, rather than creating and destroying effects.

## Layering a slash

Stage timings at 60 fps (CONVENTION, tune by feel): anticipation 6 to 18 frames, main slash 3 to 8, impact flash 1 to 3, sparks 10 to 30, smoke and debris 30 to 90, afterglow 45 to 120.

| Layer | Technique | Notes |
|---|---|---|
| Anticipation | Small glow or charge on the weapon, short wind-up trail | Telegraphs the attack. Skip for fast jabs. |
| Slash shape | Reused MeshPart arc, Neon material, tween `Size` and `Transparency` | Scroll a child `Texture` offset for energy flow. |
| Weapon trail | `Trail` between two attachments on the blade | Taper and fade. |
| Impact flash | One large, very short additive particle | 1 to 3 frames. |
| Sparks | Burst `Emit` with high `Drag` (2 to 6) | Additive, small size. |
| Debris / smoke | Few large soft particles, `LightEmission` 0, `LightInfluence` near 1 | Longer life, low count. |
| Light | Short `PointLight` pulse | Tween `Brightness` to 0. Skip on low quality. |
| Camera | Trauma-based shake, small FOV kick | See below. |
| Hit-stop | Pause the attacker's animation for 3 to 6 frames | Client-side. |

Palette (CONVENTION): one hot core, one saturated mid, one dark edge, two to three hues in total.

Common defaults (CONVENTION): `LightEmission` 1 for fire, energy and sparks, 0 for smoke and dust. `LightInfluence` 0 for glows. A small positive `ZOffset` puts glow above smoke. Randomize `Rotation` 0 to 360 and use `RotSpeed` to hide repetition.

## Data-driven emit

Author the template once; tune it with attributes; one function plays any template. Pattern based on a DevForum thread (attribute names `EmitCount`, `EmitDelay` are a convention, not an engine feature).

```lua
--!strict
-- Emits every ParticleEmitter under `root`, honoring EmitCount/EmitDelay attributes.
local function emitAll(root: Instance)
	for _, descendant in root:GetDescendants() do
		if descendant:IsA("ParticleEmitter") then
			local count = descendant:GetAttribute("EmitCount") or descendant.Rate
			local delay = descendant:GetAttribute("EmitDelay") or 0
			if delay > 0 then
				task.delay(delay, function()
					descendant:Emit(count)
				end)
			else
				descendant:Emit(count)
			end
		end
	end
end
```

The thread reported that emitting immediately after cloning needed a `task.wait(0.1)`. Pre-created, pooled templates avoid the problem.

## Camera shake and screen effects

Trauma model (CONVENTION): `trauma` in 0..1 decays linearly. Shake amplitude is `trauma^2` or `trauma^3`. Offsets come from `math.noise` over time with a different seed per axis. Keep rotation under about 2 to 3 degrees. FOV kick of +5 to +10 degrees over about 0.15 s on heavy hits.

Run it in `RunService:BindToRenderStep` after the camera (VERIFIED: `Enum.RenderPriority.Camera` is 200).

```lua
--!strict
local RunService = game:GetService("RunService")

local trauma = 0
local DECAY_PER_SECOND = 1.6

local CameraShake = {}

function CameraShake.add(amount: number)
	trauma = math.min(1, trauma + amount)
end

RunService:BindToRenderStep("CameraShake", Enum.RenderPriority.Camera.Value + 1, function(dt)
	if trauma <= 0 then
		return
	end
	trauma = math.max(0, trauma - DECAY_PER_SECOND * dt)

	local power = trauma * trauma
	local t = os.clock() * 25
	-- math.noise returns 0 at integer inputs, so offset the time by a fractional seed per axis
	local x = math.noise(t, 0.31) * power
	local y = math.noise(t, 7.73) * power
	local roll = math.noise(t, 13.17) * power

	local camera = workspace.CurrentCamera
	camera.CFrame *= CFrame.Angles(math.rad(x * 2), math.rad(y * 2), math.rad(roll * 2))
end)

return CameraShake
```

Why the fractional seeds: a DevForum shake thread had a version that produced all zeros. `math.noise` returns 0 at integer coordinates, which may explain it (hypothesis). Using non-integer second and third arguments avoids it.

The thread's working version used `Humanoid.CameraOffset` instead. Either is fine, but check for conflicts with other camera scripts.

Screen effects (CONVENTION): hit flash by tweening a persistent `ColorCorrectionEffect` (Brightness or TintColor) back over about 0.1 to 0.25 s. Chromatic aberration cannot be done directly, so approximate with a short Blur or Color pulse. Do not stack effects every hit.

## Mesh and procedural effects

- Prefer prebuilt MeshParts plus tweens in portable code. Slash and shockwave pattern: one reused MeshPart template, tween `Size` and `Transparency`, Neon material, scrolling child `Texture` (`OffsetStudsU/V`, `StudsPerTileU/V`).
- `EditableMesh` (VERIFIED limits): not creatable with `Instance.new`. Create with `AssetService:CreateEditableMeshAsync(Content.fromUri(...))` and display with `AssetService:CreateMeshPartAsync(Content.fromObject(mesh))`. Needs "Allow Mesh / Image APIs" enabled and asset ownership rules. Limits 60,000 vertices and 20,000 triangles. Client budgets are strict. One displayed `EditableImage` updates per frame. Beta or GA status is UNVERIFIED. Do not use it as the default effect tool.
- Procedural motion (orbiting shards, spirals): one manager updating many parts from a single connection, not one connection per effect.
- Use `workspace:Raycast` to place impact decals and sparks on the actual surface normal.
- Use critically damped springs rather than tweens for moving targets (see `ui.md`).

## Client and server split

- The server sends a small event: effect name (or id), position and normal, target, a seed, and optionally a timestamp.
- Every client plays it locally from pooled templates. Use `UnreliableRemoteEvent` for loss-tolerant cosmetics.
- The local player predicts their own effects immediately and ignores the server echo for the same action.
- Templates live in `ReplicatedStorage/Effects`, instances are made under a client-only folder. The server creates no cosmetic parts, only gameplay hitboxes.
- Under StreamingEnabled, effects parented to streamed-out parts will not render. Parent them to a client-owned anchor part at the world position.
- Tweens must run on the client. Server tweens replicate property changes every frame.

## Pooling and cleanup

- One manager module, one connection. Pool by template name. Take from the pool, position, `emitAll`, return after the longest lifetime in the effect.
- Swap-remove finished effects from the active list.
- Anything that cannot be pooled gets `Debris:AddItem(instance, lifetime)` (fire-and-forget, VERIFIED not deprecated) or `task.delay` plus a parent check (cancelable).
- Disconnect and unbind in cleanup. Pair `BindToRenderStep` with `UnbindFromRenderStep`.
- Count: tens to low hundreds of particles per effect and a few thousand on screen are community practice, not Roblox limits.

```lua
--!strict
local pools: { [string]: { Model } } = {}

local EffectPool = {}

function EffectPool.take(templateName: string, template: Model): Model
	local pool = pools[templateName]
	local effect = pool and table.remove(pool)
	return effect or template:Clone()
end

function EffectPool.give(templateName: string, effect: Model)
	effect.Parent = nil
	local pool = pools[templateName]
	if not pool then
		pool = {}
		pools[templateName] = pool
	end
	table.insert(pool, effect)
end

return EffectPool
```

## Quality scaling and budget

- Baselines from the performance docs (VERIFIED): under 1,000 draw calls and 1,000,000 triangles on the baseline device. Shift+F2 shows render stats. Use transparency 0 or 1 where possible; partial-transparency overdraw is costly. Built-in materials cost much less memory than custom textures.
- Read `UserSettings():GetService("UserGameSettings").SavedQualityLevel` (type `Enum.SavedQualitySetting`, not deprecated) and scale: for example Emit counts x1.0, x0.6, x0.3, and drop flipbooks, secondary layers and dynamic lights on low levels (CONVENTION). Test on a real phone.
- Cost order (CONVENTION, by likely GPU impact): size times overlapping transparency, additive layering, flipbook memory, then rate.

## UNVERIFIED: check before relying on it

- Default values of ParticleEmitter properties. `FlipbookMode` item names. Whether `Emit()` is subject to the 400 per second cap. `TimeScale` semantics. Orientation behavior beyond enum names.
- Trail `MinLength`/`MaxLength` semantics. Defaults and ranges of Blur, DepthOfField, SunRays and Atmosphere. Cost of dynamic lights, shadows, beams and trails. The `Lighting.Technology` replacement.
- Whether SurfaceAppearance or Decal supports UV offset animation. SpecialMesh versus MeshPart cost.
- EditableMesh and EditableImage beta or GA status and numeric client budget. Availability to non-ID-verified creators.
- Whether custom post-process shaders are unsupported. Official pooling guidance. Ordering of Heartbeat, PreRender and PreSimulation for visuals.
