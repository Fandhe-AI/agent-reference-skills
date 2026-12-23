---
source: https://drei.docs.pmnd.rs/staging/randomized-light
---

# RandomizedLight

A randomized light that internally runs multiple lights and jiggles them. See below, you would normally pair it with [`AccumulativeShadows`](./accumulative-shadows.md). This component is context aware, paired with AccumulativeShadows it will take the number of frames from its parent.

## Signature / Usage

```jsx
<RandomizedLight castShadow amount={8} frames={100} position={[5, 5, -10]} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| frames | `number` | `1` | How many frames it will jiggle the lights (see Notes) |
| position | `[x: number, y: number, z: number]` | `[0, 0, 0]` | Light position |
| radius | `number` | `1` | Radius of the jiggle, higher values make softer light |
| amount | `number` | `8` | Amount of lights |
| intensity | `number` | `Math.PI` (three r155 and up), else `1` | Light intensity, divided among the lights |
| ambient | `number` | `0.5` | Ambient occlusion, lower values mean less AO, higher more, you can mix AO and directional light |
| castShadow | `boolean` | `true` | If the lights cast shadows |
| bias | `number` | `0.001` | Shadow bias |
| mapSize | `number` | `512` | Shadow map size |
| size | `number` | `5` | Size of the shadow camera |
| near | `number` | `0.5` | Shadow camera near |
| far | `number` | `500` | Shadow camera far |

Other `group` props are passed through.

### Reference api

The `ref` receives the `AccumulativeLightContext`:

| Name | Type | Description |
| --- | --- | --- |
| update | `() => void` | Jiggles the lights |

## Notes

- Corrected from the official docs: the type comments give other defaults; in v10.7.9 `radius` is `1` (not `5`), `bias` `0.001` (not `0`), `size` `5` (not `10`) and `intensity` `Math.PI` with three r155 and up (not `1`) — <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/AccumulativeShadows.tsx>
- `frames` is accepted but never read in v10.7.9; the parent `AccumulativeShadows` decides how often the lights move.
- The lights are placed only by `update()`. Without `AccumulativeShadows` around it nothing calls it, so call `update()` through the `ref` yourself (from reading the source, not run).
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/AccumulativeShadows.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/randomized-light.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [AccumulativeShadows](./accumulative-shadows.md)
- [Stage](./stage.md)
