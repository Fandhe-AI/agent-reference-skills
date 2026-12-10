---
source: https://www.electronjs.org/docs/latest/api/view
---

# View

Create and layout native views. Class `View`: a basic native view. Process: Main. This module cannot be used until the `ready` event of the `app` module is emitted. `View` is an EventEmitter. Electron's built-in classes cannot be subclassed in user code.

## Signature / Usage

```js
const { BaseWindow, View } = require('electron')

const win = new BaseWindow()
const view = new View()

view.setBackgroundColor('red')
view.setBounds({ x: 0, y: 0, width: 100, height: 100 })
win.contentView.addChildView(view)
```

### `new View()`

Creates a new `View`.

### Instance Events

#### Event: 'bounds-changed'

Emitted when the view's bounds have changed in response to being laid out. The new bounds can be retrieved with `view.getBounds()`.

### Instance Methods

#### `view.addChildView(view[, index])`

* `view` View - Child view to add.
* `index` Integer (optional) - Index at which to insert the child view. Defaults to adding the child at the end of the child list.

If the same View is added to a parent which already contains it, it will be reordered such that it becomes the topmost view.

#### `view.removeChildView(view)`

* `view` View - Child view to remove.

If the view passed as a parameter is not a child of this view, this method is a no-op.

#### `view.setBounds(bounds[, options])`

* `bounds` Rectangle - New bounds of the View.
* `options` Object (optional) - Options for setting the bounds.
  * `animate` boolean | Object (optional) - If true, the bounds change will be animated. If an object is passed, it can contain the following properties:
    * `duration` Integer (optional) - Duration of the animation in milliseconds. Default is `250`.
    * `easing` string (optional) - Easing function for the animation. Default is `linear`.
      * `linear`
      * `ease-in`
      * `ease-out`
      * `ease-in-out`

#### `view.getBounds()`

Returns `Rectangle` - The bounds of this View, relative to its parent.

#### `view.setBackgroundColor(color)`

* `color` string - Color in Hex, RGB, ARGB, HSL, HSLA or named CSS color format. The alpha channel is optional for the hex type.

Examples of valid `color` values:

* Hex
  * `#fff` (RGB)
  * `#ffff` (ARGB)
  * `#ffffff` (RRGGBB)
  * `#ffffffff` (AARRGGBB)
* RGB
  * `rgb\(([\d]+),\s*([\d]+),\s*([\d]+)\)`
    * e.g. `rgb(255, 255, 255)`
* RGBA
  * `rgba\(([\d]+),\s*([\d]+),\s*([\d]+),\s*([\d.]+)\)`
    * e.g. `rgba(255, 255, 255, 1.0)`
* HSL
  * `hsl\((-?[\d.]+),\s*([\d.]+)%,\s*([\d.]+)%\)`
    * e.g. `hsl(200, 20%, 50%)`
* HSLA
  * `hsla\((-?[\d.]+),\s*([\d.]+)%,\s*([\d.]+)%,\s*([\d.]+)\)`
    * e.g. `hsla(200, 20%, 50%, 0.5)`
