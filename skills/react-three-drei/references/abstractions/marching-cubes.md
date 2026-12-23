---
source: https://drei.docs.pmnd.rs/abstractions/marching-cubes
---

# MarchingCubes

An abstraction for threes [MarchingCubes](https://threejs.org/examples/#webgl_marchingcubes)

## Signature / Usage

```jsx
<MarchingCubes resolution={50} maxPolyCount={20000} enableUvs={false} enableColors={true}>
  <MarchingCube strength={0.5} subtract={12} color={new Color('#f0f')} position={[0.5, 0.5, 0.5]} />

  <MarchingPlane planeType="y" strength={0.5} subtract={12} />
</MarchingCubes>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| resolution | `number` | `28` | `MarchingCubes`: grid resolution |
| maxPolyCount | `number` | `10000` | `MarchingCubes`: maximum polygon count |
| enableUvs | `boolean` | `false` | `MarchingCubes`: generate UVs |
| enableColors | `boolean` | `false` | `MarchingCubes`: generate vertex colors |
| strength | `number` | `0.5` | `MarchingCube` / `MarchingPlane`: strength |
| subtract | `number` | `12` | `MarchingCube` / `MarchingPlane`: subtract |
| color | `Color` | — | `MarchingCube`: ball color |
| planeType | `'x' \| 'y' \| 'z'` | `'x'` | `MarchingPlane`: plane axis |

## Notes

- `MarchingCube` and `MarchingPlane` must be children of `MarchingCubes`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/MarchingCubes.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/marching-cubes.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
