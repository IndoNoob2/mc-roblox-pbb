# Reconstruction ledger

One block per reconstructed file. Referenced from each file's `--!RECONSTRUCTED` header.

Header every reconstructed file must start with:

```lua
--!RECONSTRUCTED: not original source. Evidence: E1, E2, E3. Confidence: INFERRED. See docs/ledger.md
```

Confidence is the lowest label that the file depends on for its core behavior.

## Template

```
File:          src/server_reconstructed/<Name>.server.luau
Purpose:       <one sentence>
Remotes:       <list, with link to the contract blocks>
State written: <attributes, tables, DataStore keys>
Evidence:      <ids>
Confidence:    CONFIRMED | INFERRED | ASSUMED
Assumed values:
  - <constant>: <value>  (why, what would refute it)
Open questions:
  - <...>
Test coverage:
  - <stub client case names>
Status:        draft | tested | superseded
```

## Example

```
File:          src/server_reconstructed/Combat.server.luau
Purpose:       Validates attack requests, runs hit detection, applies damage
Remotes:       Attack (client -> server), HitConfirm (server -> client)
State written: character attribute "Attacking", Humanoid.Health
Evidence:      E1, E2, E3
Confidence:    INFERRED
Assumed values:
  - ATTACK_COOLDOWN: 0.4  (client button timer, E3; refuted if the original client allows faster input)
  - HIT_RANGE: 6 studs  (ASSUMED, no evidence; tune by playtest)
Open questions:
  - Original damage formula unknown. Using Shared/Damage.compute, which exists on the client (CONFIRMED).
Test coverage:
  - attack_valid, attack_nan, attack_out_of_range, attack_spam, attack_while_stunned
Status:        draft
```

Rules:

- Update the ledger in the same change as the code.
- Never remove an ASSUMED value without evidence or a recorded decision.
- Never describe a reconstructed file as original source, in comments, commit messages or reports.
