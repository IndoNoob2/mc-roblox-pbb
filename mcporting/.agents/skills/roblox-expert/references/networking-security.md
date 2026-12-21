# Networking, security and data services

The server is the only trustworthy party. Read this for any remote, any data persistence, any anti-exploit work, or Server Authority.

## Contents

- Threat model
- Remote semantics
- Validation checklist and a handler template
- Rate limiting
- Network ownership and physics exploits
- Bandwidth
- Server Authority
- DataStore
- MemoryStore and MessagingService
- Player data pattern
- UNVERIFIED

## Threat model (VERIFIED, Roblox security tactics docs)

An exploiter can:

- Decompile any replicated LocalScript or ModuleScript, even ones that never run.
- Take network ownership of their character and unanchored parts, and change position and physics.
- Fire any remote with any arguments at any frequency. Only the implicit `Player` argument is trustworthy.
- Trigger `Touched` and `ProximityPrompt` at any range and rate.
- Modify the local DataModel and any locally running code.

Design flow for every action: receive input, validate that it is possible and permitted, execute, update authoritative state, replicate.

Per feature, ask: what is the worst outcome for any value a client can send? What happens at 1,000 calls per second? Can this be used to grief? What is the worst-case resource use? What is the minimum information that must reach the client?

The Device Trust API returns a trust level on join. Roblox takes no action on it, and it does not replace server validation.

## Remote semantics (VERIFIED, docs page `scripting/events/remote`)

**RemoteEvent**: asynchronous, one-way, reliable. Delivered in fire order, including across different RemoteEvent instances. Ordering applies to handler start, not finish. Excess client events are processed later, not dropped. With no handler connected, messages queue (bounded by count and memory), then are discarded with a "Remote event invocation error".

**RemoteFunction**: synchronous, two-way. One thread cannot have more than one invocation in flight. Only the last assigned callback runs. Ordering between RemoteFunction calls and RemoteEvent messages is not guaranteed. `InvokeClient` is hazardous: a client error is thrown on the server, a disconnect mid-call throws, and a client that returns nothing makes the server yield forever. Do not use it.

**UnreliableRemoteEvent**: no delivery or ordering guarantee. Payloads are dropped when lost, delayed by congestion, over 1,000 bytes, over the client throttle, or when no handler is connected (discarded immediately, not queued). Include a timestamp or sequence number and ignore older messages. Use it only for loss-tolerant, frequent data (cosmetic effects, position hints).

**Serialization**: allowed are Roblox objects (Enums, Instances) and Luau numbers, strings, booleans. Functions arrive as nil. Do not mix numeric and string keys. No nil at any index. Tables are copied and identity is lost. Metatables are lost. Instance keys become strings. Instances the receiver cannot see (in `ServerStorage`, or client-only parts) arrive as nil.

**Rate limit**: client-to-server messages share a rate limit across all remotes of each type. The numeric value is not published.

Replacement for `InvokeClient`:

```lua
-- server: ask, then wait for the reply or time out
local pending: { [string]: thread } = {}

local function ask(player: Player, payload: any, timeout: number): any?
	local id = HttpService:GenerateGUID(false)
	pending[id] = coroutine.running()
	askRemote:FireClient(player, id, payload)
	task.delay(timeout, function()
		local thread = pending[id]
		if thread then
			pending[id] = nil
			task.spawn(thread, nil)
		end
	end)
	return coroutine.yield()
end

replyRemote.OnServerEvent:Connect(function(player, id: unknown, answer: unknown)
	if typeof(id) ~= "string" then
		return
	end
	local thread = pending[id]
	if thread then
		pending[id] = nil
		task.spawn(thread, answer)
	end
end)
```

Treat the answer as untrusted input like any other. Also record which player a pending id belongs to and reject replies from others.

## Validation checklist

Per remote, on the server, in this order:

1. **Argument count and types**: `typeof(x) == "number"` and so on. Treat arguments as `unknown`.
2. **Numbers**: reject NaN (`x ~= x`), reject `math.huge`, clamp or reject out-of-range, require integers where integers are expected.
3. **Vectors and CFrames**: check each component is finite and within world bounds.
4. **Strings**: cap length, whitelist against known ids. Never use a client string as a table key into server data without checking it exists.
5. **Instances**: non-nil, right class, expected container, and the player is allowed to touch it (owns it, is near it).
6. **Player state**: character exists, humanoid alive, not stunned, not in a conflicting state.
7. **Cooldown** from the server clock (`os.clock()` on the server). Never from a client timestamp.
8. **Rate limit** per player per remote.
9. **Distance and line of sight** against server-known positions.
10. **Then act.** The server computes the result. The client only sent intent.

Never accept client-reported damage, hit results, kills, currency amounts, prices or positions as truth.

