---
source: https://drei.docs.pmnd.rs/portals/mesh-portal-material
---

# MeshPortalMaterial

A material that creates a portal into another scene. It is drawn onto the geometry of the mesh that it is applied to. It uses RenderTexture internally, but counteracts the perspective shift of the texture surface, the portals contents are thereby masked by it but otherwise in the same position as if they were in the original scene.

## Signature / Usage

```jsx
<mesh {...props}>
  <planeGeometry />
  <MeshPortalMaterial>
    <mesh>
      <sphereGeometry />
    </mesh>
  </MeshPortalMaterial>
</mesh>
```

You can optionally fade or blur the edges of the portal by providing a `blur` prop, do not forget to make the material transparent in that case. It uses SDF flood-fill to determine the shape, you can thereby blur any geometry.

```jsx
<MeshPortalMaterial transparent blur={0.5}>
```

It is also possible to _enter_ the portal. If blend is 0 your scene will render as usual, if blend is higher it will start to blend the root scene and the portal scene, if blend is 1 it will only render the portal scene. If you put a ref on the material you can transition entering the portal, for instance lerping blend if the camera is close, or on click.

```jsx
<MeshPortalMaterial blend={1}>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| blend | `number` | `0` | Mix the portals own scene with the world scene, 0 = world scene render, 0.5 = both scenes render, 1 = portal scene renders |
| blur | `number` | `0` | Edge fade blur, 0 = no blur |
| resolution | `number` | `512` | SDF resolution, the smaller the faster is the start-up time |
| worldUnits | `boolean` | `false` | By default portals use relative coordinates, contents are affected by the local matrix transform |
| eventPriority | `number` | `0` | Event priority |
| renderPriority | `number` | `0` | Render priority |
| events | `boolean` | `undefined` | Toggles events between the portal and the root scene, see Notes |

Other `shaderMaterial` props are passed through.

## Notes

- The published type comment says `events` "defaults to false" and disables events inside the portal. In v10.7.9 it is left unset by default; when a value is passed, events of the portal are set to `events` and events of the root to `!events`.
- The blur SDF is generated only once, the first time `blur` is non-zero; changing `resolution` afterwards does not regenerate it.
- While `blend > 0` the render priority becomes at least `1`, so the portal takes over the render loop.
- The partial `<MeshPortalMaterial>` examples show opening tags only, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/MeshPortalMaterial.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/portals/mesh-portal-material.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [RenderTexture](./render-texture.md)
- [Mask / useMask](./mask.md)
