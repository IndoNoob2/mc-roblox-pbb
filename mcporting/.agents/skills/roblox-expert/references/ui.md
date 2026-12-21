# UI

Responsive layout, safe areas, gamepad navigation and UI motion. Layout and input APIs are verified. The polish heuristics (spacing scales, touch sizes, contrast) are borrowed from Apple HIG, WCAG and common practice, not Roblox rules, and are labelled as such.

## Contents

- Layout engine
- Responsive recipe
- Safe areas
- Design tokens and polish
- States every control needs
- Motion
- Gamepad and focus
- Text and images
- Performance
- Frameworks
- Accessibility
- UNVERIFIED

## Layout engine (VERIFIED)

- `UDim2` is Scale plus Offset per axis. Prefer Scale for container sizes and Offset for fixed details (strokes, icon padding).
- `UIListLayout`: `FillDirection`, `SortOrder` (LayoutOrder or Name), `Padding` (UDim, between items only; use `UIPadding` for edges), `Wraps` (default false), `HorizontalFlex` / `VerticalFlex` (`UIFlexAlignment`: None, Fill, SpaceAround, SpaceBetween, SpaceEvenly), `ItemLineAlignment`. Adding a layout overrides siblings' Position, Rotation and Size. `HorizontalPadding` / `VerticalPadding` are hidden and not scriptable.
- `UIFlexItem`: `FlexMode` (`UIFlexMode`: None, Grow, Shrink, Fill, Custom), `GrowRatio` and `ShrinkRatio` (apply only in Custom). Defaults changed in build 731 (2026-07-21), so **set `FlexMode` explicitly**. Flex costs slightly more when resizing or adding and removing items. `UIGridLayout` may be better for strict grids.
- `UIScale` multiplies the parent's absolute size and scales children, including `UIStroke` and `UICorner`.
- `AutomaticSize` (None, X, Y, XY) respects `AnchorPoint` and treats `Size` as a minimum. `ScrollingFrame` uses `AutomaticCanvasSize`.
- `UISizeConstraint` and `UIAspectRatioConstraint` override layout sizing. A `UISizeConstraint` on a flex child can silently break `Fill` or `Grow` (CONVENTION from the docs' behavior notes).
- `UITextSizeConstraint` pairs with `TextScaled`. A min text size below 9 is hard to read.
- `CanvasGroup`: `GroupColor3`, `GroupTransparency`. Descendants flatten into one texture only when the LayerCollector `ZIndexBehavior` is `Sibling`. It uses extra texture memory limited by the client's quality level and renders blank if exceeded. Use a static size (a size change needs a new texture). `ClipsDescendants` is always true.

## Responsive recipe (CONVENTION)

1. A Scale-sized container (for example `UDim2.fromScale(0.3, 1)`) with `UISizeConstraint` for min and max pixel size.
2. `UIListLayout` or `UIGridLayout` inside it.
3. Children use `UIAspectRatioConstraint` and Scale or `FlexMode`.
4. `FlexMode = Fill` on one child beside fixed-size siblings replaces hand-computed remaining width.
5. `UITextSizeConstraint` on `TextScaled` text (min about 12 to 14 in practice).
6. Optional global `UIScale` per device class (phone, tablet, desktop, console) driven by viewport size.
7. Test at phone portrait and landscape, tablet, desktop, and console (10-foot) sizes using Studio's device emulator.

Mobile guidance from the docs (VERIFIED): default controls occupy the bottom-left and bottom-right corners; thumb reach differs by device; place custom buttons relative to the jump button; show only vital information during gameplay; use proximity prompts for contextual actions.

## Safe areas (VERIFIED, robloxapi mirror and GuiService docs)

- `ScreenGui.ScreenInsets` defaults to `CoreUISafeInsets`. `Enum.ScreenInsets`: `None`, `DeviceSafeInsets`, `CoreUISafeInsets` (recommended for interactive or important UI), `TopbarSafeInsets`.
- Use `CoreUISafeInsets` for HUDs and menus. Use `None` only for decorative full-bleed backdrops, in a separate ScreenGui.
- Do not use `IgnoreGuiInset` or `SafeAreaCompatibility = FullscreenExtension` in new UI.
- `GuiService:GetGuiInset()` returns two Vector2. `GuiService.TopbarInset` is a Rect (watch it with `GetPropertyChangedSignal`). `GuiService:GetInsetArea(ScreenInsets)` exists. `GuiService:IsTenFootInterface()` detects console.
- `ScreenGui.DisplayOrder` (default 0) sets layering between ScreenGuis. `ResetOnSpawn` is inherited from LayerCollector. Set it false for menus that must survive respawn.

## Design tokens and polish

These are design heuristics, not Roblox rules (CONVENTION):

- One spacing scale: 4, 8, 12, 16, 24.
- One font family, three or four sizes.
- Consistent `UICorner` radius and `UIStroke` weights.
- A small color token set: background, surface, border, text primary, text secondary, accent, success, warning, danger, disabled. Keep them in one `Theme` module, not scattered literals.
- Touch targets: Apple HIG minimum is 44x44 pt (VERIFIED from Apple docs). WCAG 2.2 AA (2.5.8) requires 24x24 CSS px. A 44 to 48 px minimum hit area on phones is a defensible default.
- Contrast: 4.5:1 for normal text, 3:1 for large text (VERIFIED from Apple HIG and WCAG). Do not rely on color alone to carry meaning.
- Press sound on primary actions. Distinct empty, loading and error states.

```lua
--!strict
local Theme = {
	color = {
		background = Color3.fromRGB(18, 20, 26),
		surface = Color3.fromRGB(30, 33, 42),
		accent = Color3.fromRGB(94, 160, 255),
		text = Color3.fromRGB(240, 242, 247),
		textMuted = Color3.fromRGB(160, 166, 180),
		danger = Color3.fromRGB(235, 87, 87),
	},
	space = { xs = 4, sm = 8, md = 12, lg = 16, xl = 24 },
	radius = UDim.new(0, 8),
}

return Theme
```

(Illustrative values. Use the project's own palette when it has one.)

## States every control needs

Default, hover, pressed, focused or selected (gamepad), disabled, loading. Data views also need empty and error states. Provide all of them before calling a control done.

## Motion

- Tween on the client. Server tweens replicate every frame.
- Keep `UIAspectRatioConstraint` in place during size tweens. Chain with `Tween.Completed`.
- Interruptible: keep the active tween per (instance, property group) and cancel it before starting another.

```lua
--!strict
local TweenService = game:GetService("TweenService")

local active: { [Instance]: Tween } = {}
local info = TweenInfo.new(0.12, Enum.EasingStyle.Quad, Enum.EasingDirection.Out)

local function animate(target: Instance, goals: { [string]: any })
	local previous = active[target]
	if previous then
		previous:Cancel()
	end
	local tween = TweenService:Create(target, info, goals)
	active[target] = tween
	tween.Completed:Once(function()
		if active[target] == tween then
			active[target] = nil
		end
	end)
	tween:Play()
end
```

Clean `active` when the instance is destroyed (use a weak-key table `setmetatable(active, { __mode = "k" })` or clear on `Destroying`).

- Hover and press: 80 to 150 ms, Quad or Sine Out. Panels opening: 150 to 250 ms. Avoid long animations on frequent actions. These durations are CONVENTION.
- Springs beat tweens for interactive and moving targets because they are interruptible and keep velocity. Community libraries: spr (`spr.target(obj, dampingRatio, undampedFrequency, props)`; damping below 1 overshoots, 1 is critical), Flipper (`Flipper.Spring.new(target, { frequency, dampingRatio })`; README press example frequency 5 damping 1). Or write a small analytic critically damped spring and drive it from one PreRender connection that stops when everything settles.
- `TweenService:SmoothDamp` exists for number, Vector2, Vector3 and CFrame (not UDim2 or Color3). Spring and Bezier EasingStyles are new and unverified.
- Typewriter text: tween `MaxVisibleGraphemes`. Strip RichText tags before counting.
- Honor `GuiService.ReducedMotionEnabled` (VERIFIED, read-only): set tween time to 0 or swap motion for a fade when it is true.
- Never animate `CanvasGroup` size every frame. Do not tween many GuiObjects per frame when one `UIScale` or `GroupTransparency` would do.

## Gamepad and focus (VERIFIED, GuiService docs)

- `GuiService.SelectedObject` (can become nil if the object leaves the screen), `AutoSelectGuiEnabled`, `GuiNavigationEnabled`, `SelectionGained`, `SelectionLost`.
- `GuiService:Select(instance)` picks the descendant with the lowest `SelectionOrder` (ties: topmost, then leftmost). A 2022 report said `Select` on generic instances ignored `SelectionOrder`; the workaround was `Select(PlayerGui)`. Current status is UNVERIFIED.
- `GuiObject.NextSelectionUp/Down/Left/Right`, `SelectionImageObject`, `Selectable`.
- `SelectionGroup` with `SelectionBehaviorUp/Down/Left/Right` set to `Stop` traps focus (default is `Escape`).

Modal dialog recipe (CONVENTION): `SelectionGroup = true` with all four behaviors `Stop`; on open store the old `SelectedObject` and call `GuiService:Select(dialog)`; on close restore the stored object. Every interactive element must be reachable and visibly focused with a gamepad.

Use the Input Action System (`InputContext`, `InputAction`, `InputBinding`) for input in new projects.

## Text and images (VERIFIED)

- Use `Font` (`Font.fromName`, `Font.new`) not `FontFace` as a type name. `TextService:GetTextBoundsAsync` for measuring (yields). `FilterStringAsync` throws if the user is not on the server.
- RichText needs `RichText = true`. Tags: `b i u s br uppercase smallcaps mark stroke font`.
- `UIStroke` is the modern text and border stroke. `Color`, `Thickness`, `Transparency` are tweenable.
- ImageLabel: `ScaleType` (default Stretch), 9-slice with `ScaleType = Slice` and `SliceCenter` (the 9-slice editor's offsets differ from `SliceCenter` values), sprite sheets via `ImageRectOffset` / `ImageRectSize`.
- Texture memory scales with pixel count (1024x1024 is 4x 512x512). Most images need at most 512x512, minor ones under 256x256.
- `UIDragDetector` (`DragStyle` TranslateLine, TranslatePlane, Rotate, Scriptable) handles dragging without custom input code. It does not work in Studio while the Select, Move, Scale or Rotate tools are active.

## Performance

- Event-driven updates. Do not rewrite GuiObject properties every frame when nothing changed.
- Batch changes. Avoid giant `CanvasGroup`s. Pool rows in long lists with a `ScrollingFrame` (row virtualization is the standard approach).
- One shared PreRender or Heartbeat connection for many animating elements. Disconnect when idle.
- Sprite sheets reduce instances and memory. Prefer 0 or 1 transparency.

## Frameworks (VERIFIED repository status)

- Roact is archived. Use react-lua (jsdotlua community fork of the React 17.x port), Fusion 0.3 (`Value`, `Computed`, `Observer`, `Tween`, `Spring`), Vide (Solid-inspired, marked pre-release at 0.4.1), or plain Instances. Iris is immediate-mode and suits dev and admin panels.
- Choose by project (CONVENTION): plain Instances plus a small helper for HUDs under about 10 screens; react-lua for teams that know React; Fusion or Vide for fine-grained reactivity; Iris for tools. If the project already uses one, keep using it.

## Accessibility

- Scale text; do not go below readable sizes. Keep contrast. Do not use color alone. Honor `GuiService.ReducedMotionEnabled`, `GuiService.PreferredTransparency` (multiply your background transparency by it) and `GuiService.PreferredTextSize` (`TextScaled` text and `UITextSizeConstraint` bounds do not grow with it, so prefer `AutomaticSize` and wrapping). Keep targets large enough. Support gamepad navigation. Roblox screen-reader APIs: none found, UNVERIFIED.

## UNVERIFIED: check before relying on it

- `UICorner`, `UIGradient`, `UIGridLayout`, `UIPageLayout`, `UITableLayout`, `UIPadding` details, `GuiObject.SizeConstraint` values, `ZIndexBehavior` semantics, `SurfaceGui` and `BillboardGui` specifics, `ViewportFrame`, `TextScaled` and `TextTruncate`, `UIStroke` defaults and `ApplyStrokeMode`.
- Builder Sans, Builder Mono and Gotham availability, `Enum.Font` versus `Font` guidance, console 10-foot UI guidance.
- Spring and Bezier EasingStyle semantics. `TweenService` PlaybackState and Cancel details beyond common use.
- Fusion, Vide and react-lua package names and versions for Wally or pesde. Whether the `Select` and `SelectionOrder` bug is fixed.
