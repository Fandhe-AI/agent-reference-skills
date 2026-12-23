---
source: https://drei.docs.pmnd.rs/cameras/cube-camera
---

# CubeCamera

A [THREE.CubeCamera](https://threejs.org/docs/#api/en/cameras/CubeCamera) that returns its texture as a render-prop. It makes children invisible while rendering to the internal buffer so that they are not included in the reflection.

## Signature / Usage

Using the `frames` prop you can control if this camera renders indefinitely or statically (a given number of times).
If you have two static objects in the scene, make it `frames={2}` for instance, so that both objects get to "see" one another in the reflections, which takes multiple renders.
If you have moving objects, unset the prop and use a smaller `resolution` instead.

```jsx
<CubeCamera>
  {(texture) => (
    <mesh>
      <sphereGeometry />
      <meshStandardMaterial envMap={texture} />
    </mesh>
  )}
</CubeCamera>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| frames | `number` | `Infinity` | Number of frames to render after each render of the component (see Notes) |
| resolution | `number` | `256` | Resolution of the FBO |
| near | `number` | `0.1` | Camera near |
| far | `number` | `1000` | Camera far |
| envMap | `THREE.Texture` | — | Custom environment map that is temporarily set as the scene's background |
| fog | `Fog \| FogExp2` | — | Custom fog that is temporarily set as the scene's fog |
| children | `(tex: Texture) => React.ReactNode` | — | The contents of CubeCamera will be hidden when filming the cube |

Other `group` props are passed through.

## Notes

- The published type marks `children` as required; in the implementation it is optional.
- The frame counter is a local variable, so it starts again at 0 whenever the component re-renders; `frames={2}` then renders the cube two more times.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/CubeCamera.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/cameras/cube-camera.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [PerspectiveCamera](./perspective-camera.md)
- [Environment](../staging/environment.md)
