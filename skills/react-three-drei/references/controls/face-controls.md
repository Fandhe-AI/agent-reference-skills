---
source: https://drei.docs.pmnd.rs/controls/face-controls
---

# FaceControls

The camera follows your (detected) face.

## Signature / Usage

Prerequisite: wrap into a [`FaceLandmarker`](../misc/face-landmarker.md) provider

```tsx
<FaceLandmarker>...</FaceLandmarker>
```

```tsx
<FaceControls />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| camera | `THREE.Camera` | state's `camera` | The camera to be controlled |
| videoTexture | `VideoTextureProps` | `{ start: true }` | VideoTexture or WebcamVideoTexture options |
| manualDetect | `boolean` | `false` | Disable the automatic face-detection => you should provide `faceLandmarkerResult` yourself in this case |
| faceLandmarkerResult | `FaceLandmarkerResult` | — | FaceLandmarker result |
| manualUpdate | `boolean` | `false` | Disable the rAF camera position/rotation update |
| makeDefault | `boolean` | — | Reference this FaceControls instance as state's `controls` |
| smoothTime | `number` | `0.25` | Approximate time to reach the target. A smaller value will reach the target faster. |
| offset | `boolean` | `true` | Apply position offset extracted from `facialTransformationMatrix` |
| offsetScalar | `number` | `80` | Offset sensitivity factor, less is more sensible |
| eyes | `boolean` | `false` | Enable eye-tracking |
| eyesAsOrigin | `boolean` | `true` | Force Facemesh's `origin` to be the middle of the 2 eyes |
| depth | `number` | `0.15` | Constant depth of the Facemesh |
| debug | `boolean` | `false` | Enable debug mode |
| facemesh | `FacemeshProps` | — | Facemesh options |

### FaceControlsApi

| Name | Type | Description |
| --- | --- | --- |
| computeTarget | `() => THREE.Object3D` | Compute the target for the camera |
| update | `(delta: number, target?: THREE.Object3D) => void` | Update camera's position/rotation to the `target` |
| facemeshApiRef | `RefObject<FacemeshApi>` | `<Facemesh>` ref api |

`FaceControlsApi` also extends `THREE.EventDispatcher`.

## Notes

- Web only: exported from `@react-three/drei`, not from `@react-three/drei/native`.
- The published type marks `videoTexture` as required; in v10.7.9 it is optional and defaults to `{ start: true }`.
- Automatic detection uses the webcam unless `videoTexture.src` is given.
- `<Facemesh>` is not covered by this skill yet.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/web/FaceControls.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/controls/face-controls.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

### Breaking changes in 9.120.0

`FaceControls` was [simplified](https://github.com/pmndrs/drei/pull/2242).

Following props were deleted:

- `autostart`: now use `videoTexture.start`
- `webcam`: instead of `webcam: false`, you can now `manualDetect`
- `webcamVideoTextureSrc`: now use `videoTexture.src` (or instantiate your own video-texture (`<VideoTexture>` or `<WebcamVideoTexture>`) outside)
- `onVideoFrame`: now use `videoTexture.onVideoFrame` (or instantiate your own video-texture (`<VideoTexture>` or `<WebcamVideoTexture>`) outside)

Following api methods/fields were deleted:

- `detect`: you can now `manualDetect` outside and pass `faceLandmarkerResult`
- `webcamApiRef`: if you need `videoTextureRef`, instantiate your own video-texture (`<VideoTexture>` or `<WebcamVideoTexture>`) outside
- `play`/`pause`: same, if you need the `video` object, instantiate your own video-texture (`<VideoTexture>` or `<WebcamVideoTexture>`) outside

## Related

- [FaceLandmarker](../misc/face-landmarker.md)
- [VideoTexture](../loaders/video-texture-use-video-texture.md)
- [WebcamVideoTexture](../loaders/webcam-video-texture.md)
