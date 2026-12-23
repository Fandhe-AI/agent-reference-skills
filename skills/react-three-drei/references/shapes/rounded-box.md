---
source: https://drei.docs.pmnd.rs/shapes/rounded-box
---

# RoundedBox

A box buffer geometry with rounded corners, done with extrusion.

## Signature / Usage

```jsx
<RoundedBox
  args={[1, 1, 1]} // Width, height, depth. Default is [1, 1, 1]
  radius={0.05} // Radius of the rounded corners. Default is 0.05
  steps={1} // Extrusion steps. Default is 1
  smoothness={4} // The number of curve segments. Default is 4
  bevelSegments={4} // The number of bevel segments. Default is 4, setting it to 0 removes the bevel, as a result the texture is applied to the whole geometry.
  creaseAngle={0.4} // Smooth normals everywhere except faces that meet at an angle greater than the crease angle
  {...meshProps} // All THREE.Mesh props are valid
>
  <meshPhongMaterial color="#f3f3f3" wireframe />
</RoundedBox>
```

Geometry is also available. Useful for '@react-three/csg'

```jsx
<mesh>
  <RoundedBoxGeometry
    args={[1, 1, 1]}
    radius={0.05}
    steps={1}
    smoothness={4}
    bevelSegments={4}
    creaseAngle={0.4}
  />
  <meshPhongMaterial color="#f3f3f3" wireframe />
</mesh>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| args | `[width?: number, height?: number, depth?: number]` | `[1, 1, 1]` | Width, height, depth |
| radius | `number` | `0.05` | Radius of the rounded corners |
| steps | `number` | `1` | Extrusion steps |
| smoothness | `number` | `4` | The number of curve segments |
| bevelSegments | `number` | `4` | The number of bevel segments; `0` removes the bevel, as a result the texture is applied to the whole geometry |
| creaseAngle | `number` | `0.4` | Smooth normals everywhere except faces that meet at an angle greater than the crease angle |

All `THREE.Mesh` props are valid on `RoundedBox`; `RoundedBoxGeometry` takes `extrudeGeometry` props.

## Notes

> **Tip:** If you animate `args` every frame, memoise the
> `[width, height, depth]` tuple with `React.useMemo` to avoid replacing the
> geometry each tick.

- In v10.7.9 the tuple is split into numbers before it is memoised, and React Three Fiber compares `args` element by element, so a new array with the same values does not rebuild the geometry (from reading the source, not run). See <https://github.com/pmndrs/react-three-fiber/blob/v9.8.2/packages/fiber/src/core/reconciler.tsx>.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/RoundedBox.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/shapes/rounded-box.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Mesh](./mesh.md)
