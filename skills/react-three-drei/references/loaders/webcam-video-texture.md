---
source: https://drei.docs.pmnd.rs/loaders/webcam-video-texture
---

# WebcamVideoTexture

Create a video texture from [`getUserMedia`](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia)

## Signature / Usage

```jsx
<WebcamVideoTexture>
  {(texture) => <meshBasicMaterial map={texture} />}
```

or exposed via `ref`:

```jsx
const textureRef = useRef()
<WebcamVideoTexture ref={textureRef} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| constraints | `MediaStreamConstraints` | `{ audio: false, video: { facingMode: 'user' } }` | Passed to `getUserMedia` |

The other [VideoTexture](./video-texture-use-video-texture.md) props except `src` are accepted.

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- The browser asks the user for camera permission.
- The stream is requested once; changing `constraints` later does not request a new one. Its tracks are stopped on unmount.
- The first example elides its closing tag, as published.
- Web only: exported from `@react-three/drei`, not from `@react-three/drei/native`.
- Both `ScreenVideoTexture` and `WebcamVideoTexture` cache the stream with `suspend(fn, [])`, and `suspend-react` 0.1.3 treats empty key lists as the same entry. Using both together, or two instances with different `constraints`, therefore yields one shared stream (the one requested first).
- On unmount they call `clear([])`, which empties the whole `suspend-react` cache, not only the stream (entries of `useFont`, `useVideoTexture`, `useDetectGPU` and others in the same installed copy). Unmounting one instance also stops the tracks that another instance shares. Cache behavior read from <https://unpkg.com/suspend-react@0.1.3/index.js>.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/web/WebcamVideoTexture.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/webcam-video-texture.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [VideoTexture](./video-texture-use-video-texture.md)
- [ScreenVideoTexture](./screen-video-texture.md)
