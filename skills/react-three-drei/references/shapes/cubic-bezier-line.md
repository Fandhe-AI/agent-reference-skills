---
source: https://drei.docs.pmnd.rs/shapes/cubic-bezier-line
---

# CubicBezierLine

Renders a THREE.Line2 using THREE.CubicBezierCurve3 for interpolation.

## Signature / Usage

```jsx
<CubicBezierLine
  start={[0, 0, 0]}               // Starting point
  end={[10, 0, 10]}               // Ending point
  midA={[5, 0, 0]}                // First control point
  midB={[0, 0, 5]}                // Second control point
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
| start | `Vector3 \| [number, number, number]` | required | Starting point |
| end | `Vector3 \| [number, number, number]` | required | Ending point |
| midA | `Vector3 \| [number, number, number]` | required | First control point |
| midB | `Vector3 \| [number, number, number]` | required | Second control point |
| segments | `number` | `20` | Number of divisions of the generated line |

All other [Line](./line.md) props (`color`, `lineWidth`, `dashed`, `Line2` and `LineMaterial` props) are supported.

## Notes

- The official example says `color` defaults to `"black"`; the default comes from `Line` and is `0xffffff` (white).
- `vertexColors` are not interpolated: give one color for each generated point (`segments + 1`).
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/CubicBezierLine.tsx>, <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Line.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/shapes/cubic-bezier-line.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Line](./line.md)
- [QuadraticBezierLine](./quadratic-bezier-line.md)
