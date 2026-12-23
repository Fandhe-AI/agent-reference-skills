---
source: https://drei.docs.pmnd.rs/misc/fbo-use-fbo
---

# Fbo / useFBO

Creates a `THREE.WebGLRenderTarget`.

## Signature / Usage

```jsx
const target = useFBO({ stencilBuffer: false })
```

The rendertarget is automatically disposed when unmounted.

### `<Fbo>` component

You can access the renderTarget via children's render prop:

```jsx
<Fbo width={1024} height={1024} stencilBuffer={false}>
  {(renderTarget) => (
    <mesh>
      <planeGeometry />
      <meshBasicMaterial map={renderTarget.texture} />
    </mesh>
  )}
```

or exposed via `ref`:

```jsx
const renderTargetRef = useRef()
<Fbo ref={renderTargetRef} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| width | `number \| FBOSettings` | canvas width × dpr | Width in pixels, or the settings object |
| height | `number` | canvas height × dpr | Height in pixels |
| settings | `FBOSettings` | — | Third hook argument, used only when `width` is a number; on `Fbo` they are plain props |

`FBOSettings` is three's `RenderTargetOptions` plus the deprecated `depth`:

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| samples | `number` | `0` | MSAA samples |
| depthBuffer | `boolean` | — | When set to `true`, a float `depthTexture` is attached |
| depth | `boolean` | — | Deprecated, use `depthBuffer` |

## Notes

- Defaults are `LinearFilter` for `minFilter` / `magFilter` and `HalfFloatType`.
- The target is created once; later changes resize it and update `samples` (except to `0`), other settings are not reapplied.
- When `width` is not a number, the hook takes the settings from `width` and ignores the third argument. `Fbo` always passes its settings as the third argument, so without a numeric `width` its settings props (`samples`, `depthBuffer`, `stencilBuffer` and so on) are ignored.
- The `<Fbo>` render-prop example elides its closing tag, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Fbo.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/fbo-use-fbo.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [useDepthBuffer](./use-depth-buffer.md)
- [MeshTransmissionMaterial](../shaders/mesh-transmission-material.md)
- [RenderTexture](../portals/render-texture.md)
