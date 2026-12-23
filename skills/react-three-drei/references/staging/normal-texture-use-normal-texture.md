---
source: https://drei.docs.pmnd.rs/staging/normal-texture-use-normal-texture
---

# NormalTexture / useNormalTexture

Loads normal textures from this repository: <https://github.com/emmelleppi/normal-maps>

**Note: `useNormalTexture` hook is not meant to be used in production environments as it relies on third-party CDN.**

## Signature / Usage

```jsx
const [normalMap, url] = useNormalTexture(
  1, // index of the normal texture - https://github.com/emmelleppi/normal-maps/blob/master/normals.json
  // second argument is texture attributes
  {
    offset: [0, 0],
    repeat: [normRepeat, normRepeat],
    anisotropy: 8
  }
)

return (
  ...
  <meshStandardMaterial normalMap={normalMap} />
  ...
)
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| id | `number` | `0` | Index of the normal texture |
| settings.repeat | `number[]` | `[1, 1]` | Texture repeat |
| settings.anisotropy | `number` | `1` | Texture anisotropy |
| settings.offset | `number[]` | `[0, 0]` | Texture offset |
| onLoad | `(texture: Texture \| Texture[]) => void` | — | Called when the texture has loaded |

The hook takes `(id, settings, onLoad)`; `NormalTexture` takes `id`, `onLoad`, `repeat`, `anisotropy` and `offset` as props.

### Return value

`[texture, url, numTot]`: the texture, its URL and the number of normal maps in the list. `NormalTexture` passes the same array to its `children` function.

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- Third-party CDNs: the list is fetched from `https://cdn.jsdelivr.net/gh/pmndrs/drei-assets@master/normals/normals.json`, which follows the `master` branch and can change, and the image from `https://rawcdn.githack.com/pmndrs/drei-assets/7a3104997e1576f83472829815b00880d88b32fb`. For production, download the image, serve it yourself and load it with `useTexture`.
- Corrected from the official docs: v10.7.9 loads both the list and the images from the `pmndrs/drei-assets` repository, not from `emmelleppi/normal-maps`; look up indexes in the list above — <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/NormalTexture.tsx>
- `normRepeat` is a variable of your own, and the `...` lines are placeholders, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/NormalTexture.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/normal-texture-use-normal-texture.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [useTexture](../loaders/texture-use-texture.md)
- [useMatcapTexture](./matcap-texture-use-matcap-texture.md)
