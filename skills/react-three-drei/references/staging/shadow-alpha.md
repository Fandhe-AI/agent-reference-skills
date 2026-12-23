---
source: https://drei.docs.pmnd.rs/staging/shadow-alpha
---

# ShadowAlpha

Makes an object's shadow respect its opacity and alphaMap.

## Signature / Usage

```jsx
<mesh>
  <geometry />
  <material transparent opacity={0.5} />

  <ShadowAlpha
    opacity={undefined} // number. Override the opacity of the shadow.
    alphaMap={undefined} // THREE.Texture. Override the alphaMap of the shadow
  />
</mesh>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| opacity | `number` | the material's `opacity` | Override the opacity of the shadow |
| alphaMap | `THREE.Texture \| boolean` | the material's `alphaMap` | Override the alphaMap of the shadow; `false` ignores it |

## Notes

- This component uses Screendoor transparency using a dither pattern. This pattern is noticeable when the camera gets close to the shadow.
- `<geometry />` and `<material />` in the example stand for a real geometry and material, for instance `<boxGeometry />` and `<meshStandardMaterial />`.
- It attaches a `customDepthMaterial` and a `customDistanceMaterial` to the parent mesh, replacing any of your own.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/ShadowAlpha.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/shadow-alpha.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [AccumulativeShadows](./accumulative-shadows.md)
- [MeshDiscardMaterial](../shaders/mesh-discard-material.md)
