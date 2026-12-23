---
source: https://drei.docs.pmnd.rs/abstractions/svg
---

# Svg

Wrapper around the `three` [svg loader](https://threejs.org/examples/?q=sv#webgl_loader_svg) demo.

Accepts an SVG url or svg raw data.

## Signature / Usage

```js
<Svg src={urlOrRawSvgString} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| src | `string` | required | URL or SVG data (a string starting with `<svg`) |
| skipFill | `boolean` | — | Do not render fills |
| skipStrokes | `boolean` | — | Do not render strokes |
| fillMaterial | `meshBasicMaterial props` | — | Extra props for the fill material |
| strokeMaterial | `meshBasicMaterial props` | — | Extra props for the stroke material |
| fillMeshProps | `mesh props` | — | Extra props for the fill meshes |
| strokeMeshProps | `mesh props` | — | Extra props for the stroke meshes |

Other `object3D` props are passed through.

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Svg.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/svg.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
