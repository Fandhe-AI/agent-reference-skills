---
source: https://drei.docs.pmnd.rs/staging/environment
---

# Environment

Sets up a global cubemap, which affects the default `scene.environment`, and optionally `scene.background`, unless a custom scene has been passed. A selection of [presets](https://github.com/pmndrs/drei/blob/v10.7.9/src/helpers/environment-assets.ts) from [HDRI Haven](https://hdrihaven.com/) are available for convenience.

## Signature / Usage

Adapted (not in the official docs): the `encoding` prop is replaced with `colorSpace`.

```jsx
<Environment
  background={false} // can be true, false or "only" (which only sets the background) (default: false)
  backgroundBlurriness={0} // optional blur factor between 0 and 1 (default: 0, only works with three 0.146 and up)
  backgroundIntensity={1} // optional intensity factor (default: 1, only works with three 0.163 and up)
  backgroundRotation={[0, Math.PI / 2, 0]} // optional rotation (default: 0, only works with three 0.163 and up)
  environmentIntensity={1} // optional intensity factor (default: 1, only works with three 0.163 and up)
  environmentRotation={[0, Math.PI / 2, 0]} // optional rotation (default: 0, only works with three 0.163 and up)
  files={['px.png', 'nx.png', 'py.png', 'ny.png', 'pz.png', 'nz.png']}
  path="/"
  preset={null}
  scene={undefined} // adds the ability to pass a custom THREE.Scene, can also be a ref
  colorSpace={undefined} // adds the ability to pass a custom THREE.ColorSpace (default: 'srgb' for an array of six files and 'srgb-linear' for a single texture)
/>
```

### Presets

The simplest way to use it is to provide a preset (linking towards common HDRI Haven assets hosted on github). **Note: `preset` property is not meant to be used in production environments and may fail as it relies on CDNs.**

Current presets are

- apartment: 'lebombo_1k.hdr'
- city: 'potsdamer_platz_1k.hdr'
- dawn: 'kiara_1_dawn_1k.hdr'
- forest: 'forest_slope_1k.hdr'
- lobby: 'st_fagans_interior_1k.hdr'
- night: 'dikhololo_night_1k.hdr'
- park: 'rooitou_park_1k.hdr'
- studio: 'studio_small_03_1k.hdr'
- sunset: 'venice_sunset_1k.hdr'
- warehouse: 'empty_warehouse_01_1k.hdr'

```jsx
<Environment preset="city" />
```

### Files

Otherwise use the files property. It will use RGBELoader for `*.hdr`, EXRLoader for `*.exr`, HDRJPGLoader for [gainmap](https://github.com/MONOGRID/gainmap-js) `*.jpg`, GainMapLoader for gainmap `*.webp`, CubeTextureLoader for an array of images. Of all these, gainmap has the smallest footprint.

```jsx
<Environment files="file.hdr" />
<Environment files="file.exr" />
<Environment files="file.jpg" />
<Environment files={['file.webp', 'file-gainmap.webp', 'file.json']} />
<Environment files={['px.png', 'nx.png', 'py.png', 'ny.png', 'pz.png', 'nz.png']} />
```

You can also use [@pmndrs/assets](https://github.com/pmndrs/assets) to easily self host common assets. Always use dynamic imports to avoid making this part of your main bundle.

```jsx
import { suspend } from 'suspend-react'
const city = import('@pmndrs/assets/hdri/city.exr').then((module) => module.default)

<Environment files={suspend(city)} />
```

If you already have a cube texture you can pass it directly:

```jsx
<CubeCamera>{(texture) => <Environment map={texture} />}</CubeCamera>
```

### Custom environment

If you provide children you can even render a custom environment. It will render the contents into an off-buffer and film a single frame with a cube camera (whose props you can configure: near=0.1, far=1000, resolution=256).

```jsx
<Environment background near={1} far={1000} resolution={256}>
  <mesh scale={100}>
    <sphereGeometry args={[1, 64, 64]} />
    <meshBasicMaterial map={texture} side={THREE.BackSide} />
  </mesh>
</Environment>
```

You can even mix a generic HDRI environment into a custom one with either the `preset` or the `files` prop.

Adapted (not in the official docs): the closing lines are added.

```jsx
return (
  <Environment background near={1} far={1000} resolution={256} preset="warehouse">
    <mesh />
  </Environment>
)
```

Declarative environment content can also animate with the `frames` prop, the envmap can be live. Give it a low resolution and this will happen at little cost

Adapted (not in the official docs): the closing lines are added.

```jsx
return (
  <Environment frames={Infinity} resolution={256}>
    <Float>
      <mesh />
    </Float>
  </Environment>
)
```

### Ground projection

Environment can also be ground projected, that is, put your model on the "ground" within the environment map.

```jsx
<Environment ground />
```

You can provide optional options to configure this projection.

Adapted (not in the official docs): the comment on `radius` gives the default of v10.7.9.

```jsx
<Environment
  ground={{
    height: 15, // Height of the camera that was used to create the env map (Default: 15)
    radius: 60, // Radius of the world. (Default 100)
    scale: 1000, // Scale of the backside projected sphere that holds the env texture (Default: 1000)
  }}
/>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| background | `boolean \| 'only'` | `false` | Also set `scene.background`; `'only'` sets only the background |
| backgroundBlurriness | `number` | `0` | Blur factor between 0 and 1 (three 0.146 and up) |
| blur | `number` | — | Deprecated, use `backgroundBlurriness` |
| backgroundIntensity | `number` | `1` | Intensity factor (three 0.163 and up) |
| backgroundRotation | `Euler` | `[0, 0, 0]` | Rotation (three 0.163 and up) |
| environmentIntensity | `number` | `1` | Intensity factor (three 0.163 and up) |
| environmentRotation | `Euler` | `[0, 0, 0]` | Rotation (three 0.163 and up) |
| files | `string \| string[]` | `['/px.png', '/nx.png', '/py.png', '/ny.png', '/pz.png', '/nz.png']` | File or files to load |
| path | `string` | `''` | Base path of `files` |
| preset | `PresetsType` | — | Name of a preset; replaces `files` and `path` |
| scene | `Scene \| React.RefObject<Scene>` | the default scene | Scene that receives the map |
| colorSpace | `ColorSpace` | `'srgb'` for six files, else `'srgb-linear'` | Color space of the loaded texture |
| extensions | `(loader: Loader) => void` | — | Configure the loader before loading |
| map | `Texture` | — | Use an existing texture |
| children | `React.ReactNode` | — | Contents of a custom environment |
| frames | `number` | `1` | With `children`: how often the contents are filmed, `Infinity` for every frame |
| near | `number` | `0.1` | With `children`: cube camera near plane |
| far | `number` | `1000` | With `children`: cube camera far plane |
| resolution | `number` | `256` | With `children`: cube map resolution |
| ground | `boolean \| { radius?: number; height?: number; scale?: number }` | — | Ground projection |

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- Third-party CDN: presets are loaded from `https://raw.githack.com/pmndrs/drei-assets/456060a26bbeb8fdf79326f224b6d99b8bcce736/hdri/`. For production, host the files yourself and use `files`, or bundle them with `@pmndrs/assets` as shown above.
- Corrected from the official docs: `encoding` does not exist in v10.7.9 and is ignored; the prop is `colorSpace` — <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/useEnvironment.tsx>
- Corrected from the official docs: the text gives `near=1` as the default; it is `0.1` — <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Environment.tsx>
- Corrected from the official docs: the comment gives `60` as the default of `ground.radius`; `Environment` passes `undefined` and the `GroundProjectedEnv` class of three-stdlib then uses `100` (`height` `15` and `scale` `1000` are as published) — <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Environment.tsx> and `objects/GroundProjectedEnv.js` in <https://registry.npmjs.org/three-stdlib/-/three-stdlib-2.36.1.tgz>
- `children` are ignored when `map` or `ground` is set, and `ground` uses `map` as its texture if both are set.
- Without `files` or `preset`, including in `<Environment ground />`, the six default files are requested from the root of your site; pass `files` or `preset` if you do not have them. With `ground` they are requested even if `map` is given.
- `colorSpace` has no effect on the `files` or `preset` mixed into a custom environment.
- With `children`, the frame counter is a local variable that starts again whenever the component re-renders, and `frames={1}` films again when `children` change. A finite `frames` above 1 films `frames - 1` times.
- Adapted: the published examples that start with `return (` stop before their closing lines. `suspend` comes from the separate `suspend-react` package.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Environment.tsx>, <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/useEnvironment.tsx>, <https://github.com/pmndrs/drei/blob/v10.7.9/src/helpers/environment-assets.ts>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/environment.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [useEnvironment](./use-environment.md)
- [Lightformer](./lightformer.md)
- [Stage](./stage.md)
- [CubeCamera](../cameras/cube-camera.md)
- [Float](./float.md)