* Color name
  * Options are listed in SkParseColor.cpp (https://source.chromium.org/chromium/chromium/src/+/main:third_party/skia/src/utils/SkParseColor.cpp;l=11-152;drc=eea4bf52cb0d55e2a39c828b017c80a5ee054148)
  * Similar to CSS Color Module Level 3 keywords, but case-sensitive.
    * e.g. `blueviolet` or `red`

Hex format with alpha takes `AARRGGBB` or `ARGB`, _not_ `RRGGBBAA` or `RGB`.

#### `view.setBorderRadius(radius)`

* `radius` Integer - Border radius size in pixels.

The area cutout of the view's border still captures clicks.

#### `view.setBackgroundBlur(blurRadius)`

* `blurRadius` Integer - The radius of the background blur effect (in pixels).

You must set a background color with an alpha channel (e.g. `#80ffffff`) in order for the blur effect to be visible.

#### `view.setLayout(layoutConfig)`

* `layoutConfig` CalculatedLayoutConfig | FlexLayoutConfig - The layout configuration to use for child views.

Configures the layout for this view and any child views.

#### `view.setVisible(visible)`

* `visible` boolean - If false, the view will be hidden from display.

#### `view.getVisible()`

Returns `boolean` - Whether the view should be drawn. Note that this is different from whether the view is visible on screen-it may still be obscured or out of view.

### Instance Properties

#### `view.children` _Readonly_

A `View[]` property representing the child views of this view.

## Options / Props

Structures used by `view.setLayout(layoutConfig)`.

### CalculatedLayoutConfig Object

* `calculateProposedLayout` Function\<ProposedLayout\> - A function that will be invoked whenever a new calculated view layout is needed.
  * `maxSize` Size - The size within which the view and its children (if any) should be laid out

When `View.setLayout` is passed a `calculateProposedLayout` callback, that callback is invoked any time the view manager needs to update the view's layout.
The callback should synchronously return a `ProposedLayout` object with the size of the current view, and a list of entries for each child view, specifying that child view's proposed size and position.

### FlexLayoutConfig Object

FlexLayout is a native layout manager implemented in Chromium.

For more documentation on Layout Managers, see the [Chromium docs](https://chromium.googlesource.com/chromium/src/+/master/docs/ui/views/overview.md#layout-layout-managers).

* `orientation` string (optional) - How the layout is oriented. Defaults to `horizontal`. One of the following:
  * `horizontal` - Lay out child views along a horizontal axis
  * `vertical` - Lay out child views along a vertical axis
* `mainAxisAlignment` string (optional) - The alignment of children in the main axis. Defaults to `start`. One of the following:
  * `start`
  * `center`
  * `end`
  * `stretch`
  * `baseline`
* `crossAxisAlignment` string (optional) - Cross-axis alignment type. Defaults to `stretch`. One of the following:
  * `start`
  * `center`
  * `end`
  * `stretch`
  * `baseline`
* `interiorMargin` Object (optional) - Spacing between child views and host view border. Defaults to `0` margin.
  * `top` number
  * `bottom` number
  * `left` number
  * `right` number
* `minimumCrossAxisSize` number (optional) - The minimum cross axis size for the layout. Defaults to `0`.
* `collapseMargins` boolean (optional) - Whether adjacent view margins should be collapsed. Defaults to `false`.
* `includeHostInsetsInLayout` boolean (optional) - Whether to include host insets in the layout. Use when e.g. the host has an empty border and you want to treat that empty space as part of the interior margin of the host view. Most useful in conjunction with `collapseMargins` so child margins can overlap with the host's insets. Defaults to `false`.
* `ignoreDefaultMainAxisMargins` boolean - Whether host `interiorMargin` overrides default child margins at the leading and trailing edge of the host view. Defaults to `false`.
* `flexAllocationOrder` string (optional) - Order in which the host's child views receive their flex allocation. Setting to reverse is useful when, for example, you want views to drop out left-to-right when there's insufficient space to display them all instead of right-to-left. Defaults to `normal`. One of the following:
  * `normal`
  * `reverse`

### ProposedLayout Object

Describes the proposed layout of a `View` and any child Views.

* `size` Size - The size of the View.
* `layouts` Object[] - A list mapping child views to their respective bounds
  * `view` View - The child view whose layout is being proposed.
  * `bounds` Rectangle - The bounds of this child view, within the parent view.
  * `visible` boolean - Whether this child view should be visible.

## Notes

* Source: https://raw.githubusercontent.com/electron/electron/v45.7.0/docs/api/view.md and `docs/api/structures/{calculated-layout-config,flex-layout-config,proposed-layout}.md` (tag v45.7.0, retrieved 2026-12-10). `view.setLayout` is new since v45.3.2. Signature matches `electron.d.ts` of electron@45.7.0: `setLayout(layoutConfig: (CalculatedLayoutConfig) | (FlexLayoutConfig)): void`.

* Distinct from UI-toolkit views: Electron's `View` is a native view laid out in the main process inside a `BaseWindow`. For SwiftUI / UIKit views see apple-swiftui / apple-uikit, for WinUI elements see windows-winui-ui.

## Related

* [BaseWindow overview](./base-window-overview.md)
* [WebContentsView](./web-contents-view.md)
* [ImageView](./image-view.md)
