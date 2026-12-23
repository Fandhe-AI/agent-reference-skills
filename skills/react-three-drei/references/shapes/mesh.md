---
source: https://drei.docs.pmnd.rs/shapes/mesh
---

# Mesh

Short-cuts for a [mesh](https://threejs.org/docs/#api/en/objects/Mesh) with a [buffer geometry](https://threejs.org/docs/#api/en/core/BufferGeometry).

## Signature / Usage

```jsx
<Box
  args={[1, 1, 1]}                // Args for the buffer geometry
  {...meshProps}                  // All THREE.Mesh props are valid
/>

// Plane with buffer geometry args
<Plane args={[2, 2]} />

// Box with color set on the default MeshBasicMaterial
<Box material-color="hotpink" />

// Sphere with a MeshStandardMaterial
<Sphere>
  <meshStandardMaterial color="hotpink" />
</Sphere>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| args | constructor arguments of the matching geometry | — | Args for the buffer geometry |

All `THREE.Mesh` props are valid.

## Notes

- v10.7.9 exports 19 shapes: `Box`, `Circle`, `Cone`, `Cylinder`, `Sphere`, `Plane`, `Tube`, `Torus`, `TorusKnot`, `Tetrahedron`, `Ring`, `Polyhedron`, `Icosahedron`, `Octahedron`, `Dodecahedron`, `Extrude`, `Lathe`, `Capsule` and `Shape`.
- `Shape` also computes UVs for its geometry.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/shapes.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/shapes/mesh.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [RoundedBox](./rounded-box.md)
- [ScreenSizer](../abstractions/screen-sizer.md)
