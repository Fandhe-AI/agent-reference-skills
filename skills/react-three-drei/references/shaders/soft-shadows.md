---
source: https://drei.docs.pmnd.rs/shaders/soft-shadows
---

# SoftShadows

Injects percent closer soft shadows (pcss) into threes shader chunk. Mounting and unmounting this component will lead to all shaders being be re-compiled, although it will only cause overhead if SoftShadows is mounted after the scene has already rendered, if it mounts with everything else in your scene shaders will compile naturally.

## Signature / Usage

```jsx
<SoftShadows />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| size | `number` | `25` | Size of the light source (the larger the softer the light) |
| samples | `number` | `10` | Number of samples (more samples less noise but more expensive) |
| focus | `number` | `0` | Depth focus, use it to shift the focal point (where the shadow is the sharpest), `0` is the beginning |

## Notes

- Changing `size`, `samples` or `focus` also recompiles the shaders.
- With a three.js version whose shadow shader uses `sampler2DShadow`, the component switches `gl.shadowMap.type` to `THREE.BasicShadowMap` while mounted and restores it on unmount.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/softShadows.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/shaders/soft-shadows.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [BakeShadows](../performances/bake-shadows.md)
