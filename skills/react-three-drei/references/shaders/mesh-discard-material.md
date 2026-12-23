---
source: https://drei.docs.pmnd.rs/shaders/mesh-discard-material
---

# MeshDiscardMaterial

A material that renders nothing. In comparison to `<mesh visible={false}` it can be used to hide objects from the scene while still displays shadows and children.

## Signature / Usage

Adapted (not in the official docs): the misspelled `torusKnotGeonetry` element is renamed to `torusKnotGeometry`.

```jsx
<mesh castShadow>
  <torusKnotGeometry />
  <MeshDiscardMaterial />
  {/* Shadows and edges will show, but the model itself won't */}
  <Edges />
```

## Notes

- The official example names `torusKnotGeonetry`, which is not a three.js element.
- It accepts `shaderMaterial` props.
- The example elides its closing `</mesh>` tag, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/MeshDiscardMaterial.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/shaders/mesh-discard-material.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Edges](../abstractions/edges.md)
