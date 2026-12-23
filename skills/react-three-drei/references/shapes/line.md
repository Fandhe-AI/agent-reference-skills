---
source: https://drei.docs.pmnd.rs/shapes/line
---

# Line

Renders a THREE.Line2 or THREE.LineSegments2 (depending on the value of `segments`).

## Signature / Usage

```jsx
<Line
  points={[[0, 0, 0], ...]}       // Array of points, Array<Vector3 | Vector2 | [number, number, number] | [number, number] | number>
  color="black"                   // Default
  lineWidth={1}                   // In pixels (default)
  segments                        // If true, renders a THREE.LineSegments2. Otherwise, renders a THREE.Line2
  dashed={false}                  // Default
  vertexColors={[[0, 0, 0], ...]} // Optional array of RGB values for each point
  {...lineProps}                  // All THREE.Line2 props are valid
  {...materialProps}              // All THREE.LineMaterial props are valid
/>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| points | `ReadonlyArray<Vector3 \| Vector2 \| [number, number, number] \| [number, number] \| number>` | required | Array of points |
| color | `THREE.ColorRepresentation` | `0xffffff` | Line color |
| lineWidth | `number` | `1` | Width in pixels; `linewidth` is also accepted and takes precedence |
| segments | `boolean` | `false` | If true, renders a `THREE.LineSegments2`, otherwise a `THREE.Line2` |
| dashed | `boolean` | `false` | Dashed line |
| vertexColors | `ReadonlyArray<Color \| [number, number, number] \| [number, number, number, number]>` | — | Color for each point, RGB or RGBA |

All `THREE.Line2` and `THREE.LineMaterial` props are valid.

## Notes

- The official example says `color` defaults to `"black"`; v10.7.9 uses `0xffffff` (white).
- RGBA `vertexColors` make the material `transparent`.
- Avoid passing `color` together with `vertexColors`: after a re-render that does not rebuild the geometry, `color` is applied to the material and tints the vertex colors (from reading the source, not run).
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Line.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/shapes/line.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [CatmullRomLine](./catmull-rom-line.md)
- [CubicBezierLine](./cubic-bezier-line.md)
- [QuadraticBezierLine](./quadratic-bezier-line.md)
- [Edges](../abstractions/edges.md)
- [Segments](../performances/segments.md)
