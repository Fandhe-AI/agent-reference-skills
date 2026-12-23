---
source: https://drei.docs.pmnd.rs/abstractions/positional-audio
---

# PositionalAudio

A wrapper around [THREE.PositionalAudio](https://threejs.org/docs/#api/en/audio/PositionalAudio). Add this to groups or meshes to tie them to a sound that plays when the camera comes near.

## Signature / Usage

```jsx
<PositionalAudio
  url="/sound.mp3"
  distance={1}
  loop
  {...props} // All THREE.PositionalAudio props are valid
/>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| url | `string` | required | Audio file URL |
| distance | `number` | `1` | Reference distance |
| loop | `boolean` | `true` | Loop playback |
| autoplay | `boolean` | — | Start playing once the buffer is set |

All `THREE.PositionalAudio` props are valid.

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/PositionalAudio.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/positional-audio.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
