# UI & USER EXPERIENCE ARCHITECTURE (PHASE 10)

> **Verification Status:** `VERIFIED` — Complete audit of all `856` static UI instances (`UI_COMPONENT_INVENTORY.csv`) AND the full procedural GUI framework (`ServerStorage.Utilities`, `FontDisplayService`, `RoundedFrame`, `ToggleButton`, `AnimatedSprite`, `Dragger`, `Plugins.Menu*`, `BattleGui`, `NPCChat`, `TradeGui`, `PVP`, `PlayerList`, `OwnerAdmin.ClientUI`, `Loading`, `DoorAndCameraController`).

---

## 1. Procedural-First UI Architecture (`VERIFIED`)

A critical structural finding of this audit is that **98%+ of the playable game UI does NOT exist in `StarterGui` at edit time**:
- `StarterGui` contains only **2 minimal `ScreenGui`s** (7 descendants total: a legacy shutdown countdown banner `StarterGui.ScreenGui.Frame.Work` and a single empty `TextLabel`).
- Instead, `ServerStorage.Utilities` (`SCR_0090`) procedurally instantiates **5 layered `ScreenGui`s** inside `player.PlayerGui` at runtime:
  1. **`BackGui`** — background overlays, HUD layers, fade backdrops (`topInset = math.max(64, GuiService:GetGuiInset().Y)`).
  2. **`MainGui`** (+ `FadeGui`) — primary menus, battle HUD, dialogues, PC, Bag, Pokédex, Trade, PvP, Shops, Ro-Powers, RTD, Map, Trainer Card, Options, Mining, PB Stamps.
  3. **`FrontGui`** — modal dialogs, confirmations, notifications, `Utilities.promptTextInput` (`UICorner`-styled modern prompt), `OwnerAdmin` floating panel.
  4. **`SoundContainer`** — client UI/BGM/cry `Sound` instances.
  5. **`SimulatedCoreGui`** — custom `Plugins.PlayerList` replacing Roblox CoreGui PlayerList.
- Additionally, `ReplicatedFirst.Loading` (`0028`) creates `LoadingGui`, and `StarterPlayerScripts.DoorAndCameraController` (`0734`) creates `MitisDoorFadeGui` (decoupled from `Utilities.FadeOut`).

---

## 2. Custom UI Primitives & Styling System (`VERIFIED`)

| Component | Script | Mechanism & Styling Details |
|---|---|---|
| **DSL Builder** | `Utilities.Create` (`0090`) | Declarative Lua constructor `create 'Frame' { Size=..., Position=..., Parent=... }` |
| **Bitmap Font Renderer** | `Utilities.FontDisplayService` (`0093`–`0095`) | Renders text as grids of `ImageLabel` sprites sliced from `Avenir` atlas (`rbxassetid://5011545323`), supporting `[e']` (`é`), `[M]`, `[F]`, `[$]`, auto-replacing `Pokemon -> Pok[e']mon` and `Flabebe -> Flab[e']b[e']`, typewriter `AnimationRate`, word-wrap, and `Scaled` alignment |
| **Rounded Panels** | `Plugins.RoundedFrame` (`0624`) | Pre-`UICorner` 6-part rounded rectangle (2 overlapping `Frame`s + 4 circular corner `ImageLabel`s) with optional `Button = true`, `MouseButton1Click`, and dynamic `CornerRadius` |
| **Toggle Switches** | `Plugins.ToggleButton` (`0652`) | Animated binary toggle used in `Menu.Options` (Autosave, Reduced Graphics) and `Menu.Bag` (Exp. Share) |
| **Animated Sprites** | `Plugins.AnimatedSprite` (`0615`) | Multi-sheet sprite-sheet frame stepper driven by `RenderStepped` for `GifData` (`2,042` entries, `3,361` sheets) |
| **Drag & Drop** | `Plugins.Dragger` (`0656`) | Mouse-drag controller used in `Menu.PC` & `Menu.Party` (**BUG `0656:L7-11`:** `InputEnded` omits `Enum.UserInputType.Touch`, breaking drag-drop completion on mobile!) |
| **Tween Engine** | `Utilities.Tween` (`0090` + `Timing` `0092`) | Custom frame-loop interpolator with 22 easing curves + cubic-bezier solver (does not use Roblox `TweenService` except in `DoorAndCameraController`) |

