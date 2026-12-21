# Evidence table

One row per claim about the original game. Every row gets a label. Reconstructed files cite these ids in their header.

Labels: CONFIRMED (read directly in recovered code or file data), INFERRED (follows from client behavior, reasoning in Notes), ASSUMED (no evidence, a design decision).

| ID | Claim | Source (file:line or instance path) | Label | Notes |
|---|---|---|---|---|
| E1 | Remote `ReplicatedStorage.Remotes.Attack` is a RemoteEvent | `ReplicatedStorage/Remotes/Attack` (ClassName in inventory) | CONFIRMED | |
| E2 | Client sends `comboIndex` (integer 1 to 3) | `StarterPlayerScripts/Combat.client.luau:48` | CONFIRMED | Argument is only ever 1, 2 or 3 at the call sites |
| E3 | Attack cooldown is 0.4 s | `StarterGui/Hud/AttackButton` script `:22` | INFERRED | Button disables for 0.4 s, server likely mirrors it |
| E4 | Player data is saved to a DataStore named `PlayerData` | none | ASSUMED | No client evidence of the store name |

Rules:

- Ids are stable. Never reuse an id. Mark withdrawn claims as `WITHDRAWN` in Notes instead of deleting the row.
- Source is a path a reader can open. For runtime observations, say how it was observed (live session, remote trace).
- INFERRED rows explain the inference in one sentence.
- ASSUMED rows say what would confirm or refute the assumption.
