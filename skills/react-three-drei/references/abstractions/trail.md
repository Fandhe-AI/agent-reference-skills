---
source: https://drei.docs.pmnd.rs/abstractions/trail
---

# Trail

A declarative, `three.MeshLine` based Trails implementation. You can attach it to any mesh and it will give it a beautiful trail.

👉 Inspired by [TheSpite's Codevember 2021 #9](https://spite.github.io/codevember-2021/9/)

## Signature / Usage

Props defined below with their default values.

```jsx
<Trail
  width={0.2} // Width of the line
  color={'hotpink'} // Color of the line
  length={1} // Length of the line
  decay={1} // How fast the line fades away
  local={false} // Wether to use the target's world or local positions
  stride={0} // Min distance between previous and current point
  interval={1} // Number of frames to wait before next calculation
  target={undefined} // Optional target. This object will produce the trail.
  attenuation={(width) => width} // A function to define the width in each point along it.
>
  {/* If `target` is not defined, Trail will use the first `Object3D` child as the target. */}
  <mesh>
    <sphereGeometry />
    <meshBasicMaterial />
  </mesh>

  {/* You can optionally define a custom meshLineMaterial to use. */}
  {/* <meshLineMaterial color={"red"} /> */}
</Trail>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| width | `number` | `0.2` | Width of the line |
| color | `ColorRepresentation` | `'hotpink'` | Color of the line |
| length | `number` | `1` | Length of the line |
| decay | `number` | `1` | How fast the line fades away |
| local | `boolean` | `false` | Whether to use the target's local instead of world positions |
| stride | `number` | `0` | Min distance between previous and current point |
| interval | `number` | `1` | Number of frames to wait before next calculation |
| target | `React.RefObject<Object3D>` | first `Object3D` child | Object that produces the trail |
| attenuation | `(width: number) => number` | — | Defines the width in each point along the line |

## Notes

- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Trail.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/trail.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
