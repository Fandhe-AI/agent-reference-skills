---
source: https://drei.docs.pmnd.rs/cameras/perspective-camera
---

# PerspectiveCamera

A responsive [THREE.PerspectiveCamera](https://threejs.org/docs/#api/en/cameras/PerspectiveCamera) that can set itself as the default.

## Signature / Usage

```jsx
<PerspectiveCamera makeDefault {...props} />
<mesh />
```

You can also give it children, which will now occupy the same position as the camera and follow along as it moves.

```jsx
<PerspectiveCamera makeDefault {...props}>
  <mesh />
</PerspectiveCamera>
```

You can also drive it manually, it won't be responsive and you have to calculate aspect ratio yourself.

```jsx
<PerspectiveCamera manual aspect={...} onUpdate={(c) => c.updateProjectionMatrix()}>
```

You can use the PerspectiveCamera to film contents into a RenderTarget, similar to CubeCamera. As a child you must provide a render-function which receives the texture as its first argument. The result of that function will _not follow the camera_, instead it will be set invisible while the FBO renders so as to avoid issues where the meshes that receive the texture are interrering.

```jsx
<PerspectiveCamera position={[0, 0, 10]}>
  {(texture) => (
    <mesh geometry={plane}>
      <meshBasicMaterial map={texture} />
    </mesh>
  )}
</PerspectiveCamera>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| makeDefault | `boolean` | — | Registers the camera as the system default, fiber will start rendering with it |
| manual | `boolean` | — | Making it manual will stop responsiveness and you have to calculate aspect ratio yourself |
| children | `React.ReactNode \| ((texture: THREE.Texture) => React.ReactNode)` | — | The contents will either follow the camera, or be hidden when filming if you pass a function |
| frames | `number` | `Infinity` | Number of frames to render (render-function children) |
| resolution | `number` | `256` | Resolution of the FBO |
| envMap | `THREE.Texture` | — | Optional environment map for functional use |

Other `perspectiveCamera` props are passed through.

## Notes

- The published type comment gives `0` as the default of `frames`; in v10.7.9 the default is `Infinity`.
- The manual example elides its closing tag, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/PerspectiveCamera.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/cameras/perspective-camera.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [OrthographicCamera](./orthographic-camera.md)
- [CubeCamera](./cube-camera.md)
