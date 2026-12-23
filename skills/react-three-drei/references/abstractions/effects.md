---
source: https://drei.docs.pmnd.rs/abstractions/effects
---

# Effects

Abstraction around threes own [EffectComposer](https://threejs.org/docs/#examples/en/postprocessing/EffectComposer). By default it will prepend a render-pass and a gammacorrection-pass. Children are cloned, `attach` is given to them automatically. You can only use passes or effects in there.

By default it creates a render target with HalfFloatType, RGBAFormat. You can change all of this to your liking, inspect the types.

## Signature / Usage

```jsx
import { SSAOPass } from "three-stdlib"

extend({ SSAOPass })

<Effects multisamping={8} renderIndex={1} disableGamma={false} disableRenderPass={false} disableRender={false}>
  <sSAOPass args={[scene, camera, 100, 100]} kernelRadius={1.2} kernelSize={0} />
</Effects>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| multisamping | `number` | `8` | Sample count of the render target |
| renderIndex | `number` | `1` | `useFrame` priority used to render |
| disableGamma | `boolean` | — | Omit the gamma correction pass |
| disableRenderPass | `boolean` | — | Omit the render pass |
| disableRender | `boolean` | — | Do not call `composer.render()` |
| depthBuffer | `boolean` | `true` | Render target depth buffer |
| stencilBuffer | `boolean` | `false` | Render target stencil buffer |
| anisotropy | `number` | `1` | Render target anisotropy |
| type | `TextureDataType` | `HalfFloatType` | Render target data type |
| colorSpace | `ColorSpace` | — | Applied only when `type` is `UnsignedByteType` |

## Notes

- The prop is spelled `multisamping` in the implementation; it is not a typo in this page.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Effects.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/effects.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
