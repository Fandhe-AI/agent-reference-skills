---
source: https://drei.docs.pmnd.rs/misc/sprite-animator
---

# Sprite Animator

The SpriteAnimator component provided by drei is a powerful tool for animating sprites in a simple and efficient manner. It allows you to create sprite animations by cycling through a sequence of frames from a spritesheet image and JSON data.

- The SpriteAnimator component internally uses the useFrame hook from react-three-fiber (r3f) for efficient frame updates and rendering.
- The sprites (without a JSON file) should contain equal size frames
- Trimming of spritesheet frames is not yet supported
- Internally uses the `useSpriteLoader` or can use data from it directly (which is the recommended way of loading assets)

## Signature / Usage

Adapted (not in the official docs): a spritesheet without JSON is loaded with `useSpriteLoader` and passed as `spriteDataset` instead of `textureImageURL`.

```jsx
const { spriteObj } = useSpriteLoader('./alien.png', null, null, 16)

<SpriteAnimator
  position={[-3.5, -2.0, 2.5]}
  startFrame={0}
  meshProps={{ frustumCulled: false, scale: 2.5 }}
  autoPlay={true}
  loop={true}
  numberOfFrames={16}
  spriteDataset={spriteObj}
/>
```

Load sprite textures via `useSpriteLoader`

```jsx
const { spriteObj: statics } = useSpriteLoader('/statics.png', '/statics.json', ['heart', 'skull', 'sword'], null)

<SpriteAnimator
  position={[2, 2.8, 0.01]}
  fps={0}
  meshProps={{ frustumCulled: false, scale: 2.5 }}
  autoPlay={true}
  loop={true}
  flipX={false}
  startFrame={0}
  frameName={'sword'}
  spriteDataset={statics}
  asSprite={false}
  alphaTest={0.01}
/>
```

`ScrollControls` example

```jsx
;<ScrollControls damping={0.2} maxSpeed={0.5} pages={2}>
  <SpriteAnimator
    position={[0.0, -1.5, -1.5]}
    startFrame={0}
    onEnd={doSomethingOnEnd}
    onStart={doSomethingOnStart}
    autoPlay={true}
    textureImageURL={'sprite.png'}
    textureDataURL={'sprite.json'}
  >
    <FireScroll />
  </SpriteAnimator>
</ScrollControls>

function FireScroll() {
  const sprite = useSpriteAnimator()
  const scroll = useScroll()
  const ref = React.useRef()
  useFrame(() => {
    if (sprite && scroll) {
      sprite.current = scroll.offset
    }
  })

  return null
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| startFrame | `number` | `0` | Frame that a loop restarts from, and the frame shown when `fps` is 0 or negative; the first pass starts at frame 0 |
| endFrame | `number` | — | End frame |
| fps | `number` | `30` | Frames per second; 0 or negative makes the animation static |
| animationNames | `string[]` | — | Animation names in a JSON spritesheet |
| frameName | `string` | `''` | Frame identifier, one of `animationNames` |
| textureDataURL | `string` | — | URL of the texture JSON |
| textureImageURL | `string` | — | URL of the texture image; loaded here only together with `textureDataURL` |
| loop | `boolean` | `false` | Loop the animation |
| numberOfFrames | `number` | `1` | Frame count, required for a spritesheet without JSON |
| autoPlay | `boolean` | `true` | Start when assets are loaded |
| onStart / onEnd / onLoopEnd / onFrame | `(data) => void` | — | `data` is `{ currentFrameName, currentFrame }` |
| play | `boolean` | — | Deprecated in the types in favor of `pause={false}`; runs the animation when `autoPlay` is `false` |
| pause | `boolean` | `false` | Initial paused state; has no effect while `autoPlay` is `true` (see Notes) |
| flipX | `boolean` | `false` | Flip on the x axis |
| alphaTest | `number` | `0` | Alpha test value |
| asSprite | `boolean` | `false` | Render on a `Billboard` facing the camera |
| offset | `number` | — | Manual progress between 0 and 1 |
| playBackwards | `boolean` | `false` | Play from the end |
| resetOnEnd | `boolean` | `false` | Pause after the end so it can be restarted with `autoPlay` |
| instanceItems | `Vector3[]` | `[[0, 0, 0]]` | Positions of multiple instances; not used with `asSprite` |
| maxItems | `number` | `1` | Maximum number of instances |
| spriteDataset | `{ spriteTexture, spriteData, aspect } \| null` | — | Pre-parsed data, usually from `useSpriteLoader` |
| canvasRenderingContext2DSettings | `CanvasRenderingContext2DSettings` | — | Canvas context options |
| roundFramePosition | `boolean` | `false` | Round frame positions to avoid texture bleeding |
| meshProps | mesh / instance props | `{}` | Extra props for the mesh or instances |

Other `group` props are passed through. `useSpriteAnimator()` gives children the animator state.

## Notes

- The published first example passes only `textureImageURL`. The loading effect requires both `textureImageURL` and `textureDataURL`, so nothing would load.
- The published `spriteDataset` type has no `aspect` and is not nullable.
- The published page marks `SpriteAnimator` as DOM only ("Dom only" badge). In v10.7.9 it is nevertheless exported from `src/core`, which the `@react-three/drei/native` entry re-exports: <https://github.com/pmndrs/drei/blob/v10.7.9/src/native/index.ts>.
- `pause` is read on the first render only, and an effect clears it on mount when `autoPlay` is `true` (the default). Changing `pause` later has no effect. The animation runs only while `autoPlay` or `play` is `true`, so set both to `false` to stop it; `pause={false}` alone does not start it.
- `onStart` is called when the sprite data is applied and again each time the animation reaches its first frame, so it can fire twice at the start and once per loop. An inline `onStart` is also called after every re-render. `onFrame` is called on every rendered frame while the animation runs, not only when the sprite frame changes.
- An effect sets the current frame to 0 on mount, which is why `startFrame` does not affect the first pass.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/SpriteAnimator.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/sprite-animator.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [useSpriteLoader](../loaders/use-sprite-loader.md)
