---
source: https://drei.docs.pmnd.rs/misc/face-landmarker
---

# FaceLandmarker

A @mediapipe/tasks-vision [`FaceLandmarker`](https://developers.google.com/mediapipe/api/solutions/js/tasks-vision.facelandmarker) provider, as well as a `useFaceLandmarker` hook.

## Signature / Usage

```tsx
<FaceLandmarker>{/* ... */}</FaceLandmarker>
```

You can override defaults, like for example self-host tasks-vision's `wasm/` and `face_landmarker.task` model in you `public/` directory:

```sh
$ ln -s ../node_modules/@mediapipe/tasks-vision/wasm/ public/tasks-vision-wasm
$ curl https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task -o public/face_landmarker.task
```

Adapted (not in the official docs): `baseOptions` is copied too, so the shared `FaceLandmarkerDefaults` object is not modified.

```tsx
import { FaceLandmarkerDefaults } from '@react-three/drei'

const visionBasePath = new URL("/tasks-vision-wasm", import.meta.url).toString()
const modelAssetPath = new URL("/face_landmarker.task", import.meta.url).toString()

const faceLandmarkerOptions = {
  ...FaceLandmarkerDefaults.options,
  baseOptions: { ...FaceLandmarkerDefaults.options.baseOptions, modelAssetPath },
};

<FaceLandmarker basePath={visionBasePath} options={faceLandmarkerOptions}>
```

### instance

You can get the FaceLandmarker instance through `ref`:

```tsx
const faceLandmarkerRef = useRef<ComponentRef<typeof FaceLandmarker>>(null)

<FaceLandmarker ref={faceLandmarkerRef}>
  {/* ... */}
</FaceLandmarker>
```

or using `useFaceLandmarker()` from a descendant component:

```jsx
const faceLandmarker = useFaceLandmarker()
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| basePath | `string` | `https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.17/wasm` | Location of the wasm files |
| options | `FaceLandmarkerOptions` | `FaceLandmarkerDefaults.options` | Options of `FaceLandmarker.createFromOptions` |

The default options are `baseOptions` (`modelAssetPath` pointing to `face_landmarker.task` on `storage.googleapis.com`, `delegate: "GPU"`), `runningMode: "VIDEO"`, `outputFaceBlendshapes: true` and `outputFacialTransformationMatrixes: true`.

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- By default the wasm files are loaded from jsDelivr and the model from `storage.googleapis.com`.
- `options` replaces the default object as a whole.
- The last snippet of the override section elides its closing tag, as published.
- Web only: exported from `@react-three/drei`, not from `@react-three/drei/native`.
- The published override example copies only the first level of `FaceLandmarkerDefaults.options` and then assigns `baseOptions.modelAssetPath`, which changes the shared default object; the example copies `baseOptions` too.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/web/FaceLandmarker.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/face-landmarker.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [FaceControls](../controls/face-controls.md)
