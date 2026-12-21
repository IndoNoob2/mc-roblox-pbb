# Animation and rigs

Priorities resolve per joint, and R15 avatars no longer use Motor6D. Read this before loading, playing, blending or authoring animation, or touching rig joints.

## Contents

- Where to load and play
- Priorities and blending
- Markers
- Code samples
- Rigs and joints (Avatar Joint Upgrade)
- IK
- Animation Graph Editor
- Ragdoll
- Principles for combat animation
- Performance
- UNVERIFIED

## Where to load and play (VERIFIED, Animator and Humanoid yaml)

- A Humanoid character needs an `Animator`. Rigs without a Humanoid need an `AnimationController` that contains an Animator.
- `Humanoid:LoadAnimation` is deprecated. Use `Animator:LoadAnimation(animation)`.
- The Animator must be in the Workspace first, or loading errors.
- `LoadAnimation` always creates a **new** track. To reuse one, look it up with `Animator:GetTrackByAnimationId(id)`, or cache the track you loaded.
- Replication: for a player's character, animations started on that player's client replicate to the server and other clients. For anything else (NPCs, non-player models) load and play on the server. The Animator must be created on the server and replicated.
- `Animator:LoadAnimation` on an Animator in a model the client network-owns also loads on the server.
- Other members: `GetPlayingAnimationTracks()` (includes fading and paused tracks), `AnimationPlayed`, `StepAnimations(dt)`, `ApplyJointVelocities(motors)`, `EvaluationThrottled`, `PreferLodEnabled`.
- Default character animations are replaced through the `Animate` script (run, walk, jump, idle x2, fall, swim, swim idle, climb). Multiple animations per state are chosen by weight.

## AnimationTrack (VERIFIED)

Properties: `Animation`, `IsPlaying`, `Length` (read-only), `Looped`, `Priority` (settable), `Speed` (read-only; change with `AdjustSpeed`), `TimePosition` (writable), `WeightCurrent`, `WeightTarget` (read-only).

Methods: `Play(fadeTime = 0.1, weight = 1, speed = 1)`, `Stop(fadeTime = 0.1)`, `AdjustSpeed(speed = 1)`, `AdjustWeight(weight = 1, fadeTime = 0.1)`, `GetMarkerReachedSignal(name)`, `GetTimeOfKeyframe(name)`, `SetParameter(key, value)`, `GetParameter`, `GetParameterDefaults`.

Events: `DidLoop`, `Ended` (after the fade-out completes), `Stopped` (when it stops), and `KeyframeReached` (deprecated; use markers).

Weights are floats. Never compare them with `==`.

## Priorities and blending (VERIFIED)

`Enum.AnimationPriority`, highest to lowest: `Action4`, `Action3`, `Action2`, `Action`, `Movement`, `Idle`, `Core`.

- Tracks that affect the same joint are evaluated from high priority to low, **per joint**, until the summed weight reaches 1.0. Lower priorities are then not evaluated for that joint.
- Same-priority tracks blend proportionally to weight (normalized if the sum exceeds 1).
- Default character animations (including catalog bundles) play at `Core`.
- Docs recommend `Idle` for idles, `Movement` for walk, run, swim and climb, `Action` for actions that override idle and locomotion.
- A weight-1 track masks lower priorities only on the joints it animates. An upper-body-only attack does not stop the legs from walking.
- The docs say priority is usually more suitable than blending by weight.
- **Always use enum names, never numbers.** The enum file gives `Core` the value 1000 even though it is the lowest priority, so numeric comparison gives the wrong order.

Defaults for a combat project (CONVENTION): idle at `Idle`, locomotion at `Movement`, attacks, blocks and dodges at `Action`, `Action2` for hit reactions that must override attacks, `Action4` for stuns and deaths.

## Markers (VERIFIED API, CONVENTION use)

Author named markers in the Animation Editor, connect with `track:GetMarkerReachedSignal("Name")`. Use markers for hit windows, VFX and sounds. Do not use `KeyframeReached`, and do not time effects with `task.wait`.

Whether marker events fire on machines that do not own the animation is UNVERIFIED. Track replication itself is verified. For server-side hit windows, either play the animation on the server (NPCs), or have the owning client report the phase and have the server validate against its own timing.

## Code samples

Load once, reuse, and drive a hit window from markers:

```lua
--!strict
local Players = game:GetService("Players")

local animator: Animator
local tracks: { [string]: AnimationTrack } = {}

local function loadTrack(name: string, animationId: string, priority: Enum.AnimationPriority): AnimationTrack
	local animation = Instance.new("Animation")
	animation.AnimationId = animationId
	local track = animator:LoadAnimation(animation)
	track.Priority = priority
	tracks[name] = track
	return track
end

local function playSlash(onHitStart: () -> (), onHitEnd: () -> ())
	local track = tracks.slash1
	local startConnection = track:GetMarkerReachedSignal("HitStart"):Connect(onHitStart)
	local endConnection = track:GetMarkerReachedSignal("HitEnd"):Connect(onHitEnd)

	track.Stopped:Once(function()
		startConnection:Disconnect()
		endConnection:Disconnect()
	end)
	track:Play(0.05)
end
```

Do the marker connections once per track when the track is created, if the callbacks do not change. The version above reconnects per play so each swing gets its own callbacks. Choose one and be consistent.

Hit-stop:

```lua
local function hitStop(track: AnimationTrack, duration: number)
	track:AdjustSpeed(0.05)
	task.delay(duration, function()
		if track.IsPlaying then
			track:AdjustSpeed(1)
		end
	end)
end
```

