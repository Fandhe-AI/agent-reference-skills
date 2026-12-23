---
source: https://drei.docs.pmnd.rs/misc/trail-use-trail
---

# Trail / useTrail

A hook to obtain an array of points that make up a [Trail](../abstractions/trail.md). You can use this array to drive your own `MeshLine` or make a trail out of anything you please.

The hook returns a ref, which means updates to it will not trigger a re-draw, thus keeping this cheap.

## Signature / Usage

Adapted (not in the official docs): `setPoints` is called on the mesh `geometry` instead of `position`.

```js
const points = useTrail(
  target, // Required target object. This object will produce the trail.
  {
    length, // Length of the line
    decay, // How fast the line fades away
    local, // Wether to use the target's world or local positions
    stride, // Min distance between previous and current point
    interval, // Number of frames to wait before next calculation
  }
)

// To use...
useFrame(() => {
  meshLineRef.current.geometry.setPoints(points.current)
})
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| target | `Object3D` | required | First argument: object producing the trail |
| length | `number` | `1` | Length of the line |
| decay | `number` | `1` | How fast the line fades away |
| local | `boolean` | `false` | Use the target's local instead of world positions |
| stride | `number` | `0` | Min distance between previous and current point |
| interval | `number` | `1` | Number of frames to wait before next calculation |

## Notes

- The published page gives the return type as `RefObject<Vector3[]>`; in v10.7.9 it is a ref holding a `Float32Array` of xyz values.
- The published example calls `meshLineRef.current.position.setPoints`. A mesh `position` is a `Vector3` without `setPoints`; the method belongs to the `meshline` geometry (`MeshLineGeometry`, which `Trail` uses), so it is called on `geometry`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Trail.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/trail-use-trail.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Trail](../abstractions/trail.md)
