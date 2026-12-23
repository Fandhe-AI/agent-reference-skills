---
source: https://drei.docs.pmnd.rs/performances/detailed
---

# Detailed

A wrapper around [THREE.LOD](https://threejs.org/docs/#api/en/objects/LOD) (Level of detail).

## Signature / Usage

```jsx
<Detailed distances={[0, 10, 20]} {...props}>
  <mesh geometry={highDetail} />
  <mesh geometry={mediumDetail} />
  <mesh geometry={lowDetail} />
</Detailed>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| children | `React.ReactElement<Object3D>[]` | required | One object per level |
| distances | `number[]` | required | Distance for the child at the same index |
| hysteresis | `number` | `0` | Hysteresis applied to every level |

Other `lOD` props are passed through.

## Notes

- The levels are rebuilt after every render and `lod.update(camera)` runs every frame.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Detailed.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/performances/detailed.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
