# StereoCamera

A dual-camera setup that uses two `PerspectiveCamera` instances for stereoscopic rendering effects such as anaglyph 3D or parallax barrier displays.

## Signature / Usage

```js
const stereoCamera = new THREE.StereoCamera();
stereoCamera.eyeSep = 0.064;
stereoCamera.update(camera); // camera is a PerspectiveCamera
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `aspect` | `number` | `1` | Aspect ratio |
| `eyeSep` | `number` | `0.064` | Eye separation distance (in world units) between left and right cameras |
| `cameraL` | `PerspectiveCamera` | — | Left eye camera; layer 1 enabled in addition to the default layer 0 |
| `cameraR` | `PerspectiveCamera` | — | Right eye camera; layer 2 enabled in addition to the default layer 0 |
| `type` | `string` (readonly) | — | Object type identifier |

## Methods

### `update(camera: PerspectiveCamera)`

Updates the left and right sub-cameras based on the given `PerspectiveCamera`.

## Notes

- Objects only on **layer 1** are rendered by the left camera only; objects only on **layer 2** by the right camera only.
- `eyeSep` affects the perceived depth of the stereoscopic effect.
- Source: https://threejs.org/docs/pages/StereoCamera.html (three.js r188, `src/cameras/StereoCamera.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [Camera](./Camera.md)
- [PerspectiveCamera](./PerspectiveCamera.md)
