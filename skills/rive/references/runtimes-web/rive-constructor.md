# Rive (constructor)

High-level class that loads a `.riv` file, manages the render loop, and exposes playback controls.

## Signature / Usage

```ts
const r = new Rive(params: RiveParameters): Rive
```

```ts
import { Rive } from "@rive-app/webgl2";

const r = new Rive({
  src: "https://cdn.rive.app/animations/vehicles.riv",
  canvas: document.getElementById("canvas") as HTMLCanvasElement,
  autoplay: true,
  stateMachine: "bumpy",
  onLoad: () => {
    r.resizeDrawingSurfaceToCanvas();
  },
});
```

## Options / Props

### File source (one required)

| Name | Type | Description |
|------|------|-------------|
| `src` | `string` | URL or relative path to a `.riv` file |
| `buffer` | `ArrayBuffer` | Raw bytes of a `.riv` file |
| `riveFile` | `RiveFile` | Pre-parsed `RiveFile` instance (for sharing across instances) |

### Rendering

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `canvas` | `HTMLCanvasElement \| OffscreenCanvas` | — | **Required.** Canvas element to render into |
| `layout` | `Layout` | `Fit.Contain / Alignment.Center` | Fit and alignment configuration |
| `useOffscreenRenderer` | `boolean` | `false` | Share a single WebGL2 context across many instances |

### Playback

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `artboard` | `string` | default artboard | Artboard name to render |
| `stateMachine` | `string` | — | State machine name to play (v2.41.0+, strongly recommended). Takes priority over the deprecated `stateMachines` / `animations` |
| `autoplay` | `boolean` | `false` | Start playback immediately after load |
| `autoBind` | `boolean` | `false` | Auto-bind the default ViewModelInstance |

### Asset loading

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `enableRiveAssetCDN` | `boolean` | `true` | Allow runtime to fetch hosted assets from Rive's CDN |
| `assetLoader` | `(asset: FileAsset, bytes: Uint8Array) => boolean` | — | Custom callback for referenced assets |

### Interaction

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `enableMultiTouch` | `boolean` | `false` | Support multiple simultaneous touch points |
| `dispatchPointerExit` | `boolean` | `true` | Fire pointer-exit event when pointer leaves canvas |
| `tabIndex` | `number` | `0` | Tab index set on the `<canvas>` when the graphic has focus nodes and the canvas has no `tabindex` of its own (or `-1`). See [focus.md](./focus.md) |
| `shouldDisableRiveListeners` | `boolean` | `false` | Disable Rive's implicit state machine listener/detector setup on the canvas |
| `isTouchScrollEnabled` | `boolean` | `false` | Allow page scroll behavior during touch/drag interactions on the canvas |
| `focusOptions` | `RiveFocusOptions` | — | Keyboard focus options; `focusOptions.allowFocusInterrupt` (`boolean`, default `false`) lets the canvas take browser focus when the graphic gains a focused node. See [focus.md](./focus.md) |
| `gamepadOptions` | `RiveGamepadOptions` | — | Game controller options; `gamepadOptions.requireFocus` (`boolean`, default `false`) sends controller input only while the canvas has browser focus. See [gamepad.md](./gamepad.md) |
| `shouldDisableGamepad` | `boolean` | `false` | Stop the instance reading game controllers; its state machine receives no gamepad events |

### Rendering (additional)

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `drawingOptions` | `DrawOptimizationOptions` | `DrawOnChanged` | Rendering optimization mode (e.g., only redraw when the artboard state changes) |
| `enablePerfMarks` | `boolean` | `false` | Emit `performance.mark` / `performance.measure` entries for profiling |
| `enableInkbleed` | `boolean` | `false` | Experimental; `@rive-app/webgl2` only. Render with inkbleed antialiasing instead of MSAA; no effect with `useOffscreenRenderer: true`. Required to toggle `inkbleed` after construction. See `canvas-vs-webgl.md` |
| `enableSettling` | `boolean` | `false` | Added in v2.52.0. Stop advancing and drawing once every playing state machine has nothing left to animate; resumes when something changes (view model property setting, listeners, inputs, resize). While settled, `isSettled` is `true`. Call `drawFrame()` after changes the runtime cannot see (e.g. writing `canvas.width`). Will be on by default in the next major version |
| `deferDecoding` | `boolean` | `false` | Added in v2.51.0. Decode artboards, animations and view model instances the first time they are used instead of all at load; the first artboard always decodes at load. Also available on `RiveFile`. Small files or pages that use everything at startup see little benefit |
| `enableGPUCanvas` | `boolean` | `false` | Experimental (2.42.0+, `@rive-app/webgl2` only). Render GPU Canvas content (3D and shaders). Cannot be combined with `useOffscreenRenderer: true`; ignored when a `riveFile` is passed (the file carries its own mode) |
| `xr` | `boolean` | `false` | Experimental (2.61.0+, `@rive-app/webgl2` and `@rive-app/webgpu` only). Lets the instance show its file in a headset through WebXR via `enterXR()`. Turns on `enableGPUCanvas` and keeps the instance off the replay worker. Has to be chosen at construction |

