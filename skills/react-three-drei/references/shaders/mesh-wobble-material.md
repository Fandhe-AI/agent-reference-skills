---
source: https://drei.docs.pmnd.rs/shaders/mesh-wobble-material
---

# MeshWobbleMaterial

This material makes your geometry wobble and wave around. It was taken from the [threejs-examples](https://threejs.org/examples/#webgl_materials_modified) and adapted into a self-contained material.

## Signature / Usage

```jsx
<mesh>
  <boxGeometry />
  <MeshWobbleMaterial factor={1} speed={10} />
</mesh>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| speed | `number` | `1` | Multiplier for the elapsed time |
| factor | `number` | `1` | Wobble amount |

It is based on `THREE.MeshStandardMaterial` and accepts its props.

## Notes

- The `time` uniform is overwritten on every frame with `elapsedTime * speed`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/MeshWobbleMaterial.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/shaders/mesh-wobble-material.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [MeshDistortMaterial](./mesh-distort-material.md)
