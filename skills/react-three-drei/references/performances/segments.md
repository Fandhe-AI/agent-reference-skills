---
source: https://drei.docs.pmnd.rs/performances/segments
---

# Segments

A wrapper around [THREE.LineSegments](https://threejs.org/docs/#api/en/objects/LineSegments). This allows you to use thousands of segments under the same geometry.

## Signature / Usage

### Prop based

```jsx
<Segments
  limit={1000}
  lineWidth={1.0}
  // All THREE.LineMaterial props are valid
  {...materialProps}
>
  <Segment start={[0, 0, 0]} end={[0, 10, 0]} color="red" />
  <Segment start={[0, 0, 0]} end={[0, 10, 10]} color={[1, 0, 1]} />
</Segments>
```

### Ref based (for fast updates)

Adapted (not in the official docs): `start` and `end` are added to `<Segment>`.

```jsx
const ref = useRef()

// E.g. to change segment position each frame.
useFrame(() => {
  ref.current.start.set(0,0,0)
  ref.current.end.set(10,10,0)
  ref.current.color.setRGB(0,0,0)
})
// ...
<Segments
  limit={1000}
  lineWidth={1.0}
>
  <Segment ref={ref} start={[0, 0, 0]} end={[0, 10, 0]} />
</Segments>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| limit | `number` | `1000` | `Segments`: max amount of segments |
| lineWidth | `number` | `1.0` | `Segments`: line width |
| children | `React.ReactNode` | required | `Segments`: the `Segment` elements |
| start | `Vector3` | required | `Segment`: start point |
| end | `Vector3` | required | `Segment`: end point |
| color | `Color` | `'white'` | `Segment`: segment color |

`Segments` also accepts `LineMaterial` parameters.

## Notes

- `start` and `end` are required by the type, and the implementation throws a `TypeError` when one is missing; this is why the ref example is adapted.
- `<Segment>` must be used inside `<Segments>`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Segments.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/performances/segments.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
