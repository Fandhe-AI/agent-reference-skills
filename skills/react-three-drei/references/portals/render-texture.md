---
source: https://drei.docs.pmnd.rs/portals/render-texture
---

# RenderTexture

This component allows you to render a live scene into a texture which you can then apply to a material. The contents of it run inside a portal and are separate from the rest of the canvas, therefore you can have events in there, environment maps, etc.

## Signature / Usage

```jsx
<mesh>
  <planeGeometry />
  <meshStandardMaterial>
    <RenderTexture attach="map">
      <mesh />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| width | `number` | canvas width | Width of the texture |
| height | `number` | canvas height | Height of the texture |
| samples | `number` | `8` | FBO samples |
| stencilBuffer | `boolean` | `false` | Stencil buffer |
| depthBuffer | `boolean` | `true` | Depth buffer |
| generateMipmaps | `boolean` | `false` | Generate mipmaps |
| renderPriority | `number` | `0` | Render priority |
| eventPriority | `number` | `0` | Event priority |
| frames | `number` | `Infinity` | Frame count; `1` renders a single frame |
| compute | `(event: any, state: any, previous: any) => false \| undefined` | UV-based compute | Event compute |
| children | `React.ReactNode` | required | Children will be rendered into a portal |

Other `texture` props are applied to the render target texture, and `ref` receives that `THREE.Texture`.

## Notes

- Both `width` and `height`, explicit or taken from the canvas, are multiplied by the viewport `dpr`.
- The `frames` counter starts again from `0` whenever the component re-renders (from reading the source, not run).
- The default event compute raycasts the parent object and uses the UV of the hit.
- The example elides its closing tags, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/RenderTexture.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/portals/render-texture.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [RenderCubeTexture](./render-cube-texture.md)
- [MeshPortalMaterial](./mesh-portal-material.md)
- [useFBO](../misc/fbo-use-fbo.md)
