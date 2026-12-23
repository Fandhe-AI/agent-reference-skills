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
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Ktx2.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/ktx2-use-ktx2.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [useTexture](./texture-use-texture.md)
