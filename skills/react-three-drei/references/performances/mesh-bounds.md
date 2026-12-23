---
source: https://drei.docs.pmnd.rs/performances/mesh-bounds
---

# meshBounds

A very fast, but often good-enough bounds-only raycast for meshes. You can use this if performance has precedence over pointer precision.

## Signature / Usage

```jsx
<mesh raycast={meshBounds} />
```

## Notes

- It tests the bounding sphere and, when `geometry.boundingBox` exists, the bounding box; triangles are never tested.
- In v10.7.9 the reported `point` comes from the bounding-box test in the mesh's local space, and `distance` is measured from it to the ray origin. It is not recomputed when `geometry.boundingBox` is `null`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/meshBounds.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/performances/mesh-bounds.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Bvh](./bvh.md)
