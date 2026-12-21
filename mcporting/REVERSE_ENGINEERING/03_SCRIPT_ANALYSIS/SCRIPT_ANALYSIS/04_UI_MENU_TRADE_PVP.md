# D4 Technical Reverse Engineering Dossier: UI, Menus, Inventory/Bag, PC Storage, Pokédex, Shop/BPShop, Ro-Powers, RTD, TrainerCard, Map, MovesOutsideBattle, Trade & PVP Multiplayer

- **Target Place**: `Pengujian Beta` (`placeId: 96084932696793`, Pokémon Brick Bronze fork)
- **Scope**: Partition `D4_UI_MENU_TRADE_PVP` (**30 scripts** listed in `script_partition.json:226-257`; prompt noted 32 — see Section 8 for exact count reconciliation and 20 cross-referenced server/data companion scripts inspected for ground-truth verification).
- **Evidence Standard**: Static code inspection only. Every technical claim carries an explicit confidence tag (`VERIFIED` / `PARTIALLY VERIFIED` / `INFERRED` / `UNKNOWN` / `NOT FOUND`) and cites `FullScriptPath` + `function/scope` + line range.

---

## 1. UI Framework & Procedural GUI Architecture

### 1.1 Why `StarterGui` Only Contains Two Tiny `ScreenGui`s `[VERIFIED]`
`StarterGui` is intentionally near-empty because the entire client runtime and UI tree are injected dynamically into `player.PlayerGui` after the client requests launch:

1. **Server Injection (`ServerScriptService.ServerModules.Misc`, `0054.luau:66-83`, `Remote.Launch.OnServerInvoke`) `[VERIFIED]`**:
   - Clones `ServerStorage.Driver` into `player.PlayerGui`, populates it with cloned `ServerStorage.Utilities`, `ServerStorage.Plugins`, `ServerStorage.src.Assets`, `ServerStorage.src.UsableItemsClient` (renamed to `UsableItems` under `Plugins.Menu.Bag`), and `ServerStorage.src.BattleUtilities`, then returns `Driver` to the client (`StarterPlayerScripts.Lunch`).
2. **Procedural 5-Layer `ScreenGui` Construction (`ServerStorage.Utilities`, `0090.luau:95-128`, module init + `Utilities:layerGuis`) `[VERIFIED]`**:
   - On require, `Utilities` constructs five `ScreenGui` containers inside `player.PlayerGui`:
     - `BackGui` (`Utilities.backGui`, `DisplayOrder` / child layering lowest) — used by `Menu.PC` background, map overlays, behind-menu backdrops.
     - `MainGui` (`Utilities.gui`) — primary container for `Plugins.Menu`, Bag, Shop, BPShop, Pokédex, Party, TrainerCard, RoPowers, RTD, TradeGui, PVP, PlayerList. Also houses `FadeGui` (`Frame`, `ZIndex = 10`, covers `UDim2.new(0, 0, 0, -topInset)` to `UDim2.new(1, 0, 1, topInset + 20)`, `0090.luau:104-114`).
     - `FrontGui` (`Utilities.frontGui`) — highest priority overlays (`bpAwarded` toast, `Driver` shutdown banner, `promptTextInput` modal, confirmations, battle fade).
     - `SoundContainer` (`Utilities.soundContainer`) — client audio playback parent.
     - `SimulatedCoreGui` (`Utilities.simulatedCoreGui`) — custom replacement layer for disabled Roblox CoreGuis (e.g. `Plugins.PlayerList`).
   - `ServerStorage.Driver` (`0610.luau:205`) invokes `Utilities:layerGuis()` (`0090.luau:121-128`), which reparents these `ScreenGui`s in exact order (`BackGui`, `MainGui`, `FrontGui`, `SimulatedCoreGui`) to enforce Z-ordering without relying on `DisplayOrder`.
3. **The Two Legacy/Auxiliary `StarterGui` Scripts `[VERIFIED]`**:
   - `StarterGui.ScreenGui.Frame.Work` (`0693.luau:1-34`): A standalone legacy shutdown countdown banner listening to `ReplicatedStorage.Remote.ShuttingDownEvent.OnClientEvent(reason)` (`L6`). It creates `NumberValue` `ReplicatedStorage.TimeLeftForShut = 200` (`L10-12`), prints `reason` into `Frame.Reason`, toggles `ScreenGui.Enabled = true`, and runs an infinite `while true do wait(1) ... end` countdown in `Frame.TextLabel3` (`L15-31`).
   - **Duplicate Shutdown Mechanism (`ServerStorage.Driver`, `0610.luau:296-373`) `[VERIFIED]`**: `Driver` separately binds `Network:bindEvent('ShutdownEvent', ...)` and builds a procedural orange/black banner on `Utilities.frontGui` that shows center-screen for 5 seconds, then tweens to a compact corner timer. Both shutdown banners coexist in the codebase.

### 1.2 Core Procedural UI Primitives `[VERIFIED]`

| Module / Utility | Script & Lines | Purpose & Rendering Mechanics | Notable Details / Bugs |
|---|---|---|---|
| `Utilities.Create` | `ServerStorage.Utilities` (`0090.luau:251-270`) | Curried declarative instance factory: `Create 'Frame' { props..., child1, child2, EventName = fn }`. Integer keys parent children; function values connect Roblox events; string keys assign properties. | Foundation of every client GUI in the game. |
| `Utilities.Write` | `ServerStorage.Utilities` (`0090.luau:173-181`) | Wraps `FontDisplayService:Write` using custom sprite-sheet bitmap font `Avenir` (`0093-0095.luau`). | Enables custom escape glyphs: `[e']` (`é`), `[$]` (Pokédollar `₽`), `[M]`/`[F]` (gender symbols), `[p][k]`/`[m][n]` ligatures. |
| `Utilities.Tween` | `ServerStorage.Utilities` (`0090.luau:437-490`) | Custom per-frame tween engine running on `RunService.RenderStepped` (or `BindToRenderStep` when `priority` is passed) with `Utilities.Timing` curves (`easeOutCubic`, `easeInCubic`, `cubicBezier`, `sineBack`). | Does NOT use Roblox `TweenService`; every animation callback receives `alpha ∈ [0, 1]`. |
| `Utilities.promptTextInput` | `ServerStorage.Utilities` (`0090.luau:925-1112`) | Modernized text-input modal using native `UICorner` (`Color3.fromRGB(30, 33, 42)`), `UIStroke`, live character filter + `maxLength` clamping, empty-submit red flash (`110, 45, 55`), and auto `CaptureFocus()`. | Fork modernization replacing legacy PBB text prompts; used by `Menu.TrainerCard` (rename trainer) and `Menu.PC` (rename box). |
| `Plugins.RoundedFrame` | `ServerStorage.Plugins.RoundedFrame` (`0624.luau:1-389`) | Pre-`UICorner` 6-part rounded rectangle (`CornerTopLeft/Right/BottomLeft/Right` using `rbxasset://textures/WhiteCircle.png` + `BackgroundTall` + `BackgroundWide`). Default `CornerRadius = isPhone() and 5 or 10` (`L13`). Supports `Button = true` (`ImageButton`), `Style = 'HorizontalBar'` (auto-pill radius = `AbsoluteSize.Y/2`, `L114-136`), and `setupFillbar(colors, border, ratio)` (`L280-338`) + `setFillbarRatio(toRatio, animated, fn)` (`L339-356`). | `'gyr'` fillbar color scheme transitions Green (`> 0.5`) → Yellow (`<= 0.5`) → Red (`<= 0.2`) (`L304-312`). Animated fillbar uses `cubicBezier` with duration `t = |delta| * 1.5`. Self-cleans listeners on `AncestryChanged`/`ChildRemoved` (`L240-265`). |
| `Plugins.ToggleButton` | `ServerStorage.Plugins.ToggleButton` (`0652.luau:1-264`) | 2.5:1 aspect pill toggle built from `RoundedFrame` + draggable thumb with 4 vertical grip lines + check/X sprite icons (`rbxassetid://341227219`). Supports both tap (`< 0.15s` inverts value, `L95-97`) and drag (`MouseButton1` & `Touch` handled in `UserInputService.InputEnded`, `L113-117`). | Smoothly lerps background color between gray `{127,127,127}` and green `{124,186,99}` (`L137-155`). Fires `ValueChanged` Signal (`L240`). |
| `Plugins.AnimatedSprite` | `ServerStorage.Plugins.AnimatedSprite` (`0615.luau:1-194`) | v3.3 spritesheet animator driven by `RunService.Stepped` (`speed = 0.03` default, `border = 1`). Lazily builds `frameData` on first `:Play(speed)` (`L66-123`). | When `#sheets > 1`, creates a 1×1px `ImageTransparency = 0.9` prefetch `cache` ImageLabel (`L35-46`) to prevent multi-sheet flicker (comment notes Mega Charizard Y). Auto-destroys itself if `not sl.Parent` inside `UpdateFrame` (`L145-148`). |
| `Plugins.Dragger` | `ServerStorage.Plugins.Dragger` (`0665.luau:1-84`) | Generic pointer gesture recognizer separating clicks from drags via `clickThreshold = 0.03 * gui.AbsoluteSize.Y` (`L56`). Emits `onDragBegin`, `onDragMove`, `onDragEnd`, `onClick`. | **BUG (`L7-11`)**: `UserInputService.InputEnded` ONLY checks `Enum.UserInputType.MouseButton1` — `Touch` release is never handled, breaking `Dragger` on mobile/touchscreens (affects `TradeGui` offer dragging). |

### 1.3 Complete Screen Navigation Graph `[VERIFIED]`

