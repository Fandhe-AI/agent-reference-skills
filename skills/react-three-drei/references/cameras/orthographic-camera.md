---
source: https://drei.docs.pmnd.rs/cameras/orthographic-camera
---

# OrthographicCamera

A responsive [THREE.OrthographicCamera](https://threejs.org/docs/#api/en/cameras/OrthographicCamera) that can set itself as the default.

## Signature / Usage

```jsx
<OrthographicCamera makeDefault {...props}>
  <mesh />
</OrthographicCamera>
```

You can use the OrthographicCamera to film contents into a RenderTarget, it has the same API as PerspectiveCamera.

```jsx
<OrthographicCamera position={[0, 0, 10]}>
  {(texture) => (
    <mesh geometry={plane}>
      <meshBasicMaterial map={texture} />
    </mesh>
  )}
</OrthographicCamera>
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

Other `orthographicCamera` props are passed through; `left` / `right` / `top` / `bottom` default to the canvas size.

## Notes

- `frames` defaults to `Infinity`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/OrthographicCamera.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/cameras/orthographic-camera.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [PerspectiveCamera](./perspective-camera.md)
