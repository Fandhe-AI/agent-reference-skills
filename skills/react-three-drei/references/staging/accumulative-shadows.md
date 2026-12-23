---
source: https://drei.docs.pmnd.rs/staging/accumulative-shadows
---

# AccumulativeShadows

A planar, Y-up oriented shadow-catcher that can accumulate into soft shadows and has zero performance impact after all frames have accumulated. It can be temporal, it will accumulate over time, or instantaneous, which might be expensive depending on how many frames you render.

You must pair it with lightsources (and scene objects!) that cast shadows, which go into the children slot. Best use it with the [`RandomizedLight`](./randomized-light.md) component, which jiggles a set of lights around, creating realistic raycast-like shadows and ambient occlusion.

## Signature / Usage

```jsx
<AccumulativeShadows temporal frames={100} scale={10}>
  <RandomizedLight amount={8} position={[5, 5, -10]} />
</AccumulativeShadows>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| frames | `number` | `40` | How many frames it can render, more yields cleaner results but takes more time; values below `2` are raised to `2` |
| blend | `number` | `20` | If `frames === Infinity` blend controls the refresh ratio |
| limit | `number` | `Infinity` | Can limit the amount of frames rendered if `frames === Infinity`, usually to get some performance back once a movable scene has settled |
| scale | `number` | `10` | Scale of the plane |
| temporal | `boolean` | — | Temporal accumulates shadows over time which is more performant but has a visual regression over instant results; off unless set |
| opacity | `number` | `1` | Opacity of the plane |
| alphaTest | `number` | `0.75` | Discards alpha pixels |
| color | `string` | `'black'` | Shadow color |
| colorBlend | `number` | `2` | Colorblend, how much colors turn to black, 0 is black |
| resolution | `number` | `1024` | Buffer resolution |
| toneMapped | `boolean` | `true` | Texture tonemapping |
| children | `React.ReactNode` | — | Should be randomized lights shining from different angles to emulate raycasting |

Other `group` props are passed through.

### Reference api

The `ref` receives the `AccumulativeContext`:

| Name | Type | Description |
| --- | --- | --- |
| getMesh | `() => THREE.Mesh<THREE.PlaneGeometry, SoftShadowMaterialProps & THREE.ShaderMaterial>` | Returns the plane geometry onto which the shadow is cast |
| reset | `() => void` | Resets the buffers, starting from scratch |
| update | `(frames?: number) => void` | Updates the lightmap for a number of frames accumulatively |

## Notes

- The canvas needs shadows enabled (`<Canvas shadows>`) and the models need `castShadow`.
- The buffers are reset in a layout effect without a dependency list, so every re-render of `AccumulativeShadows` starts the accumulation again. Keep it out of frequently re-rendering parents, or memoize it (from reading the source, not run).
- Without `temporal` and with finite `frames`, all frames are rendered at once in that layout effect.
- Corrected from the official docs: `blend` defaults to `20` (not `100`) and `alphaTest` to `0.75` (not `0.65`); `temporal` is `boolean` (not `false`) — <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/AccumulativeShadows.tsx>
- Corrected from the official docs: the reference api lists `setLights`, which v10.7.9 does not have; lights register themselves in the `lights` map of the context — <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/AccumulativeShadows.tsx>
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/AccumulativeShadows.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/accumulative-shadows.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [RandomizedLight](./randomized-light.md)
- [ContactShadows](./contact-shadows.md)
- [Stage](./stage.md)
- [SoftShadows](../shaders/soft-shadows.md)
