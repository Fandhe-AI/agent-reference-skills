---
source: https://drei.docs.pmnd.rs/loaders/trail-texture-use-trail-texture
---

# TrailTexture / useTrailTexture

This hook returns a `THREE.Texture` with a pointer trail which can be used in shaders to control displacement among other things, and a movement callback `event => void` which reads from `event.uv`.

## Signature / Usage

```jsx
const [texture, onMove] = useTrailTexture(config)
return (
  <mesh onPointerMove={onMove}>
    <meshStandardMaterial displacementMap={texture} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| size | `number` | `256` | Texture size |
| maxAge | `number` | `750` | Max age (ms) of trail points |
| radius | `number` | `0.3` | Trail radius |
| intensity | `number` | `0.2` | Canvas trail opacity |
| interpolate | `number` | `0` | Add points in between slow pointer events |
| smoothing | `number` | `0` | Moving average of pointer force |
| minForce | `number` | `0.3` | Minimum pointer force |
| blend | `CanvasRenderingContext2D['globalCompositeOperation']` | `'screen'` | Blend mode |
| ease | `(t: number) => number` | circular ease-out | Easing |

A `TrailTexture` component takes the same options and passes `[texture, onMove]` to its `children` function.

## Notes

- The example elides its closing tags, as published.
- The texture is created again whenever an option changes, including `ease`: pass a stable function, because an inline one gives a new texture and an empty trail on every render.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/TrailTexture.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/trail-texture-use-trail-texture.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Trail](../abstractions/trail.md)
