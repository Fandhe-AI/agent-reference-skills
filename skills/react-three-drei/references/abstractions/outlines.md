---
source: https://drei.docs.pmnd.rs/abstractions/outlines
---

# Outlines

An ornamental component that extracts the geometry from its parent and displays an [inverted-hull outline](https://bnpr.gitbook.io/bnpr/outline/inverse-hull-method). Supported parents are `<mesh>`, `<skinnedMesh>` and `<instancedMesh>`.

## Signature / Usage

```jsx
<mesh>
  <boxGeometry />
  <meshBasicMaterial />
  <Outlines thickness={0.05} color="hotpink" />
</mesh>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| color | `ReactThreeFiber.Color` | `black` | Outline color |
| screenspace | `boolean` | `false` | Line thickness is independent of zoom |
| opacity | `number` | `1` | Outline opacity |
| transparent | `boolean` | `false` | Outline transparency |
| thickness | `number` | `0.05` | Outline thickness |
| angle | `number` | `Math.PI` | Geometry crease angle (0 === no crease) |
| clippingPlanes | `THREE.Plane[]` | — | Clipping planes, work the same as clipping planes on any material |
| toneMapped | `boolean` | `true` | Material tone mapping |
| polygonOffset | `boolean` | `false` | Material polygon offset |
| polygonOffsetFactor | `number` | `0` | Material polygon offset factor |
| renderOrder | `number` | `0` | Render order of the outline mesh |

Other `group` props are passed through.

## Notes

- The published `OutlinesProps` type marks the props as required; in the implementation all of them are optional.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Outlines.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/outlines.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Edges](./edges.md)
