---
source: https://drei.docs.pmnd.rs/shaders/point-material
---

# PointMaterial

Antialiased round dots. It takes the same props as regular [THREE.PointsMaterial](https://threejs.org/docs/index.html?q=PointsMaterial#api/en/materials/PointsMaterial) on which it is based.

## Signature / Usage

```jsx
<points>
  <PointMaterial transparent vertexColors size={15} sizeAttenuation={false} depthWrite={false} />
</points>
```

## Notes

- The round edge is cut out through alpha, so set `transparent`.
- The example shows the material only; `points` also needs a geometry.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/PointMaterial.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/shaders/point-material.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Points](../performances/points.md)
