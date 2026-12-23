---
source: https://drei.docs.pmnd.rs/staging/use-environment
---

# useEnvironment

A convenience hook to load an environment map. It takes the loading props of the [`<Environment />`](./environment.md) component.

## Signature / Usage

You can use it without properties, which will default to px, nx, py, ny, pz, nz as `*.png` files inside your /public directory.

```jsx
const cubeTexture = useEnvironment()
```

Or you can specify from where to load the files.

```jsx
const presetTexture = useEnvironment({ preset: 'city' })
const rgbeTexture = useEnvironment({ files: 'model.hdr' })
const cubeTexture = useEnvironment({ files: ['px', 'nx', 'py', 'ny', 'pz', 'nz'].map((n) => `${n}.png`) })
```

In order to preload you do this:

```jsx
useEnvironment.preload({ preset: 'city' })
useEnvironment.preload({ files: 'model.hdr' })
useEnvironment.preload({ files: ['px', 'nx', 'py', 'ny', 'pz', 'nz'].map((n) => `${n}.png`) })
```

Keep in mind that preloading [gainmaps](https://github.com/MONOGRID/gainmap-js) is not possible, because their loader requires access to the renderer.

You can also clear your environment map from the cache:

```jsx
useEnvironment.clear({ preset: 'city' })
useEnvironment.clear({ files: 'model.hdr' })
useEnvironment.clear({ files: ['px', 'nx', 'py', 'ny', 'pz', 'nz'].map((n) => `${n}.png`) })
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| files | `string \| string[]` | `['/px.png', '/nx.png', '/py.png', '/ny.png', '/pz.png', '/nz.png']` | File or files to load |
| path | `string` | `''` | Base path of `files` |
| preset | `PresetsType` | — | Name of a preset; replaces `files` and `path` |
| extensions | `(loader: Loader) => void` | — | Configure the loader before loading |
| colorSpace | `ColorSpace` | `'srgb'` for six files, else `'srgb-linear'` | Color space of the texture |

It returns the texture. Preset names are listed on the [Environment](./environment.md) page.

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- Third-party CDN: presets are loaded from `https://raw.githack.com/pmndrs/drei-assets/456060a26bbeb8fdf79326f224b6d99b8bcce736/hdri/`. The official Environment page says that `preset` is not meant to be used in production environments and may fail as it relies on CDNs; use `files` you host.
- Corrected from the official docs: the published type has `encoding?: TextureEncoding`; the option is `colorSpace?: ColorSpace` — <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/useEnvironment.tsx>
- Corrected from the official docs: the text says the props are the same as on `<Environment />`; the hook takes only the five loading props above — <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/useEnvironment.tsx>
- The cache key is the loader and the file names, without `path`: the same `files` with another `path` return the texture loaded first (`useLoader` in `@react-three/fiber` 9.8.2).
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/useEnvironment.tsx>, <https://github.com/pmndrs/drei/blob/v10.7.9/src/helpers/environment-assets.ts>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/use-environment.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Environment](./environment.md)
- [useCubeTexture](../loaders/cube-texture-use-cube-texture.md)
