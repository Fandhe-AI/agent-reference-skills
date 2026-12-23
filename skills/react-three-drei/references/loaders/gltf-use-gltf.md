---
source: https://drei.docs.pmnd.rs/loaders/gltf-use-gltf
---

# Gltf / useGLTF

A convenience hook that uses [`useLoader`](https://r3f.docs.pmnd.rs/api/hooks#useloader) and [`GLTFLoader`](https://threejs.org/docs/#examples/en/loaders/GLTFLoader).

## Signature / Usage

### Basic

```jsx
const gltf = useGLTF(url)
```

You can also preload a model:

```jsx
useGLTF.preload(url)
```

### draco (decompression)

It defaults to CDN loaded draco binaries (`https://www.gstatic.com/draco/versioned/decoders/1.5.5/`) which are only loaded for compressed models.

But you can also use your own draco binaries by passing a path:

Adapted (not in the official docs): a trailing slash is added to the decoder path.

```jsx
useGLTF(url, '/draco-gltf/')
```

If you want to use your own draco decoder globally, you can pass it through:

```tsx
useGLTF.setDecoderPath(path)
```

If you are using the CDN loaded draco binaries, you can get a small speedup in loading time by prefetching them. You can accomplish this by adding two `<link>` tags to your `<head>` tag, as below. The version in those URLs must exactly match what [useGLTF](https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Gltf.tsx) uses for this to work. If you're using create-react-app, `public/index.html` file contains the `<head>` tag.

```html
<link
  rel="prefetch"
  crossorigin="anonymous"
  href="https://www.gstatic.com/draco/versioned/decoders/1.5.5/draco_wasm_wrapper.js"
/>
<link
  rel="prefetch"
  crossorigin="anonymous"
  href="https://www.gstatic.com/draco/versioned/decoders/1.5.5/draco_decoder.wasm"
/>
```

It is recommended that you check your browser's network tab to confirm that the correct URLs are being used, and that the files do get loaded from the prefetch cache on subsequent requests.

### `extendLoader`

If for example your model [`facecap.glb`](https://github.com/mrdoob/three.js/blob/master/examples/models/gltf/facecap.glb) needs KTX2 textures, you can `extendLoader`:

```tsx
import { KTX2Loader } from 'three-stdlib'
const ktx2Loader = new KTX2Loader()
ktx2Loader.setTranscoderPath('https://unpkg.com/three@0.168.0/examples/jsm/libs/basis/')

// ...

const { gl } = useThree()
useGLTF('facecap.glb', true, true, (loader) => {
  loader.setKTX2Loader(ktx2Loader.detectSupport(gl))
})
```

### `Gltf` component

A `Gltf` component is also provided. It takes the same props as `useGLTF` (except `src` which cannot be an array):

Adapted (not in the official docs): a trailing slash is added to the decoder path and the `...` is removed.

```tsx
<Gltf src={url} />
<Gltf src={url} useDraco='/draco-gltf/' />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| path | `string \| string[]` | required | `useGLTF`: model URL or URLs |
| src | `string` | required | `Gltf`: model URL |
| useDraco | `boolean \| string` | `true` | Use Draco; a string is the decoder path |
| useMeshopt | `boolean` | `true` | Third argument of `useGLTF`: use the meshopt decoder |
| useMeshOpt | `boolean` | `true` | `Gltf`: prop form of `useMeshopt` |
| extendLoader | `(loader: GLTFLoader) => void` | — | Configure the loader before loading |

`Gltf` also accepts the [Clone](../abstractions/clone.md) props except `object`.

### Return value

`useGLTF` returns `GLTF & ObjectMap`, or an array of them when `path` is an array. `GLTF` and `ObjectMap` are defined as follows:

```ts
export interface GLTF {
  animations: AnimationClip[]
  scene: Group
  scenes: Group[]
  cameras: Camera[]
  asset: {
    copyright?: string
    generator?: string
    version?: string
    minVersion?: string
    extensions?: any
    extras?: any
  }
  parser: GLTFParser
  userData: any
}
```

```ts
type ObjectMap = {
  nodes: {
    [name: string]: THREE.Object3D
  }
  materials: {
    [name: string]: THREE.Material
  }
}
```

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- The published text names `https://www.gstatic.com/draco/v1/decoders/` as the default. v10.7.9 uses `https://www.gstatic.com/draco/versioned/decoders/1.5.5/`, so by default the decoder is fetched from that external CDN.
- The Draco path examples are adapted: the decoder path is concatenated with the file name by `DRACOLoader` / `FileLoader`, so `/draco-gltf` without the slash would request a wrong URL.
- The published signature calls the third parameter `useMeshOpt`; in the hook it is `useMeshopt`, while the `Gltf` prop is `useMeshOpt`.
- `useGLTF.clear(path)` removes a cached entry.
- The `extendLoader` example loads the Basis transcoder from unpkg.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Gltf.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/gltf-use-gltf.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Clone](../abstractions/clone.md)
- [useAnimations](../abstractions/use-animations.md)
- [useKTX2](./ktx2-use-ktx2.md)
