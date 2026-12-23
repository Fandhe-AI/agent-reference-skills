---
source: https://drei.docs.pmnd.rs/shaders/mesh-distort-material
---

# MeshDistortMaterial

This material makes your geometry distort following simplex noise.

## Signature / Usage

```jsx
<mesh>
  <boxGeometry />
  <MeshDistortMaterial distort={1} speed={10} />
</mesh>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| speed | `number` | `1` | Multiplier for the elapsed time that drives the noise |
| distort | `number` | `0.4` | Distortion amount |
| radius | `number` | `1` | Radius factor applied to the vertex positions |
| factor | `number` | — | Declared in the type, not used by the shader |

It is based on `THREE.MeshPhysicalMaterial` and accepts its props.

## Notes

- The `time` uniform is overwritten on every frame with `elapsedTime * speed`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/MeshDistortMaterial.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/shaders/mesh-distort-material.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [MeshWobbleMaterial](./mesh-wobble-material.md)
