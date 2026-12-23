---
source: https://drei.docs.pmnd.rs/misc/cube-camera-use-cube-camera
---

# CubeCamera / useCubeCamera

Creates a [`THREE.CubeCamera`](https://threejs.org/docs/#api/en/cameras/CubeCamera) that renders into a `fbo` renderTarget and that you can `update()`.

## Signature / Usage

```jsx
const { fbo, camera, update } = useCubeCamera()
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| resolution | `number` | `256` | Resolution of the FBO |
| near | `number` | `0.1` | Camera near |
| far | `number` | `1000` | Camera far |
| envMap | `THREE.Texture` | — | Custom environment map that is temporarily set as the scene's background |
| fog | `Fog \| FogExp2` | — | Custom fog that is temporarily set as the scene's fog |

### Return value

| Name | Type | Description |
| --- | --- | --- |
| fbo | `THREE.WebGLCubeRenderTarget` | Render target; its texture type is `HalfFloatType` |
| camera | `THREE.CubeCamera` | The cube camera; add it to the scene graph yourself if you need it positioned |
| update | `() => void` | Renders the scene into the render target |

## Notes

- Nothing is rendered until you call `update()`, typically from `useFrame`.
- `update` keeps the `envMap` and `fog` of the render that created it; it is created again only when the renderer, the scene or the camera (`near`, `far`, `resolution`) changes, so changing `envMap` or `fog` alone has no effect.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/CubeCamera.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/cube-camera-use-cube-camera.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [CubeCamera](../cameras/cube-camera.md)
