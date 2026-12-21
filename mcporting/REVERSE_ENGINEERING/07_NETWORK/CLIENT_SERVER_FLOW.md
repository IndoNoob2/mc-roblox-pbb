# CLIENT-SERVER COMMUNICATION FLOWS (PHASE 6)

> **Verification Status:** `VERIFIED` — Every sequence diagram traces exact verified call chains across `Driver`, `Network`, `Misc`, `DataService`, `PlayerDataService`, `BattleEngine`, `TradeManager`, `PCService`, and `OwnerAdmin`.

---

## 1. Boot, Code Injection & Auth Handshake

```mermaid
sequenceDiagram
    participant C as Client (StarterPlayerScripts.Lunch + ReplicatedFirst.Loading)
    participant RS as ReplicatedStorage
    participant S as Server (Misc + Network + PlayerDataService)

    C->>RS: Remote.Launch:InvokeServer() [1-shot; 2nd call kicks]
    S->>S: Clone Driver + Utilities + Plugins + Assets + UsableItemsClient + BattleUtilities
    S-->>C: Parent Driver into player.PlayerGui & return ref
    C->>C: Require Driver -> install _p (local) + trap honeypot on Plugins module
    C->>RS: GET:InvokeServer('_gen')
    S->>S: Generate 20-char Ascii85 uid; store keys[player] = key
    S-->>C: Return authKey
    C->>RS: GET(authKey, 'PDS', 'getContinueScreenInfo')
    S-->>C: (hasSave, trainerName, badgeCount, dexCount)
    C->>RS: GET(authKey, 'PDS', 'continueGame')
    S-->>C: (true, etc)
    C->>RS: GET(authKey, 'DataRequest', {'Chunk', chunkId, isMobile})
    S->>S: Clone MapChunk into player.PlayerGui (Badge-6 gate on chunks 40/41/44)
    S-->>C: Return chunk metadata + PlayerGui clone ref
    C->>C: Move chunk -> workspace; POST(authKey, 'DataRequest', {'ChunkReceived', uid})
```

---

## 2. Turn-Based Battle Loop (`BattleFunction` & `BattleEvent`)

```mermaid
sequenceDiagram
    participant C as Client (Plugins.Battle + BattleGui + Battle.Actions)
    participant S as Server (BattleEngine + BattlePokemon + PlayerDataService)

    C->>S: GET('BattleFunction', 'new', {battleType, chunkId, trainerId/region})
    S->>S: Instantiate Battle + BattleSides + BattlePokemon; run BattleEngine:start()
    S-->>C: Return battleId + initial state
    loop Each Turn until Battle Ends
        S->>C: POST('BattleEvent', battleId, updatePacket) [Showdown pipe log + request JSON]
        C->>C: Battle.Actions replays animations, HP bars, cries, MoveAnimations (80 handlers)
        C->>C: BattleGui prompts Fight / Bag / Pokemon / Run
        C->>S: POST('BattleEvent', battleId, 'choose', sideId, decisionStr)
        S->>S: Validate move/switch/ball/mega -> sort priority & speed -> execute runEvent() hooks
    end
    S->>S: Award EXP, EVs, Prize Money / BP / ELO, Capture -> Party/PC, Evolution decisions
    S->>C: POST('BattleEvent', battleId, finalUpdate + win/lose + evolutionPrompt)
    C->>S: GET('PDS', 'makeDecision', decisionId, evolveYesNo / replaceMoveSlot)
    S-->>C: Updated party DTO + PDChanged
```

---

## 3. Atomic PC Session & Non-Atomic Trade Flow

```mermaid
sequenceDiagram
    participant C1 as Player 1 (Menu.PC / TradeGui)
    participant S as Server (PCService / TradeManager / PlayerDataService)
    participant C2 as Player 2 (TradeGui)

    Note over C1,S: PC SESSION (Batched Diff Commit)
    C1->>S: GET('PDS', 'openPC')
    S-->>C1: {id, party[], boxes[], boxNames, wallpapers, maxBoxes}
    C1->>S: GET('PDS', 'cPC', 'getSummary'/'nickname'/'nameBox'/'setWPaper'/'takeItem', ...)
    C1->>S: GET('PDS', 'closePC', sessionId, changes{m, h, cBox})
    S->>S: Validate unique moves/destinations, revert Sky Shaymin, apply heals (MISSING party healthy check!)
    S-->>C1: true + POST('PDChanged')

    Note over C1,C2: MULTIPLAYER TRADE (Dual Save Risk!)
    C1->>S: POST('TradeRequest', p1, p2)
    S->>C2: POST('TradeRequest', p1, p2)
    C1->>S: GET('TradeFunction', 'join') / POST('TradeEvent', offerSlots[1..4])
    C2->>S: POST('TradeEvent', offerSlots[1..4])
    C1->>S: POST('TradeEvent', 'ready') [5s lock is CLIENT-ONLY]
    C2->>S: POST('TradeEvent', 'ready')
    S->>S: performTrade() -> strip nicknames/stamps, swap mons, trigger trade evolutions
    S->>S: Save P1 DataStore -> Save P2 DataStore [if P2 fails, P1 DS NOT rolled back!]
    S->>S: Log TradeHistory DataStore
    S-->>C1: POST('TradeEvent', 'trade', animData)
    S-->>C2: POST('TradeEvent', 'trade', animData)
```

---

## 4. `OwnerAdmin` Dynamic UI & Command Execution Flow

```mermaid
sequenceDiagram
    participant C as Client (Menu.Options -> OwnerAdmin.ClientUI)
    participant S as Server (OwnerAdmin -> Permissions -> Validator -> Registry -> AuditLog)

    C->>S: GET('OwnerAdmin', 'hello')
    S->>S: Check player.UserId == 542926867 (exact integer; no Studio/CreatorId bypass)
    S-->>C: true (if owner) / false (button hidden)
    C->>S: GET('OwnerAdmin', 'getUI')
    S-->>C: Clone OwnerAdmin.ClientUI into PlayerGui
    C->>S: GET('OwnerAdmin', 'catalog')
    S-->>C: Full searchable species/moves/items/events/chunks/trainers catalog
    C->>S: GET('OwnerAdmin', 'exec', cmdId, params)
    S->>S: Re-check Permissions -> Validator (13 typed parsers) -> Registry handler -> AuditLog
    S->>C: POST('PDChanged' / 'eventCompleted' / 'SystemChat') + return {ok, message, clientAction?}
```
