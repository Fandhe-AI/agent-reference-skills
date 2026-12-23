---
source: https://drei.docs.pmnd.rs/shapes/screen-quad
---

# ScreenQuad

A triangle that fills the screen, ideal for full-screen fragment shader work (raymarching, postprocessing).

## Signature / Usage

```jsx
<ScreenQuad>
  <myMaterial />
</ScreenQuad>
```

[Why a triangle?](https://www.cginternals.com/en/blog/2018-01-10-screen-aligned-quads-and-triangles.html)

[Use as a post processing mesh](https://medium.com/@luruke/simple-postprocessing-in-three-js-91936ecadfb7)

## Notes

- The geometry has only a 2-component `position` in clip space and no `uv`; the vertex shader has to output it directly to `gl_Position`.
- `frustumCulled` is `false`. Other `mesh` props are passed through.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/ScreenQuad.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/shapes/screen-quad.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [shaderMaterial](../shaders/shader-material.md)