### Handler template

```lua
--!strict
local Players = game:GetService("Players")

local Cooldowns = require(script.Parent.Cooldowns)

local MAX_USE_DISTANCE = 12 -- studs, server-side value

local function isFinite(n: number): boolean
	return n == n and n > -math.huge and n < math.huge
end

useItemRemote.OnServerEvent:Connect(function(player: Player, itemId: unknown, targetPosition: unknown)
	if typeof(itemId) ~= "string" or #itemId > 32 then
		return
	end
	if typeof(targetPosition) ~= "Vector3" or not (isFinite(targetPosition.X) and isFinite(targetPosition.Y) and isFinite(targetPosition.Z)) then
		return
	end

	local item = ItemDefinitions[itemId]
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not item or not root then
		return
	end

	if (root.Position - targetPosition).Magnitude > MAX_USE_DISTANCE then
		return
	end
	if not Cooldowns.tryUse(player, "item:" .. itemId, item.cooldown) then
		return
	end

	-- the server decides what happens
end)
```

## Rate limiting (CONVENTION)

A token bucket per (player, remote). Refill with the server clock. Drop silently or log on small overflow, kick on sustained abuse. Clear on `PlayerRemoving`.

```lua
--!strict
local RateLimiter = {}

type Bucket = { tokens: number, last: number }
local buckets: { [Player]: { [string]: Bucket } } = {}

function RateLimiter.allow(player: Player, key: string, perSecond: number, burst: number): boolean
	local now = os.clock()
	local playerBuckets = buckets[player]
	if not playerBuckets then
		playerBuckets = {}
		buckets[player] = playerBuckets
	end

	local bucket = playerBuckets[key]
	if not bucket then
		bucket = { tokens = burst, last = now }
		playerBuckets[key] = bucket
	end

	bucket.tokens = math.min(burst, bucket.tokens + (now - bucket.last) * perSecond)
	bucket.last = now
	if bucket.tokens < 1 then
		return false
	end
	bucket.tokens -= 1
	return true
end

game:GetService("Players").PlayerRemoving:Connect(function(player)
	buckets[player] = nil
end)

return RateLimiter
```

Pick the rates from the real maximum a legitimate player can produce plus headroom. Document the numbers in a comment.

## Network ownership and physics exploits (VERIFIED)

- The server cannot verify the physics of client-owned parts. `Touched` can fire on a client-owned part even when the server sees no contact.
- `BasePart:SetNetworkOwner(nil)` gives the server ownership. Anchored parts are always server-owned. `GetNetworkOwner`, `SetNetworkOwnershipAuto`, `CanSetNetworkOwnership` also exist. Ownership of one assembly in an unanchored mechanism applies to the whole mechanism.
- Server ownership can make physics jittery for the nearby player. Use it for things that matter (projectiles, pickups, NPCs), not everywhere.

CONVENTION (no primary source read): sanity-check movement (speed over dt, vertical delta, ground raycast), use collision groups to limit noclip abuse, anchor or server-own critical parts.

## Bandwidth (CONVENTION)

- Send intent and ids, not objects. Batch small events. Send deltas.
- Use attributes for low-frequency state that many clients need.
- Cosmetic effects: one small server event, played locally by each client (see `vfx.md`). `UnreliableRemoteEvent` for loss-tolerant cosmetic or hint data.
- Never fire a remote per frame for something that can be derived on the other side.
- Community buffer libraries (Packet, ByteNet) exist. Reach for them only when profiling shows network cost.

## Server Authority (VERIFIED, released 9 July 2026, opt-in)

- Enable with `Workspace.AuthorityMode = Server`. This also turns on NextGenerationReplication, PlayerScriptsUseInputActionSystem, UseFixedSimulation, StreamingEnabled and `SignalBehavior = Deferred`.
- The engine predicts on the client, rolls back and resimulates on misprediction. Control with `RunService:SetPredictionMode()` and inspect with `GetPredictionStatus()`.
- Custom simulation logic lives in a ReplicatedStorage ModuleScript run through `RunService:BindToSimulation()`.
- Inside simulation code: use `time()`, not `tick`, `os.time` or `os.clock`. Use Input Actions, not UserInputService. Keep gameplay state in attributes written only inside bound functions (the first 64 attributes per instance, names up to 50 characters, string values up to 50 characters). No `Destroy` and no `Parent` changes.
- Cosmetics (sounds, particles) go in RenderStepped-time code and must be safe to undo on misprediction.
- Remotes are not synchronized with the simulation timeline.
- `Player:GetCameraState()` returns CFrame, FieldOfView and ViewportSize.
- Animation: `LoadAnimation`, `Play`, `Stop`, `AdjustSpeed`, `TimePosition` have simulation access. Do not cache `AnimationTrack` references. Look tracks up with `GetTrackByAnimationId` each frame.
- Templates exist for Racing, Soccer and Laser Tag.
- Tool support is contradictory between the docs page (partial) and the release post (included). UNVERIFIED.
- The claim of "eight active animation tracks per Animator" from the release post is UNVERIFIED.

