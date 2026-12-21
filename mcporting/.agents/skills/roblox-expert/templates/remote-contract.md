# Remote contract

One block per remote. Write this before the handler code. Names, argument order and reply shapes must match what the original client already does.

```
Remote:        ReplicatedStorage.Remotes.<Name>
Class:         RemoteEvent | RemoteFunction | UnreliableRemoteEvent
Direction:     client -> server | server -> client | server -> all clients
Call sites:    <file:line>, <file:line>
Evidence:      E2, E3

Arguments (client -> server), in order:
  1. <name>: <type>   <allowed range or whitelist>   [CONFIRMED|INFERRED|ASSUMED]
  2. ...

Server validation:
  - types and ranges as above (reject NaN and math.huge)
  - player state: <alive, not stunned, ...>
  - cooldown: <seconds>   [label]
  - rate limit: <per second, burst>   [label]
  - distance / ownership checks: <...>

Server effects:
  - state written: <attributes, tables, data>
  - replication back: <remote or attribute the client listens to, payload shape>

Reply (if any):
  - channel: <remote>
  - payload: <shape>
  - client behavior on rejection: <what the original client does when nothing comes back>

Open questions:
  - <what is unknown and how it could be confirmed>
```

Example:

```
Remote:        ReplicatedStorage.Remotes.Attack
Class:         RemoteEvent
Direction:     client -> server
Call sites:    StarterPlayerScripts/Combat.client.luau:48
Evidence:      E1, E2, E3

Arguments (client -> server), in order:
  1. comboIndex: number   integer 1..3   [CONFIRMED]

Server validation:
  - reject non-integers, NaN, values outside 1..3
  - player alive and not stunned
  - cooldown 0.4 s   [INFERRED, E3]
  - rate limit 5/s, burst 3   [ASSUMED]

Server effects:
  - sets attribute "Attacking" = true on the character for the animation length   [INFERRED]
  - runs server hit detection, applies damage using Shared/Damage

Reply:
  - channel: Remotes.HitConfirm (FireClient)
  - payload: { targetId: number, damage: number }   [CONFIRMED, client handler at HudController.client.luau:90]
  - client behavior on rejection: plays the swing locally and shows nothing else

Open questions:
  - Does the original server cancel the swing on stun? Not visible from the client.
```
