---
source: https://drei.docs.pmnd.rs/portals/fisheye
---

# Fisheye

This component will take over system rendering. It portals its children into a cubemap which is then projected onto a sphere. The sphere is rendered out on the screen, filling it. You can lower the resolution to increase performance. Six renders per frame are necessary to construct a full fisheye view, and since each facet of the cubemap only takes a portion of the screen full resolution is not necessary. You can also reduce the amount of segments (resulting in edgier rounds).

## Signature / Usage

```jsx
<Canvas camera={{ position: [0, 0, 5] }}>
  <Fisheye>
    <YourScene />
  </Fisheye>
  <OrbitControls />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| zoom | `number` | `0` | Zoom factor, 0..1 |
| segments | `number` | `64` | Number of sphere segments |
| resolution | `number` | `896` | Cubemap resolution (for each of the 6 takes), `null` means full screen resolution |
| children | `React.ReactNode` | required | Children will be projected into the fisheye |
| renderPriority | `number` | `1` | Render priority |

Other `mesh` props are passed to the sphere mesh.

## Notes

- `resolution` is multiplied by the viewport `dpr`.
- With `renderPriority={0}` the component does not take over rendering (from reading the source, not run).
- A `scale` prop is overwritten by the internally computed sphere radius.
- The example elides its closing `</Canvas>` tag, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Fisheye.tsx>, <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/RenderCubeTexture.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/portals/fisheye.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [RenderCubeTexture](./render-cube-texture.md)
