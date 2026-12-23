---
source: https://drei.docs.pmnd.rs/staging/sky
---

# Sky

Adds a [sky](https://threejs.org/examples/#webgl_shaders_sky) to your scene.

## Signature / Usage

```jsx
<Sky distance={450000} sunPosition={[0, 1, 0]} inclination={0} azimuth={0.25} {...props} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| distance | `number` | `1000` | Scale of the sky box |
| sunPosition | `ReactThreeFiber.Vector3` | computed from `inclination` and `azimuth` | Position of the sun |
| inclination | `number` | `0.6` | Sun elevation, used when `sunPosition` is not set |
| azimuth | `number` | `0.1` | Sun direction, used when `sunPosition` is not set |
| mieCoefficient | `number` | `0.005` | Shader uniform |
| mieDirectionalG | `number` | `0.8` | Shader uniform |
| rayleigh | `number` | `0.5` | Shader uniform |
| turbidity | `number` | `10` | Shader uniform |

## Notes

- `sunPosition` replaces `inclination` and `azimuth`; in the published example those two therefore have no effect.
- The values in the example differ from the defaults in the table.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Sky.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/sky.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Stars](./stars.md)
- [Cloud](./cloud.md)
- [Environment](./environment.md)
