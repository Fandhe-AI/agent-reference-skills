---
source: https://drei.docs.pmnd.rs/loaders/ktx2-use-ktx2
---

# Ktx2 / useKTX2

A convenience hook that uses `useLoader` and `KTX2Loader`

## Signature / Usage

Adapted (not in the official docs): the array argument is `[url1, url2]`; the published line passes the variables it declares.

```jsx
const texture = useKTX2(url)
const [texture1, texture2] = useKTX2([url1, url2])

return <meshStandardMaterial map={texture} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| input | `string \| string[] \| Record<string, string>` | required | URL, array of URLs or key: url object; the result has the same shape |
| basisPath | `string` | `https://cdn.jsdelivr.net/gh/pmndrs/drei-assets@master/basis/` | Path of the Basis transcoder |
| children | `(texture) => React.ReactNode` | — | `Ktx2`: render function receiving the result |

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- By default the Basis transcoder is fetched from the jsDelivr URL above.
- `useKTX2.preload(url, basisPath)` and `useKTX2.clear(input)` are also available.
- The published array example passes `[texture1, texture2]`, the variables that the same line declares, which throws a `ReferenceError`; the example passes `[url1, url2]`.
- `useKTX2.preload` does not call `detectSupport`, and `KTX2Loader.load` in `three-stdlib` 2.35.6 throws until it has been called. Preloading before anything has initialized the `KTX2Loader` instance shared by `useLoader` (for example at module level, before the first `useKTX2`) fails; the error stays cached under the same key, so a later `useKTX2` with that URL throws it too. Preload only after that loader has run `detectSupport`. Read from the sources, not run: <https://github.com/pmndrs/react-three-fiber/blob/v9.8.2/packages/fiber/src/core/hooks.tsx>.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Ktx2.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/ktx2-use-ktx2.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [useTexture](./texture-use-texture.md)