(`Speed` is read-only. Use `AdjustSpeed`.)

Preload before first use (VERIFIED: `ContentProvider:PreloadAsync` yields until assets for the given Instances load and logs failures instead of erroring). Using it with Animation instances specifically is UNVERIFIED. Test that the first play is smooth.

## Rigs and joints: Avatar Joint Upgrade (VERIFIED)

When `StarterPlayer.AvatarJointUpgrade` is enabled (default for new experiences), R15 avatars spawn with `AnimationConstraint` and `BallSocketConstraint` instead of `Motor6D`.

- `FindFirstChildOfClass("Motor6D")` and `IsA("Motor6D")` will not find joints on upgraded characters.
- `AnimationConstraint` is kinematic by default (`IsKinematic = true`) or force-based (`MaxForce`, `MaxTorque`). `C0`, `C1`, `Part0`, `Part1` are read-only aliases. Do not modify `RigAttachment.CFrame` directly.
- Layer procedural animation by multiplying into `Transform` in `RunService.PreSimulation`.
- Find a joint with `FindFirstChildWhichIsA("AnimationConstraint")`, and fall back to `Motor6D` for legacy rigs.
- `Motor6D.Transform` remains right for non-avatar mechanical rigs. For procedural animation, write `Transform`, not `C0` or `C1`.
- R6: 6 limb parts, Head must attach to Torso or the Humanoid dies. R15: 15 parts, Head attaches to UpperTorso.

```lua
local function findJoint(character: Model, partName: string): Instance?
	local part = character:FindFirstChild(partName)
	if not part then
		return nil
	end
	return part:FindFirstChildWhichIsA("AnimationConstraint") or part:FindFirstChildWhichIsA("Motor6D")
end
```

Both classes have `Transform`, so code that only sets `Transform` works on either. A cast is needed to satisfy the type checker.

## IK (VERIFIED, IKControl yaml)

`IKControl` must be a child of a Humanoid or AnimationController that has an Animator. Required: `Type`, `EndEffector`, `Target`, `ChainRoot`. `Type` is `Enum.IKControlType`: `Transform` (default, full 6-DoF), `Position`, `Rotation`, `LookAt`. `Weight` 0..1 (default 1), `Pole` (default nil), `Offset` (CFrame), `SmoothTime` (default 0.05; 0 disables), `Priority` (higher is solved later). Useful reads: `GetChainCount`, `GetChainLength`, `GetNodeWorldCFrame(index)`, `GetSmoothedFinalTarget`.

Use cases: foot placement on slopes, hands on weapons, head look-at. Behavior on AnimationConstraint-based rigs is UNVERIFIED, so test.

## Animation Graph Editor (VERIFIED docs, status UNVERIFIED)

Studio, Avatar tab. Node-based blend trees saved as an `AnimationGraphDefinition` asset. Load onto an Animator like a normal animation and drive parameters with `AnimationTrack:SetParameter`. Replication depends on `Workspace.AuthorityMode`. Beta or GA status is unconfirmed.

## Ragdoll

- `Enum.HumanoidStateType.Ragdoll` is deprecated. The Humanoid applies no force in that state and never leaves it on its own.
- Manual ragdoll (CONVENTION, no official recipe found): on death or hit, disable the joints that drive limbs (`AnimationConstraint` or `Motor6D`), enable `BallSocketConstraint`s with limits (`LimitsEnabled`, `UpperAngle`, `TwistLimitsEnabled`, `TwistLowerAngle`, `TwistUpperAngle`), set the Humanoid to `Physics` state, and restore on recovery.
- AvatarJointUpgrade enables fully simulated limbs and powered ragdolls (per the docs). Check what the project's rig already provides before building one.
- Network ownership affects ragdolls. DevForum threads describe ragdolls falling through the ground when ownership changes. Decide who owns the ragdolled character, keep it stable, and test with a real client.
- `BreakJointsOnDeath` defaults to true, `RequiresNeck` to true.

## Principles for combat animation

- Anticipation, follow-through, timing, weight and impact. A good attack has a readable wind-up, a fast active phase, and a recovery that carries weight.
- Responsiveness first: the first active frame should come quickly after input, and animations should be cancellable where the design allows.
- Keep the animation and the hitbox on the same timeline by using markers. Do not tune a hitbox separately from the animation.
- Blend in and out with short fade times (0.05 to 0.15 s) for attacks, longer for locomotion.
- Avoid robotic motion: vary combo animations, use easing in the keyframes, add small procedural offsets (breathing, head look-at).
- Combo chains: separate animations per hit, same priority, each stopped when the next starts.

## Performance (VERIFIED, improve-performance docs)

Use `AnimationController` for static NPCs. Create Animators on the client for NPCs and animate only the nearby ones. Disable unused Humanoid states. Update `Motor6D.Transform` instead of C0 or C1.

## UNVERIFIED: check before relying on it

- The "eight active tracks per Animator" limit (a Server Authority known issue in one post) and any general track limit.
- `PreloadAsync` with Animation instances or `AnimationClipProvider` preloading. R6 versus R15 animation differences beyond joints. Easing styles in the Animation Editor, curve editor, Moon Animator.
- Marker events on non-owner machines. Which side should play combat animations for best results.
- IKControl on AnimationConstraint rigs. Animation Graph Editor status. Exact release dates of the Avatar Joint Upgrade phases.
- An official ragdoll recipe for converting Motor6D rigs. Whether `ChangeState(Physics)` is enough by itself.
