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
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/web/WebcamVideoTexture.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/webcam-video-texture.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [VideoTexture](./video-texture-use-video-texture.md)
- [ScreenVideoTexture](./screen-video-texture.md)