```mermaid
flowchart TD
    HUD["Overworld HUD (MainGui)<br/>Collapsed Menu Tab (left edge)<br/>PlayerList (top-right, non-phone)<br/>Hoverboard / RunningShoes / Repel"]

    HUD -->|"Click MENU tab<br/>(Menu:open, 0633.luau:259)"| MAIN["Main Menu Drawer (Left)<br/>rbxassetid://5412069984<br/>6 Buttons + Embedded RTD Tab"]

    MAIN -->|"Pokemon (if not newGameFlag)"| PARTY["Party Screen (6 Slots)<br/>Menu.party:open (0633.luau:1174)"]
    MAIN -->|"ook[e']dex (typo! if not newGameFlag)"| DEX["Pokédex Grid (738 max)<br/>Menu.pokedex:open (0639.luau:464)"]
    MAIN -->|"Bag"| BAG["Inventory / Bag (6 Tabs)<br/>Menu.bag:open (0635.luau:1264)"]
    MAIN -->|"Trainer Name"| TCARD["Trainer Card<br/>Menu.card:open (0642.luau:258)"]
    MAIN -->|"Save"| SAVE["Save Confirmation Modal<br/>NPCChat [y/n] -> PDS.saveGame<br/>(0633.luau:546-573)"]
    MAIN -->|"Options"| OPTS["Options Menu<br/>Menu.options:open (0636.luau:210)"]
    MAIN -->|"Embedded RTD Button<br/>(post-ReceivedRTD)"| RTD["RTD Modal (Adventure / Colosseum /<br/>Trade Resort / Player Search)<br/>Menu.rtd:open (0640.luau:530)"]

    PARTY -->|"Click Slot -> Summary"| SUMM["Pokémon Summary<br/>Stats / Bio / Held Item / Egg Watch<br/>(0633.luau:1276)"]
    SUMM -->|"Moves Tab"| MOVES["Moves Slide-Out Drawer<br/>(Reordering Disabled, 0633.luau:2022)"]
    SUMM -->|"Stats / Effort Button"| EVIV["Hexagonal EV/Base Radar<br/>+ IV Table (StatViewer GP)<br/>(0633.luau:2191)"]
    PARTY -->|"Click Slot -> Fly<br/>(Badge 4 + outdoors)"| MAP["Roria Fly Map (14 Towns)<br/>Menu.map:fly (0643.luau:211)"]

    RTD -->|"RO-Powers Side Tab"| ROPOW["RO-Powers Shop & Timers<br/>7 Groups (6 Active), Lv 1-2<br/>Menu.ropowers:open (0641.luau:626)"]

    TCARD -->|"Edit Pencil"| RENAME["promptTextInput Modal<br/>Max 16 chars (0642.luau:74)"]

    OPTS -->|"Owner Admin Button<br/>(OwnerAdmin:hello == true)"| OADMIN["OwnerAdmin ClientUI<br/>Dynamic Server-Cloned Module<br/>(0636.luau:467-491, 0066.luau:58)"]

    %% World / Context-Triggered Menus
    WORLD_PC["Overworld PC Terminal<br/>(PokeCenter)"] -->|"Interact"| PC["PC Storage (8 or 50 Boxes)<br/>Menu.pc:open (0638.luau:837)"]
    PC -->|"Right/Click Pokemon -> Summary"| SUMM
    PC -->|"Box Options -> Rename"| RENAME_BOX["promptTextInput Modal<br/>Max 12 chars (0638.luau:956)"]

    WORLD_MART["Poké Mart / Emporium /<br/>Stone Shop / BP-Money Clerk"] -->|"Interact"| SHOP["Shop Choice (Buy / Sell / Cancel)<br/>Menu.shop:open (0645.luau:134)"]
    SHOP -->|"Buy -> Buy [$] Button"| BUYMONEY["Robux Pokédollar Modal<br/>10k / 50k / 100k / 200k<br/>(0645.luau:390)"]
    SHOP -->|"Sell"| BAG

    WORLD_BP["Colosseum BP Clerk"] -->|"Interact"| BPSHOP["BP Shop (37 Items)<br/>Menu.battleShop:open (0634.luau:187)"]

    WORLD_RELEARN["Move Relearner NPC"] -->|"Interact"| RELEARN["Move Reminder UI<br/>(1 Heart Scale or 30,000 P)<br/>Menu.party:remindMove (0633.luau:2601)"]

    BATTLE["Battle GUI (Plugins.BattleGui)"] -->|"Bag (Wild/NPC only)"| BBAG["Battle Bag (3 Horizontal Rows)<br/>Menu.bag:open (0635.luau:888)"]
    BATTLE -->|"Pokemon"| PARTY

    PLIST["PlayerList Click<br/>(Battle / Trade Context)"] -->|"Battle Context"| PVP1["1v1 PVP Request / Rules Modal<br/>Plugins.PVP (0631.luau:261)"]
    PLIST -->|"Trade Context"| TMATCH["Trade Request Modal<br/>Plugins.TradeMatching (0646.luau:227)"]
    TMATCH -->|"Accepted & Session Created"| TGUI["Trade Session GUI (4x4 Offer Slots)<br/>Plugins.TradeGui (0666.luau:232)"]
    TGUI -->|"Click Offered/Party Mon"| SUMM

    BOARD_2V2["Colosseum 2v2 Board<br/>(Context.2v2Board)"] -->|"Click Join / Host"| PVP2["2v2 Doubles Lobby UI<br/>Plugins.PVP (0631.luau:857)"]
    BOARD_SPEC["Colosseum Spectate Board<br/>(Context.SpectateBoard)"] -->|"Click Active 1v1 Match"| SPEC["Spectate Perspective Modal<br/>Plugins.PVP (0631.luau:1553)"]
```

### 1.4 Input Handling, Mobile/Touch Adaptations, Transitions & Known UI Bugs `[VERIFIED]`
- **Keyboard Shortcuts & Gamepad (`NOT FOUND` for players; Debug-Only `[VERIFIED]`)**:
  - There are **no gameplay keyboard hotkeys** (no `M` for menu, `B` for bag, `Esc` close bindings) and **no Gamepad/Controller focus navigation** (`GuiService.SelectedObject` is never configured across the 30 scripts).
  - The only keyboard listeners in UI/client code are:
    1. Developer-only debug keys in `ServerStorage.Driver` (`0610.luau:382-399`, gated behind `debug` / `Our_Hero`): `p` opens PC, `b` prints battle `queryState`, `t` runs `TestFunction`.
    2. Commented-out debug zoom/page keys (`1–9`, `0`) in `Menu.Pokedex` (`0639.luau:387-400`).
    3. `Utilities.promptTextInput` listens for `Return` (submit) and `Escape` (cancel) (`0090.luau:1066-1077`).
- **Phone & Touch Layout Adaptations `[VERIFIED]`**:
  - `Utilities.isPhone()` (`0090.luau:148-151`): returns `Utilities.gui.AbsoluteSize.X <= 640`.
    - Shrinks `RoundedFrame` default `CornerRadius` from `10` to `5` (`0624.luau:13`) and Party HP bar borders from `2` to `1` (`0633.luau:1132`).
    - Starts `Plugins.PlayerList` hidden on phones (`0610.luau:291`).
    - Switches Move description font from `Size14` to `Size8` in Party Summary (`0633.luau:1882`).
  - `Utilities.isTouchDevice()` (`0090.luau:152-154`): checks `UserInputService.TouchEnabled and not KeyboardEnabled`.
    - `Menu.Map` (`0643.luau:129-139`): replaces hover+click with `TouchTap` double-tap (first tap highlights town tooltip, second tap confirms Fly).
    - `Menu.PC` (`0638.luau:890`): skips spawning the animated scrolling matrix background (unintentionally making the Silvent City Porygon PC easter egg inaccessible on touch devices!).
    - `Menu.Options` (`0636.luau:285`): skips desktop `Grass`/`MGrass` mesh swap under Reduced Graphics.
    - `Menu.party` (`0633.luau:1045-1064`): reads `inputObject.Position` on `Enum.UserInputType.Touch` during party drag-reordering.
- **Transitions, Modals & Error/Empty States `[VERIFIED]`**:
  - Standard drawer transitions slide off-screen horizontally (`x = -width` or `1.1`) using `Utilities.Tween(0.6–0.8, 'easeOutCubic', ...)`.
  - Confirmations and error notifications delegate heavily to `_p.NPCChat:say(...)` with `[y/n]` prompts (e.g. Save overwrite warning, Bag Toss/Sell confirmation, PC Release All double confirmation, Trade/PVP decline alerts).
  - Menu lock flag `Menu.enabled` (`0633.luau:236-256`) slides the left tab off-screen during battles, cutscenes, and submenus; `Menu.willOverwriteIfSaveFlag` warns players if they started a New Game over an existing save (`0633.luau:555-561`).
- **Verified UI Bugs & Exploits `[VERIFIED]`**:
  1. **Literal Typo on Pokédex Menu Button (`ServerStorage.Plugins.Menu`, `0633.luau:472`)**: Writes `'ook[e\']dex'` instead of `'Pok[e\']dex'`.
  2. **Broken `gui.Changed` Guard (`ServerStorage.Plugins.Menu`, `0633.luau:513`)**: `if Menu.enabled and not Menu.open then` checks the **function** `Menu.open` (always truthy in Luau) instead of boolean `Menu.isOpen`, making the automatic reposition handler dead code.
  3. **Documented Menu-Overlap Exploits (`ServerStorage.Todo.Menu Bugs`, `0468.luau:1-22`)**: Developer bug report from `AntiBoomz0r` documenting that world interactions (PC/Trainers/Trade) still fire while a submenu like TrainerCard is open, and clicking Save + another Menu button before the drawer finishes sliding allows walking into wild battles with menus open.

---

## 2. Inventory / Bag, Shop, BP Shop & WearableBag

### 2.1 Inventory / Bag (`ServerStorage.Plugins.Menu.Bag`, `0635.luau`, 1,652L) `[VERIFIED]`

#### Bag Pockets & Server Storage Structure
- **Server Representation (`ServerScriptService.ServerModules.PlayerDataService`, `0061.luau:188, 3884-3900`)**:
  - Five numbered item arrays in `self.bag = {{}, {}, {}, {}, {}}` mapped to `item.bagCategory` (`bag_kind` column in `ServerStorage.Data.ItemMeta`, `0117.luau:1`):
    1. `self.bag[1]` — **Items** (held items, evo stones, X-items, Repels, fossils, treasures)
    2. `self.bag[2]` — **Medicine** (Potions, status heals, Revives, Vitamins, Rare Candy, EV Resets, Ethers)
    3. `self.bag[3]` — **Poké Balls**
    4. `self.bag[4]` — **Berries**
    5. `self.bag[5]` — **Key Items** (Exp. Share, Mega Keystone, Old Rod, Gracidea, Hoverboard items, etc.)
  - **TMs/HMs** are NOT stored in `self.bag`; they are stored as separate Base64 `BitBuffer` bitfields `self.tms` and `self.hms` (`0061.luau:190-191, 3873`), queried via `PDS.getTMs` (`0061.luau:982-1046`).
- **Client UI Pockets (`0635.luau:1294-1316`)**:
  - **Normal Out-of-Battle Mode (6 tabs)**: `Items`, `Medicine`, `Pok[e'] Balls`, `TMs/HMs`, `Berries`, `Key Items`.
  - **Battle Mode (`0635.luau:888-900, 1101-1150, 1488-1511`)**: Displays **3 horizontal scrolling rows** populated by `PDS.getBattleBag`:
    1. `Pok[e'] Balls` (`battleCategory == 1`)
    2. `Healing Items` (`battleCategory == 2`)
    3. `Battle Items` (`battleCategory == 3`, e.g. X Attack, Guard Spec., Dire Hit)
    - **PVP Restriction (`0635.luau:890`)**: Explicitly blocked in `pvp` and `2v2` battles (`"You can't use items from your Bag in this battle!"`).
- **Icons (`0635.luau:14, 35-89`)**: Single 32×32px spritesheet `ITEM_SHEET_ID = 670452361` arranged in **26 columns** (`row = floor((n-1)/26)`, `col = (n-1)%26`). TMs select colored disk tiles by Move Type (`L35-54`); HMs map 4 specific types (`Fighting`, `Flying`, `Normal`, `Water`, `L55-60`).
- **Sorting (`NOT FOUND` `[VERIFIED]`)**: No sorting feature exists. Items render in raw array insertion order (`self.bag[n]`).
- **Stack Limits (`VERIFIED`)**:
  - Hard-capped at **99** per item across `addBagItems` (`0061.luau:1937`), `incrementBagItem` (`0061.luau:1960`), `maxBuyInternal` (`0061.luau:1291-1293`), `bMaxBuyInternal` (`0061.luau:1336-1338`), and save serialization (`WriteUnsigned(7, math.min(99, item[2]))`, `0061.luau:3898`).
  - Client quantity selector `Bag:selectQuantity` (`0635.luau:686-858`) uses a 2-digit tens/ones spinner (max `99`).

#### Item Actions, Out-of-Battle Usables, Held Items & TM Teaching `[VERIFIED]`
- **Context Buttons (`0635.luau:330-370, 1384-1425`)**:
  - **`Use`**: Visible if `item.tm` or `usableItems[item.id]` or `item.canUse`.
    - `ServerStorage.src.UsableItemsClient` (`0473.luau:1-197`) defines client-side eligibility and effects: `gracidea` (`nonConsumable`), `expshare` (`noTarget`, `nonConsumable`, toggles `_p.PlayerData.expShareOn`), `repel` (200 half-steps = 100 steps), `superrepel` (400 half-steps = 200 steps), `maxrepel` (500 half-steps = 250 steps), healing drinks/potions (`potion`, `superpotion`, `hyperpotion`, `maxpotion`, `fullrestore`, `freshwater`, `moomoomilk`, `hotchocolate`), status heals (`antidote`, `awakening`, `burnheal`, `iceheal`, `paralyzeheal`, `fullheal`), 5 status berries (`cheriberry`, `chestoberry`, `pechaberry`, `rawstberry`, `aspearberry`), `revive`/`maxrevive`, `rarecandy` (`onProcess` plays sound `287531241` & triggers `_p.Pokemon:processMovesAndEvolution`), and 10 evolution stones (`sunstone`, `moonstone`, `firestone`, `thunderstone`, `waterstone`, `leafstone`, `shinystone`, `duskstone`, `dawnstone`, `icestone`). Server-side `PDS.useItem` validates and applies HP/status/EV-reset/Ability Capsule/Stone/Candy mutations.
  - **`Give`**: Visible when `pouch < 5` (cannot give Key Items or TMs/HMs). Selecting a party Pokémon calls `PDS.giveItem(itemId, slot)`; if the Pokémon already holds an item, swaps it back to Bag (`0635.luau:210-252`).
  - **`Take Item` (`0635.luau:91-145`)**: Clicking a party slot that currently holds an item opens an inline `Take Item` popup (`PDS.takeItem(slot)`).
  - **`Toss`**: Visible when `pouch < 5 and item.id ~= 'masterball'` (`0635.luau:351`). Server independently enforces `bagCategory <= 4 and itemId ~= 'masterball'` (`0061.luau:1155`).
  - **`Register` (`NOT IMPLEMENTED` `[VERIFIED]`)**: Button is constructed (`0635.luau:1410-1415`), but its click logic is commented out (`0635.luau:356`).
