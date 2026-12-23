---
source: https://drei.docs.pmnd.rs/shapes/quadratic-bezier-line
---

# QuadraticBezierLine

Renders a THREE.Line2 using THREE.QuadraticBezierCurve3 for interpolation.

## Signature / Usage

```jsx
<QuadraticBezierLine
  start={[0, 0, 0]}               // Starting point, can be an array or a vec3
  end={[10, 0, 10]}               // Ending point, can be an array or a vec3
  mid={[5, 0, 5]}                 // Optional control point, can be an array or a vec3
  color="black"                   // Default
  lineWidth={1}                   // In pixels (default)
  dashed={false}                  // Default
  vertexColors={[[0, 0, 0], ...]} // Optional array of RGB values for each point
  {...lineProps}                  // All THREE.Line2 props are valid
  {...materialProps}              // All THREE.LineMaterial props are valid
/>
```

You can also update the line runtime.

Adapted (not in the official docs): the dependency array passed as the second argument of `useFrame` and the unmatched closing brace are removed.

```jsx
const ref = useRef()
useFrame((state) => {
  ref.current.setPoints(
    [0, 0, 0],
    [10, 0, 0],
    // [5, 0, 0] // Optional: mid-point
  )
})
return <QuadraticBezierLine ref={ref} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| start | `Vector3 \| [number, number, number]` | `[0, 0, 0]` | Starting point |
| end | `Vector3 \| [number, number, number]` | `[0, 0, 0]` | Ending point |
| mid | `Vector3 \| [number, number, number]` | `(end.x, start.y, end.z)` | Optional control point |
| segments | `number` | `20` | Number of divisions of the generated line |

All other [Line](./line.md) props (`color`, `lineWidth`, `dashed`, `Line2` and `LineMaterial` props) are supported.

### Ref

| Name | Type | Description |
| --- | --- | --- |
| setPoints | `(start, end, mid) => void` | Updates the curve without a re-render; `ref` is the `Line2` with this method added |

## Notes

- The official example says `color` defaults to `"black"`; the default comes from `Line` and is `0xffffff` (white).
- `vertexColors` are not interpolated: give one color for each generated point (`segments + 1`).
- `setPoints` ignores the `segments` prop and always uses 20 divisions (from reading the source, not run).
- The second argument of `useFrame` is a numeric render priority, not a dependency array as in the official example.
- The official runtime update example ends with an unmatched `}`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/QuadraticBezierLine.tsx>, <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Line.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/shapes/quadratic-bezier-line.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Line](./line.md)
- [CubicBezierLine](./cubic-bezier-line.md)
