---
source: https://drei.docs.pmnd.rs/loaders/screen-video-texture
---

# ScreenVideoTexture

Create a video texture from [`getDisplayMedia`](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia)

## Signature / Usage

```jsx
<ScreenVideoTexture>
  {(texture) => <meshBasicMaterial map={texture} />}
```

or exposed via `ref`:

```jsx
const textureRef = useRef()
<ScreenVideoTexture ref={textureRef} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| options | `DisplayMediaStreamOptions` | `{ video: true }` | Passed to `getDisplayMedia` |

The other [VideoTexture](./video-texture-use-video-texture.md) props except `src` are accepted.

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- The browser asks the user for permission to capture the screen.
- The stream is requested once; changing `options` later does not request a new one. Its tracks are stopped on unmount.
- The first example elides its closing tag, as published.
- Web only: exported from `@react-three/drei`, not from `@react-three/drei/native`.
- Both `ScreenVideoTexture` and `WebcamVideoTexture` cache the stream with `suspend(fn, [])`, and `suspend-react` 0.1.3 treats empty key lists as the same entry. Using both together, or two instances with different `options`, therefore yields one shared stream (the one requested first).
- On unmount they call `clear([])`, which empties the whole `suspend-react` cache, not only the stream (entries of `useFont`, `useVideoTexture`, `useDetectGPU` and others in the same installed copy). Unmounting one instance also stops the tracks that another instance shares. Cache behavior read from <https://unpkg.com/suspend-react@0.1.3/index.js>.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/web/ScreenVideoTexture.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/screen-video-texture.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [VideoTexture](./video-texture-use-video-texture.md)
- [WebcamVideoTexture](./webcam-video-texture.md)