### Accessibility (experimental)

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `semanticsMode` | `SemanticMode` | `SemanticMode.Disabled` | `SemanticMode.Disabled` or `SemanticMode.Enabled`; build an accessible DOM overlay for the graphic's semantics |
| `semanticsOptions` | `RiveSemanticsOptions` | — | Options for the accessibility overlay |
| `semanticsOptions.riveCanvasLabel` | `string` | `"Rive animation"` | `aria-label` applied to the overlay's container element |

### Lifecycle callbacks

| Name | Type | Description |
|------|------|-------------|
| `onLoad` | `() => void` | File loaded successfully |
| `onLoadError` | `() => void` | File load failed |
| `onPlay` | `(event: Event) => void` | Playback started |
| `onPause` | `(event: Event) => void` | Playback paused |
| `onStop` | `(event: Event) => void` | Playback stopped |
| `onAdvance` | `(event: Event) => void` | Artboard advanced each frame |

### Deprecated parameters (v2.41.0)

| Name | Type | Description |
|------|------|-------------|
| `stateMachines` | `string \| string[]` | Use `stateMachine` with a single name. Playing multiple state machines at once is going away |
| `animations` | `string \| string[]` | Timeline animation name(s); use `stateMachine` instead |
| `automaticallyHandleEvents` | `boolean` | Handle Rive Events (e.g., `OpenUrlEvent`) in the runtime. Deprecated along with Rive Events; use data binding. Default `false` |
| `onLoop` | `(event: Event) => void` | Loop callback, only reported for linear animation playback. Use a state machine and data binding |
| `onStateChange` | `(event: Event) => void` | State change callback. Use data binding (view model property observers) or state machine actions |

## Notes

- As of v2.41.0 the deprecated parameters above still work and nothing has been removed, but using one logs a one-time `[Rive]`-prefixed console warning; each will be removed in a future major version.
- If no `stateMachine` (or deprecated `stateMachines` / `animations`) is passed, the runtime plays the first linear animation it finds on the artboard. In the next major version (v3) it will play the artboard's default state machine when one exists.
- `semanticsMode` / `semanticsOptions` / `enableGPUCanvas` are experimental and may change in a breaking way without a major version bump.
- Rive Listeners are not set up on the canvas when there is no playing state machine, or when the state machine has no listeners.
- `shouldDisableRiveListeners: true` also turns off gamepad input and prevents Rive from receiving browser focus.
- `enableSettling` / `deferDecoding` / `enableInkbleed` were verified against `@rive-app/webgl2` 2.61.0 `rive.d.ts` (all three present; `enableInkbleed` is typed as applying to WebGL2 and WebGPU builds, while the docs page says `@rive-app/webgl2` only). With a supplied `riveFile`, the file's own `deferDecoding` flag wins.
- Source: https://rive.app/docs/runtimes/web/rive-parameters.md (fetched 2026-12-23)
- `xr` comes from the 2.61.0 type definitions and release notes, not from a docs page: https://github.com/rive-app/rive-wasm/releases/tag/2.61.0

- Call `r.resizeDrawingSurfaceToCanvas()` inside `onLoad` to match the canvas's device pixel ratio. It accepts an optional `customDevicePixelRatio?: number` argument (e.g. `r.resizeDrawingSurfaceToCanvas(customDevicePixelRatio)`) that overrides the device pixel ratio used to size the canvas; see rive-methods.md.
- Call `r.cleanup()` when the instance is no longer needed to free WASM memory.
- Only one artboard can be rendered per `Rive` instance.
- `load(params: RiveLoadParameters)` replaces the current file/artboard/state machines on an existing `Rive` instance; it accepts a subset of constructor options (`src`/`buffer`/`riveFile`, `autoplay`, `autoBind`, `artboard`, `stateMachine`, `useOffscreenRenderer`, `shouldDisableRiveListeners`, `tabIndex`, `semanticsMode`, `semanticsOptions`, `enableGPUCanvas`) and the deprecated `animations` / `stateMachines`.

## Related

- [packages.md](./packages.md)
- [layout.md](./layout.md)
- [state-machine-playback.md](./state-machine-playback.md)
- [data-binding.md](./data-binding.md)
- [loading-assets.md](./loading-assets.md)
- [focus.md](./focus.md)
- [gamepad.md](./gamepad.md)
- [text-and-key-input.md](./text-and-key-input.md)
- [rive-methods.md](./rive-methods.md)
