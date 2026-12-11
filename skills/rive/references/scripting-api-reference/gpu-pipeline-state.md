# GPU Pipeline Fixed-Function State

Fixed-function state descriptors and enums used when building a [GPUPipeline](./gpu-core.md): blending, depth/stencil, culling, topology, and per-attachment load/store behavior.

## Signature / Usage

```lua
local pipeline = GPUPipeline.new({
  vertex = self.shader,
  fragment = self.shader,
  vertexLayout = { self.vertexLayout },
  colorTargets = {
    { format = 'rgba8unorm', blend = {
      srcColor = 'srcAlpha', dstColor = 'one-minus-src-alpha', colorOp = 'add',
      srcAlpha = 'one', dstAlpha = 'one-minus-src-alpha', alphaOp = 'add',
    } },
  },
  cullMode = 'back',
  topology = 'triangle-list',
})
```

## Options / Props

| Type | Members | Description |
| --- | --- | --- |
| `ColorTarget` | `format`, `blend?: BlendState`, `writeMask?` | Color target format and optional blend state, passed to `GPUPipeline.new`. `writeMask`: channels to write, `'all'` (default), `'none'`, or a string of `r` / `g` / `b` / `a` characters such as `'rg'`; an empty string also disables color writes |
| `BlendState` | `srcColor`, `dstColor`, `colorOp`, `srcAlpha`, `dstAlpha`, `alphaOp` (all `BlendFactor`/`BlendOp`) | Blend equation for one color target |
| `BlendFactor` (enum) | src/dst color and alpha blend factor (WebGPU canonical strings; exact list not published on the docs page) | |
| `BlendOp` (enum) | blend equation operator (exact list not published) | |
| `DepthStencilState` | `format`, `compare: CompareFunction`, `write` (default `false`), `depthBias`, `depthBiasSlopeScale`, `depthBiasClamp` (default `0` = no clamp; nonzero requires `context:features().depthBiasClamp`) | Attachment format and depth fixed-function state; omit entirely to disable depth testing. Stencil operations and masks are separate top-level `GPUPipeline.new` fields, not members of this table |
| `StencilFaceState` | `compare` (default `'always'`), `failOp`, `depthFailOp`, `passOp` (each default `'keep'`) | Stencil operations for one triangle face; set `stencilFront` / `stencilBack` on the `GPUPipeline.new` descriptor alongside `depthStencil` (also `stencilReadMask`, `stencilWriteMask`) |
| `StencilOp` (enum) | Operation applied to the 8-bit stencil value by a face state. `replace` writes the reference set by `GPURenderPass:setStencilReference`; clamp operations saturate at 0 or 255, wrap operations wrap modulo 256; `invert` flips every bit; `keep` leaves it unchanged (value names not listed on the docs page) | |
| `FaceWinding` (enum) | Winding that identifies front-facing triangles (default `'ccw'`); used by face culling and the front / back stencil states. Set with `winding` on `GPUPipeline.new` | |
| `CompareFunction` (enum) | `'never'`, `'less'`, `'equal'`, `'less-equal'`, `'greater'`, `'not-equal'`, `'greater-equal'`, `'always'` — depth tests, stencil tests and shadow samplers | |
| `CullMode` (enum) | `'none'`, `'front'`, `'back'` | |
| `PrimitiveTopology` (enum) | primitive assembly topology, e.g. triangle-list style (exact list not published) | |
| `LoadOp` (enum) | `'clear'` (fill with `clearColor`/`depthClearValue`), `'load'` (preserve existing contents; expensive on tile-based GPUs) | Attachment behavior at render-pass start |
| `StoreOp` (enum) | `'discard'` (MSAA color/depth resolved or unused), `'store'` (retain contents) | Attachment behavior at render-pass end |
| `VertexFormat` (enum) | per-vertex attribute format (WebGPU canonical strings; exact list not published) | Used in `VertexAttribute.format` (see [gpu-buffers.md](./gpu-buffers.md)) |

## Notes

- Corrected from an earlier version of this page: the pipeline descriptor field for vertex buffer layouts is `vertexLayout` (the example previously used `buffers`), per the `GPUPipeline.new` signature.
- Source: https://rive.app/docs/scripting/api-reference/gpu/gpu-pipeline.md, https://rive.app/docs/scripting/api-reference/gpu/stencil-face-state.md, https://rive.app/docs/scripting/api-reference/gpu/compare-function.md, https://rive.app/docs/scripting/api-reference/gpu/cull-mode.md (fetched 2026-12-10)

## Related

- [gpu-core.md](./gpu-core.md)
- [gpu-buffers.md](./gpu-buffers.md)
- [gpu-textures.md](./gpu-textures.md)
