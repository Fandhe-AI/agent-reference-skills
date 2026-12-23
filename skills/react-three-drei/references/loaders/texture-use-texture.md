---
source: https://drei.docs.pmnd.rs/loaders/texture-use-texture
---

# Texture / useTexture

A convenience hook that uses `useLoader` and `TextureLoader`

## Signature / Usage

Adapted (not in the official docs): the array argument is `[url1, url2]`; the published line passes the variables it declares.

```jsx
const texture = useTexture(url)
const [texture1, texture2] = useTexture([url1, url2])
```

You can also use key: url objects:

```jsx
const props = useTexture({
  metalnessMap: url1,
  map: url2,
})
return <meshStandardMaterial {...props} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| input | `string \| string[] \| Record<string, string>` | required | URL, array of URLs or key: url object; the result has the same shape |
| onLoad | `(texture) => void` | — | Called with the loaded result |
| children | `(texture) => React.ReactNode` | — | `Texture`: render function receiving the result |

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- Loaded textures are uploaded to the GPU right away when the renderer has `initTexture`.
- `useTexture.preload(url)` and `useTexture.clear(input)` are also available.
- The published array example passes `[texture1, texture2]`, the variables that the same line declares, which throws a `ReferenceError`; the example passes `[url1, url2]`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Texture.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/texture-use-texture.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [useKTX2](./ktx2-use-ktx2.md)
