# Info

A renderer module that provides statistical information about GPU memory and the rendering process. Accessed via `renderer.info`. Useful for debugging and monitoring performance.

## Signature / Usage

```js
console.log(renderer.info.render.calls, renderer.info.render.triangles);
renderer.info.autoReset = false; // for multi-pass frames
renderer.info.reset();           // reset manually
```

## Properties

| Name | Type | Description |
|------|------|-------------|
| `autoReset` | boolean | Whether frame metrics reset at the start of each animation frame (default `true`). The internal animation loop runs once `render()` or `compute()` has been called, even if the app manages its own loop. If `false`, call `reset()` manually. |
| `calls` | number (readonly) | Total render and compute calls since app start (default `0`). |
| `currentCall` | Object (readonly) | The render or compute call in progress, `null` outside of them. |
| `resources` | Set (readonly) | Tracked GPU resources as `{ type, name, size, creator }`; `creator` is the stack of render/compute calls the resource was created in, or `null`. |
| `frame` | number (readonly) | Current frame ID managed by `NodeFrame` (default `0`). |
| `compute` | Object (readonly) | Compute metrics: `calls`, `frameCalls`. |
| `memory` | Object (readonly) | Memory metrics (r186): counts `attributes`, `geometries`, `indexAttributes`, `indirectStorageAttributes`, `programs`, `readbackBuffers`, `renderTargets`, `storageAttributes`, `textures`, `uniformBuffers`; sizes in bytes `attributesSize`, `indexAttributesSize`, `indirectStorageAttributesSize`, `programsSize`, `readbackBuffersSize`, `storageAttributesSize`, `texturesSize`, `uniformBuffersSize`; and `total` (total memory size in bytes). |
| `render` | Object (readonly) | Render metrics: `calls`, `frameCalls`, `drawCalls`, `triangles`, `points`, `lines`. |

## Methods

| Method | Description |
|--------|-------------|
| `createAttribute(attribute)` | Track regular attribute memory. |
| `createIndexAttribute(attribute)` | Track index attribute memory. |
| `createIndirectStorageAttribute(attribute)` | Track indirect storage attribute memory. |
| `createTexture(texture, options)` | Track texture memory; `options` holds the size and level information. |
| `updateTexture(texture, options)` | Update the tracked memory when a texture's allocation changes. |
| `createProgram(program)` | Track program memory. |
| `createUniformBuffer(uniformBuffer)` | Track uniform buffer memory. |
| `createStorageAttribute(attribute)` | Track storage attribute memory. |
| `createReadbackBuffer(readbackBuffer)` | Track readback buffer memory. |
| `destroyAttribute(attribute)` | Remove attribute memory tracking. |
| `destroyTexture(texture)` | Remove texture memory tracking. |
| `destroyProgram(program)` | Remove program memory tracking. |
| `destroyUniformBuffer(uniformBuffer)` | Remove uniform buffer tracking. |
| `destroyReadbackBuffer(readbackBuffer)` | Remove readback buffer tracking. |
| `beginRender(scene, camera, renderTarget, activeCubeFace, activeMipmapLevel)` / `finishRender()` | Called when a render call begins / ends. |
| `beginCompute(computeNode)` / `finishCompute()` | Called when a compute call begins / ends. |
| `reset()` | Reset frame-related metrics. |
| `dispose()` | Complete reset of the object. |
| `update(object, count, instanceCount)` | Update metrics per draw call. |

## Notes

- Exposed as `renderer.info` on both `WebGLRenderer` and the node-based `Renderer`/`WebGPURenderer`.
- For multi-pass rendering pipelines, set `autoReset = false` and call `reset()` once per logical frame to avoid stats being cleared between passes.

- Migration (r187 → r188): tracks resources and the calls that created them; `render.timestamp` / `compute.timestamp` were removed (https://github.com/mrdoob/three.js/pull/35733). Use `GPUTimer` for GPU timing.
- Source: https://threejs.org/docs/pages/Info.html (three.js r188, `src/renderers/common/Info.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [WebGLRenderer](./WebGLRenderer.md)
- [Renderer](./Renderer.md)
- [GPUTimer](./GPUTimer.md)
