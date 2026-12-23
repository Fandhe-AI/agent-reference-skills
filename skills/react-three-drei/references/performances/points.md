---
source: https://drei.docs.pmnd.rs/performances/points
---

# Points

A wrapper around [THREE.Points](https://threejs.org/docs/#api/en/objects/Points). It has the same api and properties as Instances.

## Signature / Usage

Adapted (not in the official docs): the `...` inside `<Point>` is removed and the `//` line between the tags is written as a JSX comment.

```jsx
<Points
  limit={1000} // Optional: max amount of items (for calculating buffer size)
  range={1000} // Optional: draw-range
>
  <pointsMaterial vertexColors />
  <Point position={[1, 2, 3]} color="red" onClick={onClick} onPointerOver={onPointerOver} />
  {/* As many as you want, make them conditional, mount/unmount them, lazy load them, etc ... */}
</Points>
```

If you just want to use buffers for position, color and size, you can use the alternative API:

```jsx
<Points positions={positionsBuffer} colors={colorsBuffer} sizes={sizesBuffer}>
  <pointsMaterial />
</Points>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| limit | `number` | `1000` | Component API: max amount of points |
| range | `number` | — | Component API: draw range |
| positions | `Float32Array` | — | Buffer API: point positions; selects the buffer API |
| colors | `Float32Array` | — | Buffer API: point colors |
| sizes | `Float32Array` | — | Buffer API: point sizes |
| stride | `2 \| 3` | `3` | Buffer API: item size of the position and color buffers |
| color | `ReactThreeFiber.Color` | `'white'` | `Point`: color of the point |
| size | `number` | `0` | `Point`: value written to the `size` attribute |

`Point` also accepts group props such as `position` and pointer events.

## Notes

- The buffer API is used only when `positions` is a `Float32Array`; its attributes are marked for upload every frame.
- Unlike `Instances`, the component API has no `frames` prop.
- In the published example, the `...` inside `<Point>` is not valid JSX and the `//` line between the tags would be rendered as text; the former is removed and the latter written as a JSX comment.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Points.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/performances/points.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Instances](./instances.md)