- **TM / HM Teaching (`0635.luau:469-494`, `0061.luau:982-1089`)**:
  - **Infinite-use** (Gen 5+ behavior): TMs/HMs are bitflags and are never decremented upon teaching.
  - Selecting a TM/HM queries `PDS.getTMs` compatibility array (`0 = Unable` red, `1 = Able` white, `2 = Learned` blue) rendered over all 6 party slots.
  - Clicking an `Able` Pokémon invokes `PDS.teachTM`: if `< 4` moves, learns immediately; if 4 moves, opens `_p.Pokemon:tryLearnMove` with server `makeDecision` callback.
- **Selling Items & Sell Price Ratio (`0635.luau:371-401`, `0061.luau:1358-1368`, `0050.luau:274-308`, `0117.luau:1-60`) `[VERIFIED]`**:
  - Opened via `Menu.Shop:sellMenu()` passing `sellEvent` into `Menu.Bag:open(nil, nil, sellEvent)`.
  - Server does **NOT** compute `buyPrice * 0.5` dynamically; instead it reads explicit per-item `item.sellPrice` populated from the `sell_price` column of `ServerStorage.Data.ItemMeta` (`0117.luau`, merged in `DataService`, `0050.luau:290, 302`).
  - Standard Mart consumables follow **50%** of buy price (Poké Ball 100/200, Great Ball 300/600, Ultra Ball 600/1200, Net/Luxury/Quick/Dusk Ball 500/1000, Potion 150/300, Super Potion 350/700, Hyper Potion 600/1200, Max Potion 1250/2500, Full Restore 1500/3000, Antidote 50/100, Burn/Ice/Awakening 125/250, Revive 750/1500).
  - **Notable Non-50% Exceptions**:
    - `Paralyze Heal`: buys for `150`, sells for `100` (**66.7%** — canonical Gen 5/6 buy price was 200).
    - `Rare Candy`: buys in `bpstore` for `20,000`, sells for `2,400` (**12%**).
    - `Master Ball` & `Safari Ball`: blank `sell_price` (`nil`) → **unsellable** (`"I can't buy that"`).
  - **Wallet Cap**: `MAX_MONEY = 9,999,999` (`0061.luau:154`); selling past cap returns `'fw'` (`"Your wallet is full!"`).

### 2.2 Poké Mart & Specialty Shops (`ServerStorage.Plugins.Menu.Shop`, `0645.luau`, 489L + `GetShop`, `0062.luau`, 260L) `[VERIFIED]`
- **Entry Flow (`0645.luau:134-204`)**: Displays `Buy` / `Sell` / `Cancel` popup. Choosing `Buy` invokes `PDS.getShop(shopId)`, displays scrollable list with item icon + name + price + description, and uses `Bag:selectQuantity` (clamped by `PDS.maxBuy` -> affordable qty and `99 - owned`).
- **Premier Ball Bonus (`0061.luau:1306-1309`)**: Buying `>= 10` of **any** item flagged `item.isPokeball` (`qty > 9`) awards **1 bonus Premier Ball** (not restricted strictly to regular Poké Balls!).
- **Complete Shop Catalogs (`ServerScriptService.ServerModules.PlayerDataService.GetShop`, `0062.luau`)**:

| Shop ID | Location / Name | Catalog & Pricing (`0062.luau`) |
|---|---|---|
| *(default / nil)* | Standard Poké Mart (`L237-258`) | **Badge-gated**: **0 Badges**: Poké Ball (200), Potion (300), Antidote (100), Paralyze Heal (150). **1 Badge**: +Great Ball (600), Super Potion (700), Awakening/Burn Heal/Ice Heal (250), Escape Rope (550), Repel (350). **2 Badges**: +Hyper Potion (1,200), Revive (1,500), Super Repel (500). **3 Badges**: +Ultra Ball (1,200), Full Heal (600), Max Repel (700). **4 Badges**: +Max Potion (2,500). **5 Badges**: +Full Restore (3,000). |
| `pbemp` | Poké Ball Emporium (`L68-86`) | Poké Ball (200), Great Ball (600), Ultra Ball (1,200), **Master Ball (`r50` = 50 R$ DevProduct `1056340168`)**, Net/Luxury/Quick/Dusk Ball (1,000), plus **daily rotating Type Specialty Balls (2,000 each)** indexed by `Date:getDate().WeekdayNum + 1` (7 weekday sets covering all 18 Pokémon types, `L1-66`). |
| `stnshp` | Stone Shop (`L87-155`) | All **18 Type Gems** (5,000 each), **8 Evolution Stones** (Water/Fire/Leaf/Thunder/Moon/Ice/Dusk/Dawn Stone, 3,000 each), and **32 Mega Stones** (10,000 / 15,000 / 20,000). |
| `bpstore` | Money-Based Competitive Store (`L156-185`) | 6 EV Reset Drinks (2,000 each), Rare Candy (20,000), Sawsbuck Coffee (32,000), Razor Fang/Claw, Affection Ribbon, Air Balloon, Weakness Policy, Eviolite, Scope Lens, Focus Sash, Binding Band, Wide Lens, 8 Breeding Incenses (48,000 each), Assault Vest, Flame/Toxic Orb (60,000), Dusk/Dawn Stone (76,000), Shiny Stone (90,000), Life Orb (100,000), Macho Brace (120,000), Up-Grade, Metal Coat (150,000), Luck Incense, Ability Capsule (200,000). |

- **"Buy [$]" Robux Pokédollar Modal (`0645.luau:390-486`, `0474.luau:77-80`)**: Accessible via button inside `Menu.Shop`:
  - `10,000 [$]` = **20 R$** (`_10kP`)
  - `50,000 [$]` = **85 R$** (`_50kP`)
  - `100,000 [$]` = **150 R$** (`_100kP`)
  - `200,000 [$]` = **275 R$** (`_200kP`)

### 2.3 Battle Point Shop (`ServerStorage.Plugins.Menu.BPShop`, `0634.luau`, 315L + `GetShop('bp')`, `0062.luau:187-235`) `[VERIFIED]`
- **Currency**: Battle Points (`MAX_BP = 9,999`, `0061.luau:155`, `0612.luau:8`), earned from 1v1 PVP wins (`1–5 BP` based on win streak).
- **Exact 37-Item BP Catalog (`0062.luau:187-235`)**:
  - **20 BP** (6): HP Reset, Attack Reset, Defense Reset, Sp. Atk Reset, Sp. Def Reset, Speed Reset
  - **32 BP** (1): Sawsbuck Coffee
  - **48 BP** (18): Razor Fang, Razor Claw, Affection Ribbon, Air Balloon, Weakness Policy, Eviolite, Scope Lens, Focus Sash, Binding Band, Wide Lens, Sea Incense, Lax Incense, Rose Incense, Pure Incense, Rock Incense, Odd Incense, Wave Incense, Full Incense
  - **60 BP** (3): Assault Vest, Flame Orb, Toxic Orb
  - **76 BP** (3): Dusk Stone, Dawn Stone, Shiny Stone
  - **100 BP** (1): Life Orb
  - **120 BP** (1): Macho Brace
  - **150 BP** (2): Up-Grade, Metal Coat
  - **200 BP** (2): Luck Incense, Ability Capsule
- **Unused Scaffolding (`0634.luau:143-170`, `0061.luau:1330-1356`)**: `BPShop` contains handlers for TM purchases (`^TM(%d+)%s(.+)$`, returns `'ao'` if already owned) and Robux BP bundles (`BP10`/`BP50` → `TenBP`/`FiftyBP` DevProducts), though `GetShop('bp')` currently lists neither TMs nor BP bundles.

### 2.4 WearableBag (`ServerStorage.Plugins.Menu.Options.WearableBag`, `0637.luau`, 64L) `[VERIFIED — DISABLED / UNFINISHED]`
- Defines 6 cosmetic variants (`Backpack1.0`, `Backpack2.0`, `Satchel1.0Left`, `Satchel1.0Right`, `Satchel2.0Left`, `Satchel2.0Right`, `L5-12`) and `getPokeballs()` (`L21-48`) to display party Poké Ball types on the bag strap.
- **Completely disabled in production**:
  - `wear()` and `remove()` are commented out (`0637.luau:50-58`); `update()` and `configure()` are empty stubs (`L60-62`).
  - The Options menu toggle for Wearable Bag is commented out (`ServerStorage.Plugins.Menu.Options`, `0636.luau:363-412`).
  - The server `Network:bindEvent('WBag', ...)` handler is commented out in `ServerModules.Misc` (`0054.luau:305-388`) with the developer comment `-- R15 DOESN'T HAVE A "Torso"`.

---

## 3. Party, PC Storage, Pokédex, Map, TrainerCard, MovesOutsideBattle & Options

### 3.1 Party, Summary, EV/IV Radar & Move Relearner (`ServerStorage.Plugins.Menu`, `0633.luau:577-2948`) `[VERIFIED]`
- **Party Screen (`Menu.party`, `0633.luau:577-1274`)**:
  - 6 staggered cards in 2 columns (`L1100-1141`) showing animated mini-icon, name, level, gender, status badge, HP fillbar, and held-item icon (`rbxassetid://670452361`).
  - **Out of battle**: Drag-and-drop card reordering (`L853-957`, supports mouse + touch `L1045-1064`), committed on menu close via `PDS.rearrangeParty(order)` (`L1228-1234`; server validates exact permutation in `0061.luau:893-914`).
  - **In battle (`battleEvent`)**: Click opens `Switch`/`Out` + `Summary` popup (`L765-834`), or immediately emits slot index when `chooseItemTarget` is active.
