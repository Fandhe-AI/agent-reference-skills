# Canvas vs WebGL2

Choosing between `@rive-app/webgl2` and `@rive-app/canvas` (and their `-lite` / `-single` variants), with guidance on performance and package size.

## Signature / Usage

```bash
npm install @rive-app/webgl2
# or
npm install @rive-app/canvas
```

Both packages share the same high-level API — switching packages requires no change to how `new Rive({...})` is constructed.

## Options / Props

| Package | Renderer | Notes |
|---------|----------|-------|
| `@rive-app/webgl2` | Rive Renderer (WebGL2) | Recommended; best rendering quality/performance; supports Rive Renderer-only features (e.g. vector feathering) |
| `@rive-app/canvas` | `CanvasRenderingContext2D` | Smaller package; good for simpler vector/raster graphics |
| `@rive-app/canvas-lite` | `CanvasRenderingContext2D` | Smallest footprint; drops text, layout, audio, and scripting engine support |
| `@rive-app/canvas-single` | `CanvasRenderingContext2D` | Bundles `rive.wasm` into the JS file to avoid a separate WASM network request; larger JS bundle |

## Notes

- WebGL has browser limits on concurrent contexts; when rendering many `Rive` instances on one page, set `useOffscreenRenderer: true` to move rendering to a shared offscreen WebGL context.
- Per the docs page, `@rive-app/webgl2` by default draws through an MSAA path today. The faster path relies on the draft `WEBGL_shader_pixel_local_storage` (PLS) WebGL extension, and the page says `@rive-app/webgl2` picks it up automatically as browsers adopt it.
- From 2.61.0, PLS is used only on Apple silicon Macs and every other device renders on the MSAA path by default, because Chrome 158 turns PLS on by default and stalls and lost drawing were reported (https://github.com/rive-app/rive-wasm/releases/tag/2.61.0).
- Other 2.61.0 changes (https://github.com/rive-app/rive-wasm/releases/tag/2.61.0): images inside a group or artboard with reduced opacity no longer have it applied twice in `@rive-app/webgl2` / `@rive-app/webgpu`, so they look more opaque than before; on GPUs that can't create an antialiased WebGL2 context, `@rive-app/webgl2` falls back to a context without antialiasing and does its own multisampling; the runtime JavaScript is compiled to ES2020 instead of ES5.
- GPU Canvas (3D and shader content) is an experimental `@rive-app/webgl2` 2.42.0+ feature, opt-in per instance via `enableGPUCanvas: true`. The Canvas2D packages (`@rive-app/canvas`, `@rive-app/canvas-lite`) do not support it yet, and `useOffscreenRenderer` must stay `false`. See the GPU Canvas page (`gpu-canvas.md`).
- `@rive-app/webgl` is deprecated as of v2.37.0; use `@rive-app/webgl2` instead.
- Performance guidance from the source: advanced blend modes (Screen, Multiply, Color Dodge, ...) on the MSAA path force the renderer to re-read the frame and are costly on mobile browsers; prefer additive blending (Normal blend mode with the **Additive strength** slider, authored in the Editor) where the design allows. `@rive-app/canvas` draws additive blending at full strength and ignores the strength amount. `@rive-app/canvas` also draws Rive's clockwise fill rule as non-zero, identical unless a path has self-intersecting, reversed or overlapping contours.
- Source: https://rive.app/docs/runtimes/web/canvas-vs-webgl.md (fetched 2026-12-23)

### Inkbleed antialiasing

`@rive-app/webgl2` can draw with inkbleed, an antialiasing mode of the Rive Renderer offered as an alternative to MSAA (experimental). It renders one sample per pixel and bleeds edges out about half a pixel, avoiding MSAA's multisampled buffers. Opt in with `enableInkbleed` at construction; `rive.inkbleed` toggles it at runtime.

```javascript
import { Rive } from "@rive-app/webgl2";

const r = new Rive({
  canvas: document.getElementById("canvas"),
  src: "my-file.riv",
  stateMachine: "State Machine 1",
  autoplay: true,
  autoBind: true,
  enableInkbleed: true,
});
```

- It disables the canvas's native MSAA (the WebGL2 context is created without MSAA).
- Edges bleed out about half a pixel, most noticeable on thin strokes.
- Fills are converted to the clockwise fill rule on a best-effort basis; check content for visual differences.
- It does not apply with the shared offscreen renderer (`useOffscreenRenderer: true`), so each inkbleed instance counts toward the WebGL context limit. If the renderer cannot use it, the runtime logs a one-time warning and renders without it.

### Settling (v2.52.0+)

By default a playing instance keeps requesting animation frames and advancing state machines even when nothing moves. With `enableSettling: true` (works in `@rive-app/canvas` and `@rive-app/webgl2`; off by default in v2, on by default in the next major version) the runtime stops advancing and drawing once every playing state machine has nothing left to animate, and wakes on pointer / keyboard / focus / gamepad input, state machine inputs or text runs, view model property changes from JavaScript, asset changes after load, and layout or canvas resizes. After changes the runtime cannot see (e.g. writing `canvas.width`), call `drawFrame()`. Check `isSettled` for the current state.

```javascript
const r = new rive.Rive({
  src: "my_file.riv",
  canvas: document.getElementById("canvas"),
  stateMachine: "State Machine 1",
  autoplay: true,
  enableSettling: true,
});
```

### Deferred decoding (v2.51.0+)

With `deferDecoding: true` the runtime decodes only what it needs to start and decodes artboards, animations and view model instances on first use (the first artboard always decodes at load). Works in canvas and WebGL2 variants; set it on a `RiveFile`, or on `Rive` when it loads the file itself via `src` / `buffer`. Off by default.

```javascript
const r = new rive.Rive({
  src: "my_file.riv",
  canvas: document.getElementById("canvas"),
  stateMachine: "State Machine 1",
  autoplay: true,
  deferDecoding: true,
});
```

## Related

- [packages.md](./packages.md)
- [migration-guides.md](./migration-guides.md)
