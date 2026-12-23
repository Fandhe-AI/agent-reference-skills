# WebGPURenderer

The modern renderer for three.js. Targets WebGPU when available and automatically falls back to WebGL 2. Extends the base `Renderer` class and shares the same API surface.

## Signature / Usage

Adapted (not in the official docs): the class JSDoc has no example; this minimal setup follows its description.

```js
import * as THREE from 'three/webgpu';

const renderer = new THREE.WebGPURenderer( { antialias: true } );
await renderer.init(); // required before rendering
renderer.setSize(window.innerWidth, window.innerHeight);
document.body.appendChild(renderer.domElement);
```

## Constructor

```js
new WebGPURenderer(parameters)
```

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `alpha` | boolean | `true` | Transparent framebuffer. |
| `depth` | boolean | `true` | Include depth buffer. |
| `stencil` | boolean | `false` | Include stencil buffer. |
| `antialias` | boolean | `false` | Enable MSAA anti-aliasing. |
| `samples` | number | `0` | MSAA sample count (4 when `antialias` is `true`; a value other than `0` enables MSAA even without `antialias`; WebGPU supports only `4`, higher values are clamped). MSAA is disabled in WebGPU compatibility mode. |
| `logarithmicDepthBuffer` | boolean | `false` | Enable logarithmic depth buffer. Ignored when a reversed depth buffer is in use. |
| `reversedDepthBuffer` | boolean | `false` | Enable reversed depth buffer. |
| `forceWebGL` | boolean | `false` | Force WebGL 2 backend even if WebGPU is available. |
| `multiview` | boolean | `false` | Use multiview during WebXR rendering if `OVR_multiview2` and WebXR layers are supported. WebGL 2 backend only. |
| `canvas` | HTMLCanvasElement \| OffscreenCanvas | — | Canvas to draw into; a new one is created if omitted. |
| `context` | GPUCanvasContext \| WebGL2RenderingContext | — | Existing context of `canvas`; must match the backend in use. |
| `powerPreference` | string | — | `'low-power'` or `'high-performance'`. WebGPU backend only. |
| `requiredLimits` | Object | `{}` | Device limits to request; if unavailable, WebGPU initialization fails and the renderer falls back to WebGL 2. |
| `device` | GPUDevice | — | Existing device to use; `powerPreference` / `requiredLimits` are ignored and the device is not destroyed on dispose. |
| `outputType` | number | device-preferred | Texture type for canvas output: `UnsignedByteType` or `HalfFloatType` (HDR). WebGPU backend only. |
| `outputBufferType` | number | `HalfFloatType` | Output buffer type. Use `UnsignedByteType` to save memory. |
| `getFallback` | function \| null | `null` | Custom fallback backend selection function. |

## Properties

| Name | Type | Description |
|------|------|-------------|
| `isWebGPURenderer` | boolean (readonly) | Always `true`. Used for type testing. |
| `library` | StandardNodeLibrary | Node library for material/light type mapping. |

All other properties and methods are inherited from the base `Renderer` class (see `Renderer` documentation for the full list).

## Key Differences vs WebGLRenderer

| Aspect | WebGLRenderer | WebGPURenderer |
|--------|---------------|----------------|
| Backend | WebGL 2 only | WebGPU (falls back to WebGL 2) |
| Initialization | Synchronous constructor | Requires `await renderer.init()` |
| Compute shaders | Not supported | `renderer.compute(nodes)` |
| TSL / Node materials | Via `setNodesHandler` | Native support |
| `forceWebGL` option | N/A | `forceWebGL: true` forces WebGL 2 |
| Import path | `three` | `three/webgpu` |
| MSAA control | Via `antialias` option | Via `antialias` + `samples` |

## Notes

- `renderer.init()` is async: await it before using `render()`, or define the loop with `setAnimationLoop()`, which waits for the initialization.
- `forceWebGL: true` is useful for testing WebGL 2 compatibility or when WebGPU is unstable.
- Node-based materials (MeshStandardNodeMaterial, etc.) and TSL shaders require WebGPURenderer.
- The `compute()` method for compute shaders is only available with a real WebGPU backend.
- Post-processing goes through `RenderPipeline` (`PostProcessing` is deprecated since r183).
- Migration (r182 → r183): shadows in `WebGPURenderer` were improved; existing shadow bias values that mitigated shadow acne may need to be removed or decreased.
- Migration (r184 → r185): premultiplied alpha handling changed (https://github.com/mrdoob/three.js/pull/33369). On blending problems, configure an opaque `Scene.background` or an opaque clear color via `renderer.setClearColor()`; use transparent backgrounds only when blending with the HTML background is required.
- Migration (r186 → r187): light nodes are registered with `CustomLight.registerNode( CustomLightNode )` instead of `renderer.library.addLight( CustomLightNode, CustomLight )`, which is deprecated (https://github.com/mrdoob/three.js/pull/34622).
- Migration (r186 → r187): `compute()` throws when a dispatch size is combined with `compute( count )` nodes (https://github.com/mrdoob/three.js/pull/34813); `setAnimationLoop( null )` no longer starts the loop (https://github.com/mrdoob/three.js/pull/35279).
- Migration (r187 → r188): the `trackTimestamp` option was removed (it only logs a warning); use `GPUTimer` (https://github.com/mrdoob/three.js/pull/35519).
- Source: https://threejs.org/docs/pages/WebGPURenderer.html (three.js r188, `src/renderers/webgpu/WebGPURenderer.js`; JSDoc from tag r188 / commit ef8cc64)
- Migration (r185 → r186): `PCFSoftShadowMap` with `WebGPURenderer` was removed (https://github.com/mrdoob/three.js/pull/33987). Use `PCFShadowMap`, which is now soft as well.

## Related

- [WebGLRenderer](./WebGLRenderer.md)
- [GPUTimer](./GPUTimer.md)
