---
source: https://drei.docs.pmnd.rs/performances/bake-shadows
---

# BakeShadows

Sets `gl.shadowMap.autoUpdate` to `false` while mounted and requests a single `gl.shadowMap.needsUpdate = true` afterwards. This freezes all shadow maps the moment this component comes in, which makes shadows performant again (with the downside that they are now static). Mount this component in lock-step with your models, for instance by dropping it into the same suspense boundary of a model that loads.

## Signature / Usage

```jsx
<Canvas>
  <Suspense fallback={null}>
    <Model />
    <BakeShadows />
```

## Notes

- The component takes no props. Unmounting sets both `autoUpdate` and `needsUpdate` back to `true`.
- The example elides its closing tags, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/BakeShadows.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/performances/bake-shadows.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
