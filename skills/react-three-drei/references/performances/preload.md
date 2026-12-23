---
source: https://drei.docs.pmnd.rs/performances/preload
---

# Preload

The WebGLRenderer will compile materials only when they hit the frustum, which can cause jank. This component precompiles the scene using [gl.compile](https://threejs.org/docs/#api/en/renderers/WebGLRenderer.compile) which makes sure that your app is responsive from the get go.

By default gl.compile will only preload visible objects, if you supply the `all` prop, it will circumvent that. With the `scene` and `camera` props you could also use it in portals.

## Signature / Usage

```jsx
<Canvas>
  <Suspense fallback={null}>
    <Model />
    <Preload all />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| all | `boolean` | — | Temporarily make invisible objects visible while compiling |
| scene | `Object3D` | state's `scene` | Scene to compile |
| camera | `Camera` | state's `camera` | Camera used for compiling |

## Notes

- It runs once, in a layout effect on mount, and also renders the scene once with a temporary 128px cube camera.
- The example elides its closing tags, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Preload.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/performances/preload.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