- **Summary View (`Menu.party:viewSummary`, `0633.luau:1276-2189`)**:
  - Displays Poké Ball icon, Nickname/Species, Dex No., Status pill (`brn`/`frz`/`par`/`psn`/`tox`/`slp`), HP bar, 5 stats colored by Nature (**green** = boosted `+`, **yellow** = lowered `-`, **white** = neutral, `L1535`), Held Item, Ability, Total Exp / To Next Lv + Exp bar, Gender (suppressed for Nidoran #29/#32, `L1651`), Level, Animated `_FRONT` sprite + Cry playback, Shiny star (`rbxassetid://344501516`), Type pills, OT Name + ID, Nature, and Characteristic.
  - **Egg Watch (`L1327-1423`)**: Eggs show egg-hatch proximity stages 1–3 with procedural hopping/tilting animations instead of stats.
  - **Moves Slide-Out Drawer (`L1780-2109`)**: Displays up to 4 moves with expandable Power / Accuracy / Category / Description panels. **Move reordering is explicitly disabled (`L2022-2025`)**: `-- Move Switching is completely disabled for the time being, as there are too many bugs`.
  - **Ribbons / Stamps (`NOT FOUND` in Summary `[VERIFIED]`)**: No Ribbons tab exists. `Menu.stamps` initialization is commented out on `0633.luau:2961`; Poké Ball Stamps are managed via standalone `ServerStorage.RuntimeModules.PBStamps` (`0449.luau`).
- **Effort / EV-IV Hexagonal Viewer (`0633.luau:2191-2598`)**:
  - Uses PolyDraw triangle-fan rendering over a hexagonal grid (`rbxassetid://319692171`) showing Base Stats polygon + animated EV polygon + 510 total EV progress bar.
  - If `pokemon.ivs` is populated by server (requires `StatViewer` GamePass `11020940`, `0474.luau:124`), shifts the hexagon right (`x = 0.675`) and reveals the full numeric Base / IV / EV / Actual stat table.
- **Move Relearner (`Menu.party:remindMove`, `0633.luau:2601-2948`, `0061.luau:1177-1262`)**:
  - Lists 4 current moves (left) and scrollable remindable moves (right). Server accepts payment method `1` (**1 Heart Scale**) or method `2` (**30,000 Pokédollars**).

### 3.2 PC Storage (`ServerStorage.Plugins.Menu.PC`, `0638.luau`, 1,189L + `PCService`, `0055.luau`, 322L) `[VERIFIED]`
- **Box Capacity (`0061.luau:629-634, 1978, 2033-2047, 2069`, `0474.luau:125`)**:
  - **Base**: **8 boxes** × 30 slots = **240 Pokémon**.
  - **GamePass Expanded (`MoreBoxes`, ID `11020960`)**: **50 boxes** × 30 slots = **1,500 Pokémon**.
  - **Trade Overflow**: Up to **63 boxes** (`overflowAllowed = true` during trade reception, `0061.luau:2033-2047`).
- **22 Box Wallpapers (`0638.luau:16-43`, `0055.luau:5`)**:
  - Slots `1–11` ("type" group) were overwritten in the fork to alternate only **2 asset IDs**: `5435947883` (commented `"bacon"`) and `5436151730` (commented `"baby zacian"`).
  - Slots `12–22` ("scenery" + rainbow) retain original PBB wallpaper asset IDs.
- **Architecture: Batch-Commit vs Immediate RPCs (`0055.luau:135-314`)**:
  - **Queued in `pc.ch = {m = {}, h = {}, cb = currentBox}` and validated atomically on `closePC` (`0055.luau:173-314`)**:
    - Drag-and-drop Deposit, Withdraw, Box-to-Box Move, Party Swap, Mini-box drop, and Release (`destination == 'r'`).
    - **Sky Shaymin Revert (`0055.luau:233-244`)**: Depositing Shaymin-Sky reverts it to Land Forme.
    - **PC Heal (`0055.luau:285-297`)**: Any Pokémon moved from Party into PC (and even dragged back out into Party in the same session via `h` table) is healed to full HP/PP/status on close.
  - **Immediate `cPC` RPCs (`0055.luau:135-171`)**: `getSummary`, `nickname`, `getItem`, `takeItem`, `nameBox` (max 12 chars, `ChatService:FilterStringAsync` unless matching `^box %d+$`), `setWPaper` (`1..22`).
  - **Box Options Menu**: `Rename`, `Wallpaper`, `Release All` (double `[y/n]` confirmation).
- **Missing Features, Bugs & Easter Egg `[VERIFIED]`**:
  - **No PC Search** (`NOT FOUND`); **`Marking` button** (`0638.luau:262`) is a dead stub (`-- elseif Marking [todo]`, `0638.luau:244`).
  - **BUG 1 — `PC_HasSpace` Loop Bound (`0061.luau:1995`)**: Iterates `for p = 1, 50 do` instead of `30` — since boxes only occupy indices `1..30`, slots `31..50` are always `nil`, causing `PC_HasSpace()` to **always return `true`**!
  - **BUG 2 — Mini-Box Drop Math (`0638.luau:721`)**: Computes slot as `math.floor(y * 6) * 6 + math.floor(x * 6) + 1` instead of `math.floor(y * 5) * 6 + ...`, causing drops in the bottom 1/6th of a mini-box (`p > 30`) to silently fail.
  - **BUG 3 — Client-Only Party Health/Egg Guard (`0055.luau:196`, `0638.luau:655-709`)**: Server `PCService:close` has `-- TODO: check healthiness/eggness of new party` — preventing leaving an empty/egg-only/all-fainted party is enforced only client-side.
  - **Hidden Porygon Easter Egg (`0638.luau:822-835, 915-937`)**: When opening the PC in `chunk3` (Silvent City) with `not completedEvents.PCPorygonEncountered`, row `r == 5` of the scrolling matrix background spawns a clickable pink Porygon sprite that closes the PC and launches a wild `PCEncounter` battle (`battleSceneType = 'Porygon'`). **Touch Bug**: Skipped on touch devices because `if not Utilities.isTouchDevice()` guards the scrolling background (`L890`).

### 3.3 Pokédex (`ServerStorage.Plugins.Menu.Pokedex`, `0639.luau`, 681L) `[VERIFIED]`
- **Storage & Cap (`0639.luau:9`, `0061.luau:1833-1876`)**: `N_MAX_DEX = 738`. Encoded as 2 bits per species in Base64 BitBuffer `self.pokedex` (`bit n*2-1` = seen, `bit n*2` = owned).
- **Grid & Zoom (`0639.luau:16-33, 210-360`)**: Supports zoom levels `1–11` (default `2` = 6×4 = 24 cells/page; species numbers rendered only when `zoom <= 5`). Page up/down buttons step through pages.
- **Detail Overlay (`0639.luau:46-205`)**: Fetches `PDS.getDexEntry(n)` + `DataManager:getSprite('_FRONT', species)`, showing animated sprite, cry, `PokedexExtended` classification & flavor text, height/weight, and Type pills. Seen-only entries mask details as `???`.
- **Tracking Limits & Rewards**:
  - **No shiny tracking, no alternate forme viewer, no search/filter** (`NOT FOUND`).
  - **No in-UI milestone rewards**, but `PlayerData:updatePlayerListEntry` (`0061.luau:1580-1589`, `0474.luau:133-138`) automatically awards **4 Roblox Badges** (`DexCompletion`) at **100, 250, 400, and 550** owned species.

### 3.4 Map / Fly Fast-Travel (`ServerStorage.Plugins.Menu.Map`, `0643.luau`, 265L) `[VERIFIED]`
- Renders Roria world map (`rbxassetid://5329463846`, 586×586) with **14 flyable locations** (`0643.luau:12-27`). Type `1` = Town, Type `2` = City. Destination door defaults to `PokeCenter` unless overridden (`yourhomef1` for Mitis Town).

| # | Location | Type | Norm. `(x, y)` | Chunk ID | Unlock Event Flag | Target Door |
|---|---|---|---|---|---|---|
| 1 | Mitis Town | Town (1) | `(0.17, 0.805)` | `chunk1` | `nil` (always unlocked) | `yourhomef1` |
| 2 | Cheshma Town | Town (1) | `(0.295, 0.805)` | `chunk2` | `nil` | `PokeCenter` |
| 3 | Silvent City | City (2) | `(0.44, 0.805)` | `chunk3` | `nil` | `PokeCenter` |
| 4 | Brimber City | City (2) | `(0.44, 0.63)` | `chunk5` | `nil` | `PokeCenter` |
| 5 | Lagoona Lake | Town (1) | `(0.625, 0.63)` | `chunk9` | `nil` | `PokeCenter` |
| 6 | Rosecove City | City (2) | `(0.81, 0.63)` | `chunk11` | `nil` | `PokeCenter` |
| 7 | Cragonos Cliffs | Town (1) | `(0.81, 0.455)` | `chunk17` | `nil` | `PokeCenter` |
| 8 | Anthian City | City (2) | `(0.625, 0.455)` | `chunk19` | `nil` | `PokeCenter` |
| 9 | Aredia City | City (2) | `(0.44, 0.455)` | `chunk25` | `vAredia` | `PokeCenter` |
| 10 | Fluoruma City | City (2) | `(0.44, 0.28)` | `chunk39` | `vFluoruma` | `PokeCenter` |
| 11 | Frostveil City | City (2) | `(0.255, 0.28)` | `chunk46` | `vFrostveil` | `PokeCenter` |
| 12 | Decca Beach | Town (1) | `(0.255, 0.135)` | `chunk49` | `vDeccaT` | `PokeCenter` |
| 13 | Port Decca | City (2) | `(0.44, 0.135)` | `chunk52` | `vPortDe` | `PokeCenter` |
| 14 | Crescent Town | Town (1) | `(0.625, 0.135)` | `chunk55` | `vCrescentTown` | `PokeCenter` |

- **Fly Execution (`0643.luau:211-262`)**: Clones `Models.GenericFly`, performs a 180° arc swoop (`radius = 20`, `0.75s`) lifting the player off-screen, fades to black, loads destination chunk at target door, swoops back down, and restores `MasterControl.WalkEnabled` and `Menu:enable()`.

### 3.5 Trainer Card (`ServerStorage.Plugins.Menu.TrainerCard`, `0642.luau`, 350L) `[VERIFIED]`
- **Displayed Fields (`0642.luau:65-256`)**:
  1. **Trainer Name** (editable via pencil button `rbxassetid://628639981` → `Utilities.promptTextInput`, max 16 chars, whitespace trimmed; defaults to `'AurS'` if blank, `L76-86`, synced via `PDS.setTrainerName`).
  2. **Player ID** (`player.UserId`).
  3. **Pokédex Owned Count** (shown only if `> 0`, fetched via `PDS.getDexCount`).
  4. **Money (`[$]`)** (`PlayerData:formatMoney()`).
  5. **Battle Points (`BP`)** (shown only if `PlayerData.badges[1]` is owned, `L142`).
  6. **8 Gym Badge Slots** (`_p.badgeImageId` assets rendered when `PlayerData.badges[i]` is true, `L167-196`).
  7. **Player Avatar** fetched via legacy HTTP endpoint `http://www.roblox.com/Thumbs/Avatar.ashx?format=png&width=352&height=352&userId=<id>` (`L202`).
- **Playtime (`NOT FOUND` `[VERIFIED]`)**: Playtime is neither tracked nor rendered; the 5th gray info bar at `Y = 0.65` (`L158-165`) is left completely blank.

### 3.6 Field Moves (`ServerStorage.Plugins.Menu.MovesOutsideBattle`, `0644.luau`, 27L) `[VERIFIED]`
- **Only `fly` is implemented in `Menu.MovesOutsideBattle` (`0644.luau:3-25`)**: Requires `PlayerData.badges[4]` (Soaring Badge), not indoors, and `chunk.data.canFly ~= false`. Opens `Menu.map:fly()`.
- **Other Field Moves (`0061.luau:348-389, 2324-2331`)**: `cut` (Badge 1), `dig`, `headbutt`, `rocksmash` (Badge 5), `rockclimb` (Badge 6), and `surf`/Old Rod are **not** accessible from the Party menu — they are triggered exclusively by interacting with overworld objects via server RPCs `PDS.getCutter`, `getDigger`, `getHeadbutter`, `getSmasher`, `getClimber`, and `getWtrOp`.
- **Unimplemented Field Moves (`NOT FOUND`)**: Soft-Boiled, Milk Drink, Sweet Scent, Flash, Teleport, and Defog have no out-of-battle handlers here.

### 3.7 Options Menu (`ServerStorage.Plugins.Menu.Options`, `0636.luau`, 494L) `[VERIFIED]`
1. **Autosave (`ToggleButton`, `L217-266`)**: Enables/disables `_p.Autosave` (saves every 2 minutes + after battles). Prompts confirmation if `Menu.willOverwriteIfSaveFlag` is active.
2. **Reduced Graphics (`ToggleButton`, `L268-308`)**: Sets `Lighting.GlobalShadows = false`, brightens `Ambient`/`OutdoorAmbient`, and on non-touch devices swaps `Grass`/`MGrass` chunks (`L174-208`).
3. **Get Unstuck (`L73-172, 310-337`)**:
   - **Cooldown**: **180 seconds** (`unstuckCooldown = 3 * 60`, `L17`), persisted as `lastUnstuckTick` in save data (`0061.luau:3834`).
   - **Destination Routing**: Special-cased for `battle` / `trade` contexts, `mining` (returns to `chunk9`), indoors (teleports to `room.Entrance` or `ToChunk:<id>`), and custom overrides for `chunk1`/`chunk7`/`chunk16`/`gym6`/`chunk23`; otherwise locates `PokeCenter` → lowest `Gate#` → lowest `CaveDoor:chunk#`.
4. **Owner Admin Hook (`L339-361, 467-491`)**:
   - Queries `_p.Network:get('OwnerAdmin', 'hello')` (`0066.luau:53-55, 108-113`); non-owners quietly receive `false`.
   - For verified owners, renders a gold **Owner Admin** button; clicking invokes `Network:get('OwnerAdmin', 'getUI')`, which clones `ServerModules.OwnerAdmin.ClientUI` (`0082.luau`) directly into `PlayerGui.OwnerAdminClient` and calls `Admin:open(onClose)`.
5. **Disabled/Missing Options**: Wearable Bag toggle is commented out (`L363-412`); **no Save Reset / Delete Save** option exists in `Menu.Options`.

---

## 4. Ro-Powers & Roria Teleportation Device (RTD)

### 4.1 Ro-Powers (`ServerStorage.Plugins.Menu.RoPowers`, `0641.luau`, 1,094L + `PlayerDataService`, `0061.luau:156, 588-610, 1682-1795`) `[VERIFIED]`

#### Exact Groups, Levels, Multipliers, Durations & Pricing
- **Levels**: **Levels 1–2 ONLY** (NOT 1–3!).
- **Duration**: **1 Hour (`RO_POWER_EFFECT_DURATION = 3600s`)** for every Ro-Power (`0061.luau:156`).
- **Server-Wide Sharing**: **NONE (`NOT FOUND`)**. Ro-Powers are strictly per-player (`self.roPowers`), backed up to DataStore `ROPowerBackups` (`0039.luau:194-208`, `0061.luau:1735-1795`) with a **-20-second anti-soft-reset penalty** subtracted on every reload (`0061.luau:1764`).
- **Cooldown**: **None** beyond blocking purchase of a group while already active (`ROPowers_getPowerLevel(group) > 0`).

| Group # | Name | Lv 1 Effect | Lv 2 Effect | Duration | UI Listed Price | Notes / Unlock Gate |
|---|---|---|---|---|---|---|
| 1 | **Exp** | `x1.5` Exp | `x2` Exp | 1 hour (3600s) | 50 R$ (Lv1 & Lv2) | Applied in `Battle:queueExp` (`0041.luau:3925`). |
| 2 | **Hatching** | `x2` Egg Steps | `x3` Egg Steps | 1 hour (3600s) | 50 R$ (Lv1 & Lv2) | Doubles/triples egg cycle step decrement. |
| 3 | **Money** | `x2 [$]` | `x3 [$]` | 1 hour (3600s) | 50 R$ (Lv1 & Lv2) | Applied to NPC trainer payouts (`0041.luau:1682`). |
| 4 | **EVs** | `x2` EVs | `x3` EVs | 1 hour (3600s) | 50 R$ (Lv1 & Lv2) | Applied in `Battle:queueExp` (`0041.luau:3936`). |
| 5 | **Shiny** | `x16` Shiny Chance | *(none)* | 1 hour (3600s) | 50 R$ | Stacks multiplicatively with Shiny Charm. |
| 6 | **Catch Rate** | ~~`x2` Catch Rate~~ | *(none)* | — | ~~15 R$~~ | **RETIRED / DISABLED**: `if g == 6 then return end` (`0641.luau:63, 667-703`). |
| 7 | **Roaming** | `x4` Roaming Chance | *(none)* | 1 hour (3600s) | 50 R$ | Stacks with Roaming Charm; UI requires `> 2` discovered roaming legendaries (`#status.r > 2`, `0641.luau:706`). |

#### Critical Bugs in Ro-Powers `[VERIFIED]`
1. **CRITICAL FORK MONETIZATION BUG — Single DevProduct Activates ALL 7 Groups Simultaneously (`ServerStorage.src.Assets`, `0474.luau:102-111` + `PlayerDataService`, `0061.luau:589-610`)**:
   - In `Assets.productId.RoPowers`, the fork overwrote **every** group and level entry (`[1]={id,id}` through `[7]={id}`) with the **identical DevProduct ID `1057673873`**.
   - In `PlayerData:onDevProductPurchased` (`0061.luau:589-610`), the server iterates `for g, list in pairs(Assets.productId.RoPowers) do for l, id in pairs(list) do if id == productId then ... break end end end`. Because `break` only exits the **inner** `for l` loop and never exits the **outer** `for g` loop, purchasing **any single Ro-Power** immediately grants **Level 1 of ALL 7 groups (1–7, including retired group 6!)** at once, and makes **Level 2 completely unpurchasable**!
2. **Client Clock Mismatch (`ServerStorage.Plugins.Menu.RoPowers`, `0641.luau:105-107`)**:
   - `endTime[group]` is computed using local `tick() + remainingDuration`, but timer expiration checks compare `os.time() >= endTime[group]`. Since `tick()` uses local timezone epoch while `os.time()` uses UTC epoch, players in non-UTC timezones experience skewed or immediately expired UI countdown bars.

### 4.2 Roria Teleportation Device — RTD (`ServerStorage.Plugins.Menu.RTD`, `0640.luau`, 796L) `[VERIFIED]`
- **Unlock Requirement (`ServerStorage.Plugins.PlayerData`, `0612.luau:193-195`; `PlayerDataService`, `0061.luau:3625`; `Misc`, `0054.luau:100`)**:
  - Unlocked by `PlayerData.completedEvents.ReceivedRTD` (event index `12`, awarded after defeating Gym 1 — confirmed by system shout in `Misc:100`). Calls `_p.Menu.rtd:enable()`, attaching the RTD tab directly onto `Menu.gui` (`0633.luau:493-495`, `0640.luau:746`), which in turn hosts the `RO-Powers` side tab (`0640.luau:653-682`).
- **Multi-Place Destinations (`ServerStorage.src.Assets`, `0474.luau:8-12`; `ServerModules.Context`, `0063.luau:2-8`)**:
  - **Adventure (`Main`)**: `placeId = 5359699923`
  - **Battle Colosseum (`Battle`)**: `placeId = 5471671498`
  - **Trade Resort (`Trade`)**: `placeId = 5471699911`
  - **Fork Mismatch Note**: None of these three hardcoded place IDs match the current place ID `96084932696793` (`Pengujian Beta`). Unless updated, live RTD teleports will redirect players to the old forked place IDs (or fail if unpublished).
- **Friend & Player Joining (`0640.luau:193-379`, `Misc`, `0054.luau:275-280`)**:
  - Lists online Roblox friends via `Players:GetFriendsAsync(player.UserId)` and supports arbitrary username search via `Players:GetUserIdFromNameAsync`.
  - Resolves target server via server RPC `GetPlayerPlaceInstanceAsync(userId)` (`TeleportService:GetPlayerPlaceInstanceAsync`), verifies target place is one of the 3 valid RTD places, and teleports directly into their server via `TeleportService:TeleportToPlaceInstance`.
- **Teleport Preconditions, Handshake & Safety (`0640.luau:381-528`)**:
  1. Blocks Guests (`player.UserId < 0`).
  2. Blocks Trade Resort if `_p.PlayerData.hasIllegalPokemon` is true (`L401-403`).
  3. Blocks if current region sets `chunk.regionData.RTDDisabled` (`L389-391`).
  4. **Mandatory Save** before teleport (`_p.PlayerData:save()`, `L415-431`).
  5. Renders split-screen dark shutter (`TeleportGui`) passed as custom loading GUI with `teleportData = { passcode = 'PBB_RTD_aPo5idk<', userId = player.UserId, text1 = ..., text2 = ... }` (`L463-468`).
  6. Retries failed teleports up to **4 times** with a **16-second timeout fallback** restoring control (`L477-526`).
  - **BUG (`0640.luau:417`)**: Checks `if self.willOverwriteIfSaveFlag` instead of `_p.Menu.willOverwriteIfSaveFlag`, bypassing the New Game overwrite confirmation dialog during RTD teleports!

---

## 5. Multiplayer Trading System

**Scripts**: `ServerScriptService.ServerModules.TradeManager` (`0049.luau`, 407L), `ServerStorage.Plugins.Trade` (`0627.luau`, 196L), `ServerStorage.Plugins.TradeGui` (`0666.luau`, 791L), `ServerStorage.Plugins.TradeMatching` (`0646.luau`, 474L), `ServerScriptService.ServerModules.PlayerDataService` (`0061.luau:2686-2814`), `ServerScriptService.ServerModules.Misc` (`0054.luau:221-223`).

### 5.1 Complete Trade Handshake State Machine `[VERIFIED]`

```mermaid
stateDiagram-v2
    [*] --> Idle: Context == "trade" (Trade Resort)
    Idle --> RequestSent: Player A clicks B in PlayerList<br/>Confirm -> TradeRequest {from, to}<br/>(Misc:221-223, TradeMatching:227)
    RequestSent --> Idle: 60s expiry OR Partner declines/busy<br/>(TradeMatching:354)
    RequestSent --> AcceptPending: Partner B accepts<br/>TradeRequest {accepted=true}<br/>(15s timeout, TradeMatching:304)
    AcceptPending --> SessionInit: Host A confirms via NPCChat<br/>Trade:createSession() -> TradeFunction("new")<br/>Posts TradeRequest {joinTrade=sessionId}
    SessionInit --> Negotiating: Both invoke Trade:join()<br/>Server snapshots serialized parties<br/>(TradeManager:55-96)
    Negotiating --> Negotiating: Offer drag/remove -> updateOffer(4-char)<br/>Resets p1ready/p2ready = false<br/>Starts 5s anti-scam countdown (TradeGui:104-158)
    Negotiating --> OneReady: Player sets setReady(true)<br/>(after 5s countdown)
    OneReady --> Negotiating: Either changes offer OR clicks Cancel Ready
    OneReady --> BothReady: Second player sets setReady(true)<br/>Both unlock "Trade!" button
    BothReady --> Executing: Both send trade(p1offer, p2offer)<br/>(TradeManager:139-310)
    Executing --> Saving: Verify party snapshots + offer indices<br/>getEtc(30s timeout) -> PDS:performTrade()<br/>Strip Stamps & Nicknames, Check Trade Evos
    Saving --> TradeAnim: Dual save: P1 (3 retries) -> P2 (3 retries)<br/>Log TradeHistory DataStore (TradeManager:275-305)
    Saving --> RollbackHazard: P1 save OK, P2 save FAILS!<br/>P1 cancelTrade() only reverts RAM,<br/>NOT P1 DataStore! (TradeManager:295)
    TradeAnim --> TradeEvo: Clients play transfer animation (TradeGui:584-745)
    TradeEvo --> Closed: If evoData present -> play evolution & close session<br/>(TradeGui:747-755)
    TradeAnim --> Negotiating: No evos -> reload refreshed parties for next trade
    Negotiating --> Closed: Either clicks Exit OR leaves server<br/>(TradeManager:312-343)
    Closed --> [*]
```

### 5.2 Matchmaking, Offer Slots & Anti-Scam Protections `[VERIFIED]`
- **Matchmaking (`Plugins.TradeMatching`, `0646.luau:1-474`)**:
  - Active only when `_p.context == 'trade'`. Clicking a player in `PlayerList` prompts a trade request relayed server-side via `TradeRequest` (`Misc`, `0054.luau:221-223`).
  - Overhead `"Trading"` status rendered via `UpdateTitle` BillboardGui (`0054.luau:226-271`).
  - Pending requests expire after **60 seconds** (`0646.luau:354`); post-accept handshake times out after **15 seconds** (`0646.luau:304`).
- **Offer Encoding & Summary Inspection (`Plugins.TradeGui`, `0666.luau:1-791`, `TradeManager`, `0049.luau:98-115`)**:
  - Each player offers **up to 4 Pokémon**, encoded as a 4-character string of party indices and underscores (e.g. `'1_3_'` = party slots 1 and 3 in tray slots 1 and 3).
  - Dragging (`Dragger`, threshold `0.03 * Y`) moves party icons into offer slots; clicking inspects full Summary via `TradeFunction('getSummary', side, slot)`. Partner nicknames are hidden; IV visibility respects the **inspecting** player's `StatViewer` GamePass (`0049.luau:99-102`).
- **Anti-Scam Lock (`TradeGui`, `0666.luau:104-158`)**:
  - Every offer mutation resets both players' ready states (`p1ready = false`, `p2ready = false`) and initiates a **5-second client countdown** before `Ready` unlocks.
  - Client prevents completing a trade that would leave a player with `0` Pokémon or **only Eggs** (`icon < 1450` distinguishes non-eggs from eggs, `0666.luau:120-143`).
- **Illegal Pokémon & Untradeable Checks `[VERIFIED — CRITICAL SECURITY GAP]`**:
  - **RTD Gate**: Players with `_p.PlayerData.hasIllegalPokemon` are blocked client-side from teleporting to Trade Resort (`Menu.RTD`, `0640.luau:401-403`). `ServerStorage.Data.IllegalPokemon` (`0115.luau`) lists per-dex legality flags.
  - **Untradeable Pokémon (`0666.luau:220` vs `0061.luau:2701`)**: `TradeGui` refuses to drag Pokémon marked `untradable` into offer slots, **BUT THIS CHECK IS CLIENT-ONLY!** `PlayerDataService:getPartyDataForTrade` (`0061.luau:2701`) explicitly admits: `-- OVH TODO: untradable not implemented on TradeManager (SERVER)`.
  - **Untradeable Items (`NOT FOUND` `[VERIFIED]`)**: Neither `TradeManager` (`0049.luau`) nor `PlayerDataService:performTrade` (`0061.luau:2706-2814`) strips or rejects held items during trades (only **PB Stamps** are stripped and returned to the original owner's Stamp Case, `0061.luau:2724-2745, 2760`).

### 5.3 Server Trade Validation, Execution, Evolutions, Persistence & Bugs `[VERIFIED]`
- **Pre-Commit Validation (`TradeManager:trade`, `0049.luau:139-251`)**:
  1. Verifies both players' live serialized party strings match the snapshots taken at session start byte-for-byte (`L152-178`).
  2. Verifies offer strings match across both clients' `trade()` calls and contain valid, non-duplicate, non-empty party slots (`L180-233`).
  3. Invokes `getEtc` on both clients with a **30-second timeout** (`L235-251`) to obtain fresh save payloads (`expShareOn`, `repel`, `options`, `location`).
- **Trade Execution (`PlayerDataService:performTrade`, `0061.luau:2706-2814`)**:
  - Strips Poké Ball Stamps from outgoing Pokémon and returns them to the sender's `pbStamps` (`L2724-2745`), and clears stamps from incoming Pokémon (`L2760`).
  - Strips nicknames on traded Pokémon (`L2759, 2789`).
  - Updates Pokédex seen/owned flags for received species.
  - Checks trade evolutions via `pokemon:generateEvolutionDecision(2)` (`L2771-2778`); evolution animations play after the trade transfer cutscene (`TradeGui`, `0666.luau:747-755`) and automatically terminate the trade session.
  - Excess Pokémon beyond 6 in party overflow to PC with `overflowAllowed = true` (permitting boxes up to **box 63**, `0061.luau:2033-2047`).
- **Dual-Player Save & `TradeHistory` Logging (`TradeManager`, `0049.luau:5, 33-41, 275-305`)**:
  - Saves Player 1 (`3` retries), then saves Player 2 (`3` retries).
  - Appends `{ os.time(), partnerUserId, p1serOffer, p2serOffer }` to Ordered/Standard DataStore `TradeHistory` for both UserIds via `UpdateAsync` (`L33-41, 303-304`).
- **Critical Bugs & Exploits in Trading `[VERIFIED]`**:
  1. **Non-Atomic Dual-Save Dupe / Loss Hazard (`0049.luau:275-299`)**: If Player 1's DataStore save succeeds and Player 2's 3 save retries fail, `p1playerData:cancelTrade()` reverts Player 1's RAM state only — Player 1's DataStore already contains the post-trade save (developer comment on `L295` explicitly acknowledges this).
  2. **Typo `self.p2tarde = nil` (`0049.luau:122, 329`)**: Misspelled field leaves `self.p2trade` dangling on disconnect/cancel.
  3. **Missing Nil-Guard on `trade` (`0049.luau:375-376, 384-386`)**: `TradeEvent` and `TradeFunction` dereference `trade` without `if not trade then return end`, throwing server errors on stale session IDs.
  4. **Server Does Not Enforce `ready`/`lockedIn` or 5s Timer (`0049.luau:139-151`)**: `TradeManager:trade()` does not check `self.p1ready and self.p2ready` or the 5-second anti-scam delay; a modified client can bypass the countdown if both invoke `trade`.
  5. **Known TradeGui Soft-Lock (`0666.luau:6-20`)**: Header comment documents an unresolved soft-lock if Player A clicks `Trade!` at the exact moment Player B clicks `Cancel Ready`.

---

## 6. Multiplayer PVP, 2v2 Doubles, Spectating & ELO System

**Scripts**: `ServerStorage.Plugins.PVP` (`0631.luau`, 1,655L), `ServerScriptService.ServerModules.Elo` (`0053.luau`, 218L), `ServerScriptService.ServerModules.BattleEngine.BattleEloManager` (`0048.luau`, 261L), `ServerScriptService.ServerModules.Context.2v2Board` (`0064.luau`, 547L), `ServerScriptService.ServerModules.Context.SpectateBoard` (`0065.luau`, 219L), `ServerScriptService.ServerModules.BattleEngine` (`0041.luau:1530-1648, 4540-4545, 4675-4742, 4879-4921`), `ServerScriptService.ServerModules.DataPersistence` (`0039.luau:211-256`).

### 6.1 1v1 PVP Request, Rules, Arenas & Team Preview (`Plugins.PVP`, `0631.luau:1-855`) `[VERIFIED]`
- **Context**: Active in Battle Colosseum (`_p.context == 'battle'`).
- **Configurable Match Settings (`0631.luau:28-72, 180-360`)**:
  - **Level Cap**: `Unchanged`, `5 All`, `50 All` *(default)*, `100 All` (`forcedLevel`).
  - **Battle Style**: `Single` (1v1) or `Double` (2v2 active slots per player).
  - **Rules**: `Anyth. Goes` (only rule preset available).
  - **Location (`0631.luau:40-70`)**: `Random` + **14 Singles arenas** or **9 Doubles arenas**.
  - **Team Preview**: `Yes` / `No`.
  - **Spectate**: `Allow` / `Block` (`allowSpectate`).
- **Handshake Flow (`0631.luau:361-855`, `Misc`, `0054.luau:204-218`)**:
  1. Challenger sends `BattleRequest` via `PlayerList` click → modal (`60s` request expiry).
  2. Target clicks Accept (`15s` accept timeout); server `Misc:204-218` intercepts `accepted` and `joinBattle` messages to inject authoritative server-side party preview icons (`getTeamPreviewIcons`).
  3. Host creates server `Battle` (`BattleFunction('new', ...)`), sends `{joinBattle = battleId}` to opponent; both join via `BattleEvent('join', ...)` and optionally proceed through `Plugins.Battle.TeamPreview` (`0659.luau`).
  4. Overhead `"Battling"` title applied via `UpdateTitle` (`0054.luau:226-271`).

### 6.2 2v2 Multi-Battle Board (`ServerModules.Context.2v2Board`, `0064.luau`, 547L + `Plugins.PVP`, `0631.luau:857-1551`) `[VERIFIED]`
- Mounted on the Colosseum wall `SurfaceGui` (`ServerModules.Context`, `0063.luau:23`).
- **Remotes**: `2v2e` (lobby state updates), `2v2f` (actions: `host`, `join`, `leave`, `ready`, `kick`, `teamWith`, `start`, `updateSettings`), `2v2TPUS` (real-time Team Preview selection sync to partner at index `(i + 1) % 4 + 1`).
- **4-Player Lobby Mechanics (`0064.luau:60-260`)**:
  - Slots `1 & 3` form Team 1 (`p1` `TwoPlayerSide`); Slots `2 & 4` form Team 2 (`p2` `TwoPlayerSide`, verified in `BattleEngine:join2v2`, `0041.luau:3720-3735`).
  - Host (Slot 1) can `teamWith` (swaps Slot 3 with Slot 2 or 4), `kick` any non-host (imposes a **15-second rejoin cooldown** via `kickedAt`, `0064.luau:85, 160`), and click `Start` once all 3 other players toggle `Ready`.
  - `inviteOnly` is hardcoded to `false` (`0064.luau:213`).
- **Bugs & Exclusions `[VERIFIED]`**:
  - **UI Settings Bug (`Plugins.PVP`, `0631.luau:1491`)**: Inside the 2v2 host settings modal, the Spectate toggle callback omits the `settings2v2` parameter, accidentally mutating the **1v1** `settings` table instead of `settings2v2`.
  - **No ELO, No BP, No Spectating**: `BattleEngine:win` (`0041.luau:1586-1608, 1626-1646`), `BattleEvent:join` (`0041.luau:4679`), `SpectateBoard` (`0065.luau:96-98`), and `BattleEngine:spectate` (`0041.luau:4884`) all explicitly exclude `self.is2v2` from ELO, Win Streaks, BP payouts, and Spectating.

### 6.3 Live Battle Spectating (`ServerModules.Context.SpectateBoard`, `0065.luau`, 219L + `Plugins.PVP`, `0631.luau:1553-1652`) `[VERIFIED]`
- **Remotes**: `SpecE` (live battle list pushes), `SpecF` (fetch active battles).
- **Eligibility (`0065.luau:96-110`, `0041.luau:2040-2043, 1727-1729, 4879-4921`)**:
  - Lists active 1v1 PVP battles where `battle.pvp and battle.allowSpectate == true` (2v2 battles explicitly skipped with `--2v2specdo`).
  - Updated automatically on `Battle:start()` and `Battle:win()`.
- **Viewer Flow (`0631.luau:1553-1652`)**: Clicking a match on the Colosseum Spectate Board opens a perspective dialog (`Spectate as <name1>` / `Spectate as <name2>`), invoking `BattleFunction(battleId, 'spectate')` and launching `_p.Battle:spectate(data, 1 | 2)`. Spectators receive live `update` / `winupdate` frames (`0041.luau:3808-3813, 3823-3828`) but are blocked from firing player battle actions (`0041.luau:4696-4706`).

### 6.4 Exact ELO Rating Formula, Leaderboards, Crowns, BP Rewards & Anti-Boosting `[VERIFIED]`

#### DataStores & Configuration (`ServerModules.Elo`, `0053.luau:1-218` + `BattleEloManager`, `0048.luau:1-261`)
- Instance created via `_f.Elo:new('StandardPVPd')` (`0048.luau:13`):
  - **OrderedDataStore**: `EloRanks_StandardPVPd` — stores `math.floor(rank * 100 + 0.5)` because `allowFloatingRanks = true` (`0053.luau:14, 141`).
  - **Standard DataStore**: `EloMeta_StandardPVPd` — stores per-player `{ wins, losses, draws }` (`0053.luau:15, 169-175`).
- **Exact Parameters (`0053.luau:10-20`, `0048.luau:14-24`)**:
  - `newPlayerRank` ($R_0$) = **`800`**
  - `rankFloor` ($R_{\min}$) = **`100`**
  - `rankCeiling` = **None** (`nil`)
  - `rankLogScaleSpread` = **`400`**
  - `allowIncreaseOnLose` = **`false`** (`0053.luau:18`)
  - **Provisional games**: **None** (`NOT FOUND`).
  - **Weekly ELO Decay**: **NOT IMPLEMENTED** (`0053.luau:6-8` contains a design comment about weekly decay, but zero decay logic exists anywhere in the script).

#### Mathematical Formulas `[VERIFIED]`
Given Player 1 raw rating $R_1$ and Player 2 raw rating $R_2$ (`0053.luau:111-163`):
1. **Transformed Strengths & Expected Scores**:
   $$Q_1 = 10^{R_1 / 400}, \qquad Q_2 = 10^{R_2 / 400}$$
   $$E_1 = \frac{Q_1}{Q_1 + Q_2}, \qquad E_2 = \frac{Q_2}{Q_1 + Q_2}$$
2. **Tiered K-Factor (`BattleEloManager`, `0048.luau:20-24`)**:
   $$K(R) = \begin{cases} 32 & R < 2100 \\ 24 & 2100 \le R < 2400 \\ 16 & R \ge 2400 \end{cases}$$
3. **Rating Update (`0053.luau:130-141`)** where $S_i \in \{1\text{ (win)},\; 0.5\text{ (tie)},\; 0\text{ (loss)}\}$:
   $$R'_i = \max\!\bigl(100,\; R_i + K(R_i) \cdot (S_i - E_i)\bigr)$$
4. **Displayed Leaderboard / PlayerList Rank (`BattleEloManager:transformRank`, `0048.luau:17-19`)**:
   $$\text{DisplayRank}(R) = \left\lfloor (R - 800) \times 4 + 0.5 \right\rfloor$$
   - A new player ($R = 800$) displays as **`0`**; a player at the floor ($R = 100$) displays as **`-2800`**.

#### Top-20 Leaderboard & Crown Tiers (`BattleEloManager`, `0048.luau:26-33, 119-240`)
- Refreshes every **60 seconds** (minimum **5-second** throttle), showing only players with raw rating **$R > 800$** ($\text{DisplayRank} > 0$).
- **Overhead / Leaderboard Tiers**:
  - **Ranks 1–5**: Gold Crown (`rbxassetid://530930077`)
  - **Ranks 6–10**: Silver Crown (`rbxassetid://531031263`)
  - **Ranks 11–15**: Bronze Crown (`rbxassetid://531530967`)
  - **Ranks 16–20**: Cyan highlight (no crown)

#### BP Rewards, Win Streaks & Anti-Boosting (`DataPersistence`, `0039.luau:211-256`; `BattleEngine`, `0041.luau:1550-1625, 4540-4545, 4686-4692`) `[VERIFIED]`
- **Pairwise 1-Hour Cooldown (`PVPHourBattleHistoryV3`)**:
  - On 1v1 PVP start (`0041.luau:4686-4692`), computes sorted key `bp_id = math.min(u1, u2) .. '_' .. math.max(u1, u2)` and calls `battle:PVPBattleAwardsBP(bp_id)` (`0039.luau:211-235`).
  - Checks if `os.time() - lastBattleTime >= 3600` (1 hour); if so, records `os.time()` and returns `true` (sets `battle.awardBP = true`).
  - **Fail-Open Behavior (`0039.luau:234`)**: On DataStore error, `PVPBattleAwardsBP` defaults to returning **`true`**.
  - **Dual Gating**: `battle.awardBP` gates **BOTH** `EloManager:processMatchResult` AND `PVPWinStreak` / BP awards (`0041.luau:1554, 1574, 1615, 4541`)!
  - **No Rules/Level Restriction**: Any 1v1 PVP match passing the 1-hour pairwise check (including Level Unchanged, Level 5, Singles, Doubles, or forfeit) modifies ELO, streaks, and BP. Ties update ELO (`winnerId = nil`) without altering streaks or awarding BP (`0041.luau:1615`).
- **Win Streak & BP Formula (`PVPWinStreak`, `0039.luau:237-256`; `0041.luau:1574-1577, 4541-4545`)**:
  - On win: `incrementStreak(winner.UserId)` and `resetStreak(loser.UserId)`.
  - On `Battle:finish(winner)`:
    $$\text{BP Awarded} = \max\bigl(1,\; \min(5,\; \text{WinStreak}_{\text{winner}})\bigr)$$
  - Credited via `PlayerData:addBP(bp, true)` (`MAX_BP = 9,999`), firing `bpAwarded` to display the `"+X BP / Remember to SAVE!"` modal (`Plugins.PlayerData`, `0612.luau:49-101`).
  - Post-match rank delta is attached to each `Player` as a `StringValue` named `BattleResult` (`'win,'..wc`, `'lose,'..lc`, `'tie,'..c`, `0041.luau:1580-1585, 1620-1625`).

---

## 7. Social UI: PlayerList, Custom Chat & Bubble Chat

### 7.1 Active Custom PlayerList (`ServerStorage.Plugins.PlayerList`, `0630.luau`, 380L + `PlayerDataService`, `0061.luau:1561-1655`) `[VERIFIED]`
- **CoreGui Replacement**: Disables Roblox's built-in PlayerList via `StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.PlayerList, false)` (`0630.luau:33`) and mounts into `Utilities.simulatedCoreGui`.
- **Columns & Context Switching (`0630.luau:62-215`)**:
  - **Left Icon**: Displays either a hardcoded custom staff/VIP/YouTuber icon from `badgesByPlayerId` (`0061.luau:1596-1633` — **33 UserIds**, including fork staff `zak` `[0]`, `cub`, `carla`, `syv`, `buildingepic`, testers, plus original PBB devs/creators) OR the player's highest earned Gym Badge (`1–8`).
  - **Center**: Player Username (clickable in `battle` and `trade` contexts to initiate 1v1 PVP or Trade requests).
  - **Right Column**: Shows **Pokédex Owned** count in `adventure`/`trade` contexts, or **Transformed ELO Rank** (`Rank`) in `battle` context (`0630.luau:104-120`, `0061.luau:1636-1648`).
- **Toggle & Mobile**: Clicking the top-right header (`Y < 0` in GuiInset area) toggles `Hide Players` / `Show Players` (`0630.luau:290-335`). Hidden by default on phones (`Driver`, `0610.luau:291`).
- **Overhead Status Titles (`ServerModules.Misc`, `0054.luau:226-271`)**: Server creates a `BillboardGui` above player heads showing `"Battling"` or `"Trading"` when `UpdateTitle` is fired.

### 7.2 Legacy Dead 2015 Roblox CoreScripts (`ServerStorage.Stuff.*`) `[VERIFIED — INACTIVE / DEAD CODE]`
Inspection of `ReplicatedFirst.Chat` (`0029.luau:1-8`) and `ServerStorage.Driver` (`0610.luau:292, 406`) proves the live game uses **Roblox's native Chat & BubbleChat** (`ClassicChatEnabled = true, BubbleChatEnabled = true`, `StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.Chat, true)`, and `StarterGui:SetCore('ChatMakeSystemMessage', ...)`). The three scripts inside `ServerStorage.Stuff` are **unreferenced legacy 2015 Roblox CoreScript dumps**:

1. **`ServerStorage.Stuff.PlayerList` (`0451.luau`, 1,607L)** `[VERIFIED — DEAD]`:
   - 2015 Roblox CoreScript (`PlayerlistModule.lua` v1.3 by `jmargh`).
   - Calls CoreScript-privileged APIs that fail in normal LocalScripts: `CoreGui.RobloxGui`, `HttpRbxApiService:GetAsync("user/following-exists?userId=...&followerUserId=...")` (`L511`), `Player:GetFriendStatus`, `ContextActionService:BindCoreAction`.
   - Contains Roblox Admin Group `1200769` check (`L115`) and a hardcoded `ADMINS` dictionary where the fork injected `['22875524'] = true` (`coolzak35`, `L129`).
2. **`ServerStorage.Stuff.PlayerChat` (`0452.luau`, 2,541L)** `[VERIFIED — DEAD]`:
   - 2015 Roblox CoreScript (`Chat.lua` by `SolarCrane`) with `NON_CORESCRIPT_MODE = true` (`L17`) and `FORCE_CHAT_GUI = true` (`L18`).
   - Checks `player:IsInGroup(1200769)` (`L270`) to render gold chat text for Roblox admins. Never cloned or required by `Misc` or `Driver`.
3. **`ServerStorage.Stuff.BubbleChat` (`0453.luau`, 684L)** `[VERIFIED — DEAD]`:
   - 2015 Roblox CoreScript (`BubbleChat.lua` by `jeditkacheff`).
   - Its primary `Players.PlayerAdded` / `ChatService.Chatted` event connections are explicitly commented out (`L653-654`), confirming it is completely inert.

---

## 8. Per-Script Summary Table

### 8.1 Assigned Partition `D4_UI_MENU_TRADE_PVP` (All 30 Scripts) `[VERIFIED]`
> **Count Reconciliation**: The task brief referenced "all 32 scripts", whereas `script_partition.json:226-257` under key `D4_UI_MENU_TRADE_PVP` contains exactly **30 scripts** (`19,500+` total lines). All 30 scripts were read 100% line-by-line, along with 20 server/shared/data companion scripts (Table 8.2) to achieve full server-client verification.

| # | File | Full Path | Lines | Status | Primary Responsibility & Key Findings |
|---:|---|---|---:|---|---|
| 1 | `0049.luau` | `ServerScriptService.ServerModules.TradeManager` | 407 | Active (Server) | Trade session lifecycle, offer relay, party snapshot validation, dual save (non-atomic rollback hazard `L295`), `TradeHistory` logging, `p2tarde` typo (`L122,329`), nil-guard & `ready`-check gaps. |
| 2 | `0053.luau` | `ServerScriptService.ServerModules.Elo` | 218 | Active (Server) | Generic ELO engine (`EloRanks_*`, `EloMeta_*`), $Q=10^{R/400}$, floor `100`, start `800`, `allowIncreaseOnLose=false`, weekly decay unimplemented (`L6-8`). |
| 3 | `0064.luau` | `ServerScriptService.ServerModules.Context.2v2Board` | 547 | Active (Colosseum) | 4-player 2v2 Doubles lobby wall (`2v2e`/`2v2f`/`2v2TPUS`), host `teamWith`, `kick` (15s cooldown `L85,160`), `inviteOnly=false`, launches `TwoPlayerSide` battle. |
| 4 | `0065.luau` | `ServerScriptService.ServerModules.Context.SpectateBoard` | 219 | Active (Colosseum) | Live Colosseum Spectate Board (`SpecE`/`SpecF`); tracks 1v1 PVP battles with `allowSpectate==true`; 2v2 spectating explicitly skipped (`L96-98`). |
| 5 | `0451.luau` | `ServerStorage.Stuff.PlayerList` | 1,607 | **Dead Legacy** | Unmodified 2015 Roblox CoreScript (`PlayerlistModule` v1.3); uses `HttpRbxApiService` (`user/following-exists?`), group `1200769`, fork admin `22875524` (`L129`). |
| 6 | `0452.luau` | `ServerStorage.Stuff.PlayerChat` | 2,541 | **Dead Legacy** | 2015 Roblox CoreScript (`Chat.lua`, `NON_CORESCRIPT_MODE=true`); group `1200769` gold text. Replaced by native Roblox chat (`ReplicatedFirst.Chat`, `0029.luau`). |
| 7 | `0453.luau` | `ServerStorage.Stuff.BubbleChat` | 684 | **Dead Legacy** | 2015 Roblox CoreScript (`BubbleChat.lua`); `PlayerChatted`/`ChatService.Chatted` hooks commented out (`L653-654`). |
| 8 | `0615.luau` | `ServerStorage.Plugins.AnimatedSprite` | 194 | Active (Client) | v3.3 `RunService.Stepped` spritesheet animator; multi-sheet 1×1px prefetch cache (`L35-46`); auto-destroys when unparented (`L145-148`). |
| 9 | `0624.luau` | `ServerStorage.Plugins.RoundedFrame` | 389 | Active (Client) | Pre-`UICorner` 6-part rounded rect/button/pill (`HorizontalBar`), `'gyr'` animated fillbars (`L280-356`), phone corner radius `5` vs `10`, auto-cleanup. |
| 10 | `0627.luau` | `ServerStorage.Plugins.Trade` | 196 | Active (Client) | Client trade network session wrapper (`TradeEvent`/`TradeFunction`), bridges `TradeManager` events to `TradeGui`. |
| 11 | `0630.luau` | `ServerStorage.Plugins.PlayerList` | 380 | Active (Client) | Custom PlayerList replacing CoreGui (`L33`); displays Gym Badge or 33 staff/VIP icons + `Pokedex`/`Rank` column; click-to-PVP/Trade; top-right hide toggle. |
| 12 | `0631.luau` | `ServerStorage.Plugins.PVP` | 1,655 | Active (Client) | Full 1v1 PVP modal (4 level caps, Singles/Doubles, 14/9 arenas, Team Preview, Spectate), 2v2 lobby UI (`settings2v2` Spectate toggle bug `L1491`), Spectate perspective picker. |
| 13 | `0633.luau` | `ServerStorage.Plugins.Menu` | 2,964 | Active (Client) | Main Menu drawer (`"ook[e']dex"` typo `L472`; `not Menu.open` bug `L513`), Party screen & drag reorder, Summary + Egg Watch, Moves drawer (reordering disabled `L2022`), EV/IV Hex Radar (`StatViewer`), Move Relearner. |
| 14 | `0634.luau` | `ServerStorage.Plugins.Menu.BPShop` | 315 | Active (Client) | Colosseum BP Shop UI (`MAX_BP=9999`), 37-item catalog, unused TM & `TenBP`/`FiftyBP` Robux handlers (`L143-170`). |
| 15 | `0635.luau` | `ServerStorage.Plugins.Menu.Bag` | 1,652 | Active (Client) | 6-tab normal Bag + 3-row Battle Bag (blocked in PVP/2v2 `L890`), 26-col icon sheet `670452361`, max stack 99, infinite TMs, Give/Take/Toss/Sell, Register stubbed (`L356`). |
| 16 | `0636.luau` | `ServerStorage.Plugins.Menu.Options` | 494 | Active (Client) | Autosave toggle, Reduced Graphics toggle, Get Unstuck (180s cooldown + context/chunk routing), OwnerAdmin dynamic UI hook (`L339-361,467-491`), WearableBag commented (`L363-412`). |
| 17 | `0637.luau` | `ServerStorage.Plugins.Menu.Options.WearableBag` | 64 | **Disabled Stub** | 6 backpack/satchel cosmetic definitions & `getPokeballs()`; `wear()`/`remove()` commented out; server `WBag` disabled for R15 (`0054.luau:305-388`). |
| 18 | `0638.luau` | `ServerStorage.Plugins.Menu.PC` | 1,189 | Active (Client) | PC Storage UI (8 base / 50 `MoreBoxes` boxes), 22 wallpapers (11 forked bacon/zacian), batch drag/move/release, mini-box `y*6` bug (`L721`), Marking todo (`L244`), Silvent Porygon easter egg (`L822-835,915-937`, skipped on touch). |
| 19 | `0639.luau` | `ServerStorage.Plugins.Menu.Pokedex` | 681 | Active (Client) | 738-species Pokédex grid, 11 zoom levels (default 6×4), animated sprite + cry + `PokedexExtended` overlay; no shiny/forme/search. |
| 20 | `0640.luau` | `ServerStorage.Plugins.Menu.RTD` | 796 | Active (Client) | Multi-place teleporter (Adventure/Colosseum/Trade Resort; old placeIds), friend list + username search (`GetPlayerPlaceInstanceAsync`), Guest/`hasIllegalPokemon`/Save guards, `self.willOverwriteIfSaveFlag` bug (`L417`). |
| 21 | `0641.luau` | `ServerStorage.Plugins.Menu.RoPowers` | 1,094 | Active (Client) | 7 Ro-Power groups (Group 6 Catch retired `L63`), Lv1–2, 1h duration, personal only, `os.time()` vs `tick()` bug (`L105-107`); paired with critical single-DevProduct server bug (`0474.luau:102-111`). |
| 22 | `0642.luau` | `ServerStorage.Plugins.Menu.TrainerCard` | 350 | Active (Client) | Trainer Name edit (`promptTextInput`, max 16, `'AurS'` fallback), UserId, Dex, Money, BP (post-Badge 1), 8 Badges, legacy Avatar `Ashx` thumb; no playtime (blank 5th bar `L158-165`). |
| 23 | `0643.luau` | `ServerStorage.Plugins.Menu.Map` | 265 | Active (Client) | 14 Roria flyable towns/cities (`5329463846`), unlock event flags, touch double-tap (`L129-139`), `GenericFly` 180° arc swoop animation. |
| 24 | `0644.luau` | `ServerStorage.Plugins.Menu.MovesOutsideBattle` | 27 | Active (Client) | Only implements `fly` (Badge 4 + outdoors + `canFly~=false`); other field moves are contextual overworld RPCs. |
| 25 | `0645.luau` | `ServerStorage.Plugins.Menu.Shop` | 489 | Active (Client) | Buy/Sell/Cancel Mart UI, supports standard Mart, `pbemp`, `stnshp`, `bpstore`, plus Robux "Buy [$]" modal (10k–200k P, `L390-486`). |
| 26 | `0646.luau` | `ServerStorage.Plugins.TradeMatching` | 474 | Active (Client) | Trade Resort matchmaking UI & `TradeRequest` state tracker (60s request expiry `L354`, 15s accept timeout `L304`). |
| 27 | `0652.luau` | `ServerStorage.Plugins.ToggleButton` | 264 | Active (Client) | 2.5:1 pill toggle supporting mouse & touch tap/drag, gray-to-green interpolation, `ValueChanged` signal. |
| 28 | `0665.luau` | `ServerStorage.Plugins.Dragger` | 84 | Active (Client) | Click vs drag detector (`0.03 * Y` threshold); **missing `Touch` in `InputEnded` (`L7-11`)**, breaking drag on mobile. |
| 29 | `0666.luau` | `ServerStorage.Plugins.TradeGui` | 791 | Active (Client) | 4×4 offer tray, 5s anti-scam ready countdown, client-only `untradable` & egg-only guards (`L120-143,220`), transfer animation, post-trade evolution trigger (`L747-755`), documented soft-lock (`L6-20`). |
| 30 | `0693.luau` | `StarterGui.ScreenGui.Frame.Work` | 34 | Legacy (Client) | Static StarterGui shutdown countdown (`ShuttingDownEvent`, `TimeLeftForShut = 200`); coexists with `Driver` procedural `ShutdownEvent` banner. |

### 8.2 Cross-Referenced Companion Scripts Verified During D4 Analysis `[VERIFIED]`
| File | Full Path | Lines Read | Purpose in D4 Verification |
|---|---|---:|---|
| `0029.luau` | `ReplicatedFirst.Chat` | 1–8 (all) | Confirmed native Roblox Classic + BubbleChat enabled (`Stuff` chat/bubble scripts dead). |
| `0039.luau` | `ServerScriptService.ServerModules.DataPersistence` | 1–319 (all) | Verified `ROPowerBackups`, `PVPHourBattleHistoryV3` (1h fail-open), `PVPWinStreak`. |
| `0040.luau` | `ServerScriptService.ServerModules.Marketplace` | 1–37 (all) | Verified DevProduct/GamePass purchase routing into `PlayerDataService`. |
| `0041.luau` | `ServerScriptService.ServerModules.BattleEngine` | 1200–2600, 3450–4968 | Verified `Battle:win`, `Battle:finish`, `BattleEvent:join`, ELO/BP/streak/2v2/Spectate gating, `BattleResult` StringValue. |
| `0048.luau` | `ServerScriptService.ServerModules.BattleEngine.BattleEloManager` | 1–261 (all) | Verified `StandardPVPd`, K-factor (`32/24/16`), `transformRank`, Top-20 & Gold/Silver/Bronze crowns. |
| `0050.luau` | `ServerScriptService.ServerModules.DataService` | 1–450 | Verified `ItemMeta` merge (`sellPrice`, `bagCategory`, `battleCategory`) & `Database.Machines`. |
| `0054.luau` | `ServerScriptService.ServerModules.Misc` | 1–451 (all) | Verified `Launch` UI injection, `BattleRequest`/`TradeRequest` relay, `UpdateTitle`, `GetPlayerPlaceInstanceAsync`, disabled `WBag`. |
| `0055.luau` | `ServerScriptService.ServerModules.PCService` | 1–322 (all) | Verified atomic `pc.ch` commit, Sky Shaymin revert, PC heal, client-only party healthiness TODO. |
| `0061.luau` | `ServerScriptService.ServerModules.PlayerDataService` | 1–4281 (all) | Verified Bag cap 99, Premier Ball bonus, `MAX_MONEY`/`MAX_BP`, PC `8/50/63` boxes + `PC_HasSpace` bug, Dex badges, Ro-Powers loop bug & `-20s` penalty, `performTrade` Stamp/nickname stripping & untradable TODO, `badgesByPlayerId` (33 IDs). |
| `0062.luau` | `ServerScriptService.ServerModules.PlayerDataService.GetShop` | 1–260 (all) | Verified exact Mart, `pbemp`, `stnshp`, `bpstore`, and `bp` (37 items) catalogs & prices. |
| `0063.luau` | `ServerScriptService.ServerModules.Context` | 1–68 (all) | Verified multi-place `context` detection (`adventure`/`battle`/`trade`) & `2v2Board`/`SpectateBoard` mounting. |
| `0066.luau` | `ServerScriptService.ServerModules.OwnerAdmin` | 1–147 (all) | Verified `OwnerAdmin:hello` & `getUI` dynamic cloning of `ClientUI` into `PlayerGui`. |
| `0082.luau` | `ServerScriptService.ServerModules.OwnerAdmin.ClientUI` | 1–100 | Verified dynamic OwnerAdmin UI entry (`Admin:open(onClose)`). |
| `0090.luau` | `ServerStorage.Utilities` | 1–1114 (all) | Verified 5 procedural `ScreenGui`s, `Create`, `Write`, `Tween`, `isPhone`, `isTouchDevice`, `promptTextInput`. |
| `0117.luau` | `ServerStorage.Data.ItemMeta` | 1–60 | Verified explicit `sell_price` CSV ratios (50% standard, Paralyze Heal 66.7%, Rare Candy 12%, Master Ball unsellable). |
| `0468.luau` | `ServerStorage.Todo.Menu Bugs` | 1–22 (all) | Verified documented Menu-overlap exploit reports (`AntiBoomz0r`). |
| `0473.luau` | `ServerStorage.src.UsableItemsClient` | 1–197 (all) | Verified out-of-battle usable items (`expshare`, `repel`×3, `gracidea`, heals, berries, `rarecandy`, 10 evo stones). |
| `0474.luau` | `ServerStorage.src.Assets` | 1–272 (all) | Verified RTD place IDs, GamePass IDs (`StatViewer`, `MoreBoxes`), Dex badge IDs, single Ro-Powers DevProduct ID `1057673873`. |
| `0610.luau` | `ServerStorage.Driver` | 1–418 (all) | Verified `layerGuis`, phone PlayerList hide, duplicate `ShutdownEvent` banner, Core Chat enabled, debug keys `p/b/t`. |
| `0612.luau` | `ServerStorage.Plugins.PlayerData` | 1–366 (all) | Verified `ReceivedRTD` unlock (`rtd:enable()`), `bpAwarded` toast, `ItemProductPurchased` notification. |
