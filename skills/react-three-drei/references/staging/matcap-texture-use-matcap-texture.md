---
source: https://drei.docs.pmnd.rs/staging/matcap-texture-use-matcap-texture
---

# MatcapTexture / useMatcapTexture

Loads matcap textures from this repository: <https://github.com/emmelleppi/matcaps>

(It is a fork of this repository: <https://github.com/nidorx/matcaps>)

**Note: `useMatcapTexture` hook is not meant to be used in production environments as it relies on third-party CDN.**

## Signature / Usage

```jsx
const [matcap, url] = useMatcapTexture(
 0, // index of the matcap texture https://github.com/emmelleppi/matcaps/blob/master/matcap-list.json
 1024 // size of the texture ( 64, 128, 256, 512, 1024 )
)

return (
 ...
 <meshMatcapMaterial matcap={matcap} />
 ...
)
```

You can also use the exact name of the matcap texture, like so:

```jsx
const [matcap] = useMatcapTexture('3E2335_D36A1B_8E4A2E_2842A5')
```

Use the `url` to download the texture when you are ready for production!

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| id | `number \| string` | `0` | Index in the matcap list, or the exact name |
| format | `number` | `1024` | Size of the texture (64, 128, 256, 512, 1024) |
| onLoad | `(texture: Texture \| Texture[]) => void` | — | Called when the texture has loaded |

The hook takes them as positional arguments, `MatcapTexture` as props.

### Return value

`[texture, url, numTot]`: the texture, its URL and the number of matcaps in the list. `MatcapTexture` passes the same array to its `children` function.

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- Third-party CDNs: the list is fetched from `https://cdn.jsdelivr.net/gh/pmndrs/drei-assets@master/matcaps.json`, which follows the `master` branch and can change, and the image from `https://rawcdn.githack.com/emmelleppi/matcaps/9b36ccaaf0a24881a39062d05566c9e92be4aa0d`. For production, download the image, serve it yourself and load it with `useTexture`.
- The `...` lines in the example are placeholders, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/MatcapTexture.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/matcap-texture-use-matcap-texture.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [useTexture](../loaders/texture-use-texture.md)
- [useNormalTexture](./normal-texture-use-normal-texture.md)
