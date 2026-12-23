---
source: https://drei.docs.pmnd.rs/abstractions/edges
---

# Edges

Abstracts [THREE.EdgesGeometry](https://threejs.org/docs/#api/en/geometries/EdgesGeometry). It pulls the geometry automatically from its parent, optionally you can ungroup it and give it a `geometry` prop. You can give it children, for instance a custom material. Edges is based on `<Line>` and supports all of its props.

## Signature / Usage

```jsx
<mesh>
  <boxGeometry />
  <meshBasicMaterial />
  <Edges
    linewidth={4}
    scale={1.1}
    threshold={15} // Display edges only when the angle between two faces exceeds this value (default=15 degrees)
    color="white"
  />
</mesh>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| threshold | `number` | `15` | Display edges only when the angle between two faces exceeds this value (degrees) |
| geometry | `THREE.BufferGeometry` | parent geometry | Explicit geometry to take the edges from |
| color | `THREE.ColorRepresentation` | `0xffffff` | Line color (the default comes from `Line`) |
| lineWidth | `number` | `1` | Line width (the `Line` / `LineMaterial` prop; `linewidth` is also accepted) |

All props of `Line` are supported.

## Notes

- `<Line>` is not covered by this skill yet.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Edges.tsx>, <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Line.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/edges.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Outlines](./outlines.md)
