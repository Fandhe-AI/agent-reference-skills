---
source: https://drei.docs.pmnd.rs/loaders/cube-texture-use-cube-texture
---

# CubeTexture / useCubeTexture

A convenience hook that uses `useLoader` and `CubeTextureLoader`

## Signature / Usage

```jsx
const envMap = useCubeTexture(['px.png', 'nx.png', 'py.png', 'ny.png', 'pz.png', 'nz.png'], { path: 'cube/' })
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| files | `string[]` | required | The six image files: first argument of `useCubeTexture`, `files` prop of `CubeTexture` |
| path | `string` | required | Base path set on the loader (`{ path }` option or `path` prop) |
| children | `(tex: Texture) => React.ReactNode` | — | `CubeTexture`: render function receiving the texture |

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- `useCubeTexture.preload(files, { path })` is also available.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/CubeTexture.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/cube-texture-use-cube-texture.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