---

## 3. Static Edit-Time UI Inventory (`856` Instances in `UI_COMPONENT_INVENTORY.csv`) [`VERIFIED`]

| Container | Class | Descendants | Active Status | Role |
|---|---|---:|---|---|
| `Workspace.AdminPanel.AdminPanel` | `ScreenGui` | 129 | Active (Broken) | Legacy admin panel (Ban, Unban, Kick, Shutdown, arbitrary DataStore editor) |
| `ServerStorage.Stuff.VoltorbFlip` | `ScreenGui` | 223 | **UNUSED / BROKEN** | Unintegrated 5×5 arcade minigame (`tile.Image == Backfaces[false]` crash) |
| `ServerStorage.ThirdParty.RorianBraviary.RBModule.RorianBraviary` | `ScreenGui` | 66 | Active (Anthian) | Third-party Roblox avatar catalog clothing browser |
| `StarterGui.ScreenGui` (#1) | `ScreenGui` | 6 | Legacy | Duplicate shutdown countdown bar (`Frame.Work`, relies on disabled `ShutdownWarning`) |
| `StarterGui.ScreenGui` (#2) | `ScreenGui` | 1 | Empty/Unused | Single `TextLabel` |
| `ServerStorage.MapChunks.chunk4.Wsly.Head.ChatGui` | `BillboardGui` | 8 | Active (chunk4) | Overhead NPC speech bubble |
| `SurfaceGui` across `MapChunks` / `Indoors` / `SubContexts` | `SurfaceGui` | 292 (+children) | Active | In-world signs, TVs, PC screens, Colosseum 2v2/Spectate boards, Poké Mart displays |

---

## 4. Responsiveness, Input & Accessibility Audit (`VERIFIED`)
- **Responsive Scaling:** Relies on `UDim2` relative scale positioning + `Utilities.isPhone()` (`AbsoluteSize.X <= 640`, which hides `Plugins.PlayerList` and resizes menu panels) and `Utilities.isTouchDevice()` (which **skips the entire `RotomGBC` Lavender Town cutscene** and locks out the Silvent `chunk3` Porygon PC easter egg).
- **Keyboard & Gamepad Support:** **Zero gameplay menu hotkeys** (only dev debug keys `p`/`b`/`t` in `Driver:L382-399`) and **zero gamepad `GuiService` focus navigation** (`consoleEnabled = false` in universe config).
- **Known UI Bugs (`VERIFIED`):**
  1. Literal typo `"ook[e']dex"` in `Plugins.Menu:L472`.
  2. Dead guard `if not Menu.open` checks the function reference instead of `Menu.isOpen` (`Menu:L513`).
  3. `Menu:L2022` explicitly disables party move reordering.
  4. `Menu.PC` mini-box drag-drop uses `y*6` instead of `y*5` (`PC`).
  5. `Menu.TrainerCard` leaves 5th stat bar blank (no playtime tracked) and queries deprecated `Thumbs/Avatar.ashx`.
  6. `Menu.Options` `WearableBag` completely disabled (`-- R15 DOESN'T HAVE A "Torso"`).
  7. `Todo.Menu Bugs` (`0468`) documents unpatched menu-overlap/soft-lock exploits (e.g., opening menu during fade/battle/trade).
  8. `ServerStorage.Stuff.{PlayerList, PlayerChat, BubbleChat}` are **dead 2015 Roblox CoreScripts**; active chat uses native Roblox Legacy Classic+Bubble chat (`ReplicatedFirst.Chat`).
