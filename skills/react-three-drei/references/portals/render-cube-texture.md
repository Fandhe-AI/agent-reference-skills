---
source: https://drei.docs.pmnd.rs/portals/render-cube-texture
---

# RenderCubeTexture

This component allows you to render a live scene into a cubetexture which you can then apply to a material, for instance as an environment map (via the envMap property). The contents of it run inside a portal and are separate from the rest of the canvas, therefore you can have events in there, environment maps, etc.

## Signature / Usage

Adapted (not in the official docs): the `ref` is moved from the `mesh` to `RenderCubeTexture`, which is what exposes `RenderCubeTextureApi`.

```jsx
const api = useRef<RenderCubeTextureApi>(null!)
// ...
<mesh>
  <sphereGeometry args={[1, 64, 64]} />
    <meshBasicMaterial>
      <RenderCubeTexture ref={api} attach="envMap" flip>
        <mesh />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| stencilBuffer | `boolean` | `false` | Stencil buffer |
| depthBuffer | `boolean` | `true` | Depth buffer |
| generateMipmaps | `boolean` | `false` | Generate mipmaps |
| renderPriority | `number` | `-1` | Render priority |
| eventPriority | `number` | `0` | Event priority |
| frames | `number` | `Infinity` | Frame count; `1` renders a single frame |
| compute | `ComputeFunction` | `undefined` | Event compute |
| flip | `boolean` | `false` | Flip cubemap, see [WebGLCubeRenderTarget.js](https://github.com/mrdoob/three.js/blob/master/src/renderers/WebGLCubeRenderTarget.js) |
| resolution | `number` | `896` | Cubemap resolution (for each of the 6 takes), `null` means full screen resolution |
| children | `React.ReactNode` | required | Children will be rendered into a portal |
| near | `number` | `0.1` | Cube camera near plane |
| far | `number` | `1000` | Cube camera far plane |
| position | `ReactThreeFiber.Vector3` | — | Cube camera position |
| rotation | `ReactThreeFiber.Euler` | — | Cube camera rotation |
| scale | `ReactThreeFiber.Vector3` | — | Cube camera scale |
| quaternion | `ReactThreeFiber.Quaternion` | — | Cube camera quaternion |
| matrix | `ReactThreeFiber.Matrix4` | — | Cube camera matrix |
| matrixAutoUpdate | `boolean` | — | Cube camera matrixAutoUpdate |

Other `texture` props (except `rotation`) are applied to the cube texture.

### RenderCubeTextureApi

| Name | Type | Description |
| --- | --- | --- |
| scene | `THREE.Scene` | Portal scene |
| fbo | `THREE.WebGLCubeRenderTarget` | Cube render target |
| camera | `THREE.CubeCamera` | Cube camera |

## Notes

- The published type comment says `renderPriority` defaults to `0`; v10.7.9 uses `-1`.
- `resolution` is multiplied by the viewport `dpr`.
- The `frames` counter starts again from `0` whenever the component re-renders (from reading the source, not run).
- The official example attaches `ref={api}` to the `mesh`; the `RenderCubeTextureApi` ref belongs to `RenderCubeTexture`.
- The example elides its closing tags, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/RenderCubeTexture.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/portals/render-cube-texture.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [RenderTexture](./render-texture.md)
- [Fisheye](./fisheye.md)
- [CubeCamera](../cameras/cube-camera.md)
