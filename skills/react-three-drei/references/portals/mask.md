---
source: https://drei.docs.pmnd.rs/portals/mask
---

# Mask / useMask

Masks use the stencil buffer to cut out areas of the screen. This is usually cheaper as it doesn't require double renders or createPortal.

## Signature / Usage

First you need to define a mask, give it the shape that you want.

```jsx
<Mask id={1}>
  <planeGeometry />
  <meshBasicMaterial />
</Mask>
```

Now refer to it with the `useMask` hook and the same id, your content will now be masked out by the geometry defined above.

```jsx
const stencil = useMask(1)
return (
  <mesh>
    <torusKnotGeometry />
    <meshStandardMaterial {...stencil} />
```

You can build compound masks with multiple shapes by re-using an id. You can also use the mask as a normal mesh by providing `colorWrite` and `depthWrite` props.

```jsx
<Mask position={[-1, 0, 0]} id={1}>
  <planeGeometry />
  <meshBasicMaterial />
</Mask>
<Mask colorWrite depthWrite position={[1, 0, 0]} id={1}>
  <circleGeometry />
  <meshBasicMaterial />
</Mask>
```

Invert masks individually by providing a 2nd boolean argument to the `useMask` hook.

```jsx
const stencil = useMask(1, true)
```

## Options / Props

### `<Mask>`

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| id | `number` | `1` | Required by the type. Each mask must have an id, you can have compound masks referring to the same id |
| colorWrite | `boolean` | `false` | If colors of the masks own material will leak through |
| depthWrite | `boolean` | `false` | If depth of the masks own material will leak through |

Other `mesh` props are passed through.

### `useMask(id, inverse)`

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| id | `number` | required | Id of the mask to test against |
| inverse | `boolean` | `false` | Invert the mask |

## Notes

- The canvas needs a stencil buffer: pass `<Canvas gl={{ stencil: true }}>`. `THREE.WebGLRenderer` defaults to `stencil: false` since three r163, and React Three Fiber 9.8.2 does not override it. See <https://github.com/mrdoob/three.js/blob/r163/src/renderers/WebGLRenderer.js> and <https://github.com/pmndrs/react-three-fiber/blob/v9.8.2/packages/fiber/src/core/renderer.ts>.
- `renderOrder` of a mask defaults to `-id`.
- The `useMask` mesh example elides its closing tag, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Mask.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/portals/mask.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [MeshPortalMaterial](./mesh-portal-material.md)
