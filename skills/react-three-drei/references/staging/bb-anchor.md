---
source: https://drei.docs.pmnd.rs/staging/bb-anchor
---

# BBAnchor

A component using AABB (Axis-aligned bounding boxes) to offset children position by specified multipliers (`anchor` property) on each axis. You can use this component to change children positioning in regard of the parent's bounding box, eg. pinning [Html](../misc/html.md) component to one of the parent's corners. Multipliers determine the offset value based on the `AABB`'s size:

```
childrenAnchor = boundingBoxPosition + (boundingBoxSize * anchor / 2)
```

## Signature / Usage

```jsx
<BBAnchor
  anchor // THREE.Vector3 or [number, number, number]
  {...groupProps} // All THREE.Group props are valid
>
  {children}
</BBAnchor>
```

For instance, one could want the Html component to be pinned to `positive x`, `positive y`, and `positive z` corner of a [Box](../shapes/mesh.md) object:

```jsx
<Box>
  <BBAnchor anchor={[1, 1, 1]}>
    <Html center>
      <span>Hello world!</span>
    </Html>
  </BBAnchor>
</Box>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| anchor | `THREE.Vector3 \| [number, number, number]` | required | Multiplier per axis; `0` is the center, `1` and `-1` are the faces of the bounding box |

Other `group` props are passed through. `position` is overwritten on every frame.

## Notes

- In the first snippet `anchor` stands for a real value; written without one it is the boolean `true`, which is not a valid anchor.
- The offset is added to the parent's `position`, not to the center of its bounding box, so the result matches the formula only when the geometry is centered on the parent's origin.
- On mount the group is moved to the parent's parent, so that the children do not change the measured bounding box.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/BBAnchor.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/bb-anchor.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Html](../misc/html.md)
- [Center](./center.md)
