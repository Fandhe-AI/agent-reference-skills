---
source: https://drei.docs.pmnd.rs/loaders/use-sprite-loader
---

# useSpriteLoader

Loads texture and JSON files with multiple or single animations and parses them into appropriate format. These assets can be used by multiple SpriteAnimator components to save memory and loading times.

## Signature / Usage

```jsx
const { spriteObj } = useSpriteLoader(
  'multiasset.png',
  'multiasset.json',

  ['orange', 'Idle Blinking', '_Bat'],
  null
)

<SpriteAnimator
  position={[4.5, 0.5, 0.1]}
  autoPlay={true}
  loop={true}
  scale={5}
  frameName={'_Bat'}
  animationNames={['_Bat']}
  spriteDataset={spriteObj}
  alphaTest={0.01}
  asSprite={false}
/>

<SpriteAnimator
  position={[5.5, 0.5, 5.8]}
  autoPlay={true}
  loop={true}
  scale={5}
  frameName={'Idle Blinking'}
  animationNames={['Idle Blinking']}
  spriteDataset={spriteObj}
  alphaTest={0.01}
  asSprite={false}
/>
```

## Options / Props

Positional arguments, in order:

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| input | `string \| null` | required | The texture url to load the sprite frames from |
| json | `string \| null` | — | The JSON data describing the position of the frames within the texture |
| animationNames | `string[] \| null` | — | The animation names into which the frames will be divided |
| numberOfFrames | `number \| null` | — | The number of frames on a standalone (no JSON data) spritesheet |
| onLoad | `(texture: Texture, textureData?: SpriteData \| null) => void` | — | Called with the texture and parsed data, and once on mount before anything has loaded (see Notes) |
| canvasRenderingContext2DSettings | `CanvasRenderingContext2DSettings` | — | Canvas context options |

### Return value

| Name | Type | Description |
| --- | --- | --- |
| spriteObj | `{ spriteTexture, spriteData, aspect } \| null` | `null` until loading has finished |
| loadJsonAndTexture | `(textureUrl: string, jsonUrl?: string) => void` | Load another sprite sheet |

`spriteObj` holds `spriteTexture` (the three.js texture), `spriteData` (the sprite frames and meta information such as width and height) and `aspect` (a `Vector3` for the aspect ratio of the sprite sheet).

## Notes

- The published page shows the options as a `Props` object and names three return values. The hook actually takes positional arguments and returns `{ spriteObj, loadJsonAndTexture }`; the three values are inside `spriteObj`.
- The example shows the hook call followed by the JSX, not one component body.
- `useSpriteLoader.preload(url)` and `useSpriteLoader.clear(input)` are also available.
- `onLoad` runs in a layout effect that depends on the texture, the data and `onLoad` itself. It is therefore also called on mount with an empty `Texture` and `null`, and again whenever an inline function changes; check the arguments before using them.
- `input`, `json` and `animationNames` are read on the first render only; use `loadJsonAndTexture` to load another sheet.
- The hook loads with its own `THREE.TextureLoader`, not through `useLoader`, so `useSpriteLoader.preload` fills a cache that the hook does not read.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/useSpriteLoader.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/use-sprite-loader.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [SpriteAnimator](../misc/sprite-animator.md)
