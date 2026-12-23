---
source: https://drei.docs.pmnd.rs/staging/cloud
---

# Cloud / Clouds

Particle based cloud.

## Signature / Usage

Use the `<Clouds>` provider to glob all clouds into a single, instanced draw call.

```jsx
<Clouds material={THREE.MeshBasicMaterial}>
  <Cloud segments={40} bounds={[10, 2, 2]} volume={10} color="orange" />
  <Cloud seed={1} scale={2} volume={5} color="hotpink" fade={100} />
</Clouds>
```

## Options / Props

### Clouds

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| texture | `string` | see Notes | Optional cloud texture, points to a default hosted on rawcdn.githack |
| limit | `number` | `200` | Maximum number of segments (make this tight to save memory!) |
| range | `number` | — | How many segments it renders, all by default |
| material | `typeof Material` | `MeshLambertMaterial` | Which material it will override |
| frustumCulled | `boolean` | `true` | Frustum culling |

### Cloud

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| seed | `number` | `Math.random()` | A seeded random will show the same cloud consistently |
| segments | `number` | `20` | How many segments or particles the cloud will have |
| bounds | `ReactThreeFiber.Vector3` | `[5, 1, 1]` | The box3 bounds of the cloud |
| concentrate | `'random' \| 'inside' \| 'outside'` | `'inside'` | How to arrange segment volume inside the bounds (`inside`: clouds are smaller at the edges) |
| scale | `ReactThreeFiber.Vector3` | — | The general scale of the segments |
| volume | `number` | `6` | The volume/thickness of the segments |
| smallestVolume | `number` | `0.25` | The smallest volume when distributing clouds |
| distribute | `(cloud: CloudState, index: number) => { point: Vector3; volume?: number }` | `null` | An optional function that allows you to distribute points and volumes (overriding all settings). Both point and volume are factors, point x/y/z can be between -1 and 1, volume between 0 and 1 |
| growth | `number` | `4` | Growth factor for animated clouds (speed > 0) |
| speed | `number` | `0` | Animation factor |
| fade | `number` | `10` | Camera distance until the segments will fade |
| opacity | `number` | `1` | Opacity |
| color | `ReactThreeFiber.Color` | `'#ffffff'` | Color |

Other `group` props are passed through by both components.

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- Third-party CDN: the default texture is loaded from `https://rawcdn.githack.com/pmndrs/drei-assets/9225a9f1fbd449d9411125c2f419b843d0308c9f/cloud.png`. For production, host the image yourself and pass its URL as `texture`.
- `texture`, `limit`, `range` and `material` belong to `Clouds`. A `Cloud` outside `Clouds` creates its own provider with the defaults, so it always uses the CDN texture.
- Segments of all clouds in a provider count towards `limit`; the ones beyond it are not drawn.
- Without `seed`, a new random value is taken on every render, so the cloud is rearranged whenever the component re-renders.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Cloud.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/cloud.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Sky](./sky.md)
- [Sparkles](./sparkles.md)
- [useTexture](../loaders/texture-use-texture.md)
