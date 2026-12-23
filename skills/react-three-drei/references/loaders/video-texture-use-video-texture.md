---
source: https://drei.docs.pmnd.rs/loaders/video-texture-use-video-texture
---

# VideoTexture / useVideoTexture

A convenience hook that returns a `THREE.VideoTexture` and integrates loading into suspense.

By default it falls back until the `loadedmetadata` event. Then it starts playing the video, which, if the video is muted, is allowed in the browser without user interaction.

## Signature / Usage

```jsx
const texture = useVideoTexture("/video.mp4")
return (
  <mesh>
    <meshBasicMaterial map={texture} toneMapped={false} />
```

### MediaStream

It also accepts a [`MediaStream`](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream) from eg. [`.getDisplayMedia()`](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia) or [`.getUserMedia()`](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia):

```jsx
const [stream, setStream] = useState<MediaStream | null>(null)

return (
  <mesh onClick={async () => setStream(await navigator.mediaDevices.getDisplayMedia({ video: true }))}>
    <React.Suspense fallback={<meshBasicMaterial wireframe />}>
      <VideoMaterial src={stream} />
    </React.Suspense>
```

```jsx
function VideoMaterial({ src }) {
  const texture = useVideoTexture(src)

  return <meshBasicMaterial map={texture} toneMapped={false} />
}
```

It's important to wrap `VideoMaterial` into `React.Suspense` since `useVideoTexture(src)` here will be suspended until the user shares its screen.

### HLS

`useVideoTexture` supports `.m3u8` HLS manifest via [hls.js](https://github.com/video-dev/hls.js):

```jsx
const texture = useVideoTexture('https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8')
```

You can pass [`hls` config](https://github.com/video-dev/hls.js/blob/master/docs/API.md#fine-tuning):

```jsx
const texture = useVideoTexture('https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8', {
  hls: { abrEwmaFastLive: 1.0, abrEwmaSlowLive: 3.0, enableWorker: true },
})
```

### `requestVideoFrameCallback` (rVFC)

`useVideoTexture` supports [`requestVideoFrameCallback`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/requestVideoFrameCallback):

```jsx
useVideoTexture(src, {
  onVideoFrame: (now, metadata) => {}
})
```

### `<VideoTexture>` component

You can access the texture via children's render prop:

```jsx
<VideoTexture src="/video.mp4">
  {(texture) => <meshBasicMaterial map={texture} />}
```

or exposed via `ref`:

```jsx
const textureRef = useRef()
<VideoTexture ref={textureRef} src="/video.mp4" />
```

### Recipe: black video texture on iOS/Safari

As of 2025-05-24 (iOS 18.5), if you `start: false` the texture will be full black. To workaround this you could:

```tsx
const texture = useVideoTexture(src, { start: false });

async function warmup(texture: THREE.VideoTexture) {
  const video = texture.image as HTMLVideoElement;

  await video.play();
  setTimeout(() => {
    video.pause();
    video.currentTime = 0;
  }, 0);
}

useEffect(() => {
  warmup(texture).catch((err) => console.log("warmup failed", err));
}, [texture]);
```

This will force WebKit to send pixels to the GPU texture.

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| srcOrSrcObject | `string \| MediaStream` and other `srcObject` values | required | Hook argument; `src` prop of `VideoTexture` |
| unsuspend | `keyof HTMLVideoElementEventMap` | `'loadedmetadata'` | Event that unsuspends |
| start | `boolean` | `true` | Start the video once unsuspended |
| hls | `HlsConfig` | `{}` | Config passed to hls.js |
| crossOrigin | `string` | `'anonymous'` | Video element attribute |
| muted | `boolean` | `true` | Video element attribute |
| loop | `boolean` | `true` | Video element attribute |
| playsInline | `boolean` | `true` | Video element attribute |
| onVideoFrame | `VideoFrameRequestCallback` | — | Called for every video frame, in browsers that support `requestVideoFrameCallback` |
| children | `(texture: THREE.VideoTexture) => React.ReactNode` | — | `VideoTexture` component: render function |

Other `HTMLVideoElement` properties are assigned to the video element.

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- The published type marks `onVideoFrame` as required; in the implementation it is optional.
- HLS handling applies to string sources ending in `.m3u8`. The HLS examples point at an external test stream.
- Screen and camera streams require the user's permission.
- Some examples elide closing tags, as published.
- The video element is cached by its source alone. For a source that is already cached, only `start` and `onVideoFrame` are still read; changes to the other options have no effect, and `start={false}` does not pause a video that is playing.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/VideoTexture.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/video-texture-use-video-texture.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [ScreenVideoTexture](./screen-video-texture.md)
- [WebcamVideoTexture](./webcam-video-texture.md)