If the project does not use Server Authority, do not introduce it unprompted. For non-Server-Authority combat see `combat-gameplay.md`.

## DataStore (VERIFIED, docs pages `cloud-services/data-stores/*`)

Limits: store name, key and scope are at most 50 characters each. A value is at most 4,194,304 characters serialized. Metadata key 50, metadata value 250, metadata total 300 characters. Per key: 25 MB/min read and 4 MB/min write. Total storage: 500 MB plus 1 MB times lifetime users.

Per-minute request budgets (experience level): Read 300 + CCU x 40, Write 300 + CCU x 20, List 300 + CCU x 2, Remove 300 + CCU x 40. Server defaults: Read 60 + players x 40, Write 60 + players x 40, List 5 + players x 2, Remove 60 + players x 40. Queues hold 30 requests each; overflow produces errors 301 to 306. OrderedDataStore: `PageSize` 1 to 100, integer values only, no versioning or metadata.

Rules:

- `SetAsync` overwrites without reading and can cause cross-server inconsistency. Use `UpdateAsync` for anything read-modify-write. Its callback cannot yield, and returning nil cancels the write. `IncrementAsync` for counters.
- Supply metadata and `userIds` on writes, or existing values are lost.
- Every call in `pcall`. Retry with capped exponential backoff and jitter. Do not retry invalid requests. Process retries for the same key in order. A failed call does not prove the write did not happen.
- Cache player data in memory. Save periodically, on leave, at purchases and on shutdown. Keep autosave shorter than the session-lock expiry (the sample uses 180 s). Stagger recurring requests.
- Data stores are server-only. Do not enable Studio API access on a live game.
- `BatchGetAsync` costs one read per key.

```lua
local function saveWithRetry(store: DataStore, key: string, transform: (any) -> any): boolean
	for attempt = 1, 5 do
		local ok, err = pcall(function()
			store:UpdateAsync(key, transform)
		end)
		if ok then
			return true
		end
		warn(`DataStore save failed for {key} (attempt {attempt}): {err}`)
		task.wait(math.min(2 ^ attempt, 30) + math.random())
	end
	return false
end
```

## MemoryStore and MessagingService (VERIFIED)

MemoryStore structures: SortedMap, Queue, HashMap. Memory quota 64 KB + 1.2 KB x users. Request quota 1,000 + 120 x CCU units per minute. At most 1,000,000 items per sorted map or queue, 100 MB per structure, 100,000 units per minute per structure. Item value at most 32 KB. TTL 0 to 3,888,000 seconds (45 days), default 45 days. Partition throttle figures in the docs are estimates subject to change.

MessagingService: message size 1,024 characters. Topic length 80 characters. Sent per game server 600 + 240 x players per minute. Received per topic 40 + 80 x servers per minute. Received for the whole game 400 + 200 x servers per minute. Subscriptions per server 20 + 8 x players. Subscribe requests per server 240 per minute. `PublishAsync` and `SubscribeAsync` yield. Open Cloud can only reach live servers. Delivery guarantees are not documented in what I read, so treat messages as best-effort.

## Player data pattern

ProfileStore (community, Apache-2.0) gives session locking, auto-save and caching (`:StartSessionAsync()`, `Profile.Data`). It is not meant for leaderboards or global state. ProfileService is superseded. For a small game with simple data, a hand-written `UpdateAsync` flow is acceptable. Do not roll your own session locking unless there is a reason.

Rules of thumb: the server owns data. Load on join, kick if loading fails after retries, release on leave. Never let the client tell the server what its data is.

Secrets, webhook URLs, loot tables, prices and anti-cheat thresholds live in server modules. `game:BindToClose` should save all player data (CONVENTION).

## UNVERIFIED: check before relying on it

- Numeric client-to-server rate limit, queue size and maximum remote payload size. Bindable event and function semantics. Whether any remote type exists beyond UnreliableRemoteEvent.
- Server Authority Tool support and the eight-track limit. Remote ordering relative to property and attribute updates beyond "not guaranteed".
- Official movement-validation and physics-exploit pages. Hyperion first-party description. Any Roblox rate-limiting API. Official lag-compensation guidance.
- MessagingService delivery guarantees. TeleportService data size limit and security statement (forum threads say clients can modify teleport data; not read in full). Session locking in the raw DataStore API. MemoryStore key length limit. HttpService secrets store. `WaitForChild` timeout behavior.
