---
source: https://drei.docs.pmnd.rs/shapes/catmull-rom-line
---

# CatmullRomLine

Renders a THREE.Line2 using THREE.CatmullRomCurve3 for interpolation.

## Signature / Usage

```jsx
<CatmullRomLine
  points={[[0, 0, 0], ...]}       // Array of Points
  closed={false}                  // Default
  curveType="centripetal"         // One of "centripetal" (default), "chordal", or "catmullrom"
  tension={0.5}                   // Default (only applies to "catmullrom" curveType)
  color="black"                   // Default
  lineWidth={1}                   // In pixels (default)
  dashed={false}                  // Default
  vertexColors={[[0, 0, 0], ...]} // Optional array of RGB values for each point
  {...lineProps}                  // All THREE.Line2 props are valid
  {...materialProps}              // All THREE.LineMaterial props are valid
/>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| points | `Array<Vector3 \| [number, number, number]>` | required | Points the curve passes through |
| closed | `boolean` | `false` | Close the curve |
| curveType | `'centripetal' \| 'chordal' \| 'catmullrom'` | `'centripetal'` | Curve type |
| tension | `number` | `0.5` | Only applies to the `catmullrom` curve type |
| segments | `number` | `20` | Number of divisions of the generated line |
| vertexColors | `Array<Color \| [number, number, number]>` | — | Colors interpolated along the line |

All other [Line](./line.md) props (`color`, `lineWidth`, `dashed`, `Line2` and `LineMaterial` props) are supported.

## Notes

- The official example says `color` defaults to `"black"`; the default comes from `Line` and is `0xffffff` (white).
- Here `segments` is a number of divisions, not the boolean of `Line`.
- `vertexColors` needs at least two entries; they are interpolated, unless their count is `segments + 1`, in which case they are used as they are.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/CatmullRomLine.tsx>, <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Line.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/shapes/catmull-rom-line.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Line](./line.md)
- [MotionPathControls](../controls/motion-path-controls.md)
