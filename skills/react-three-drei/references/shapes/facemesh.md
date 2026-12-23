---
source: https://drei.docs.pmnd.rs/shapes/facemesh
---

# Facemesh

Renders an oriented [MediaPipe face mesh](https://developers.google.com/mediapipe/solutions/vision/face_landmarker/web_js#handle_and_display_results):

## Signature / Usage

Adapted (not in the official docs): an extra `},` line that is a syntax error is removed.

```jsx
const faceLandmarkerResult = {
    "faceLandmarks": [
      [
        { "x": 0.5760777592658997, "y": 0.8639070391654968, "z": -0.030997956171631813 },
        { "x": 0.572094738483429, "y": 0.7886289358139038, "z": -0.07189624011516571 },
        // ...
      ],
      // ...
    ],
    "faceBlendshapes": [
      // ...
    ],
    "facialTransformationMatrixes": [
      // ...
    ]
}
const points = faceLandmarkerResult.faceLandmarks[0]

<Facemesh points={points} />
```

Ref-api:

```tsx
const api = useRef<FacemeshApi>()

<Facemesh ref={api} points={points} />
```

You can for example get face mesh world direction:

Adapted (not in the official docs): the refs are read through `api.current`, because `api` is itself a ref.

```tsx
api.current.meshRef.current.localToWorld(new THREE.Vector3(0, 0, -1))
```

or get L/R iris direction:

Adapted (not in the official docs): the refs are read through `api.current`, because `api` is itself a ref.

```tsx
api.current.eyeRightRef.current.irisDirRef.current.localToWorld(new THREE.Vector3(0, 0, -1))
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| points | `MediaPipePoints` | a sample face | An array of 468+ keypoints as returned by google/mediapipe tasks-vision |
| face | `MediaPipeFaceMesh` | — | Deprecated: a face object as returned by tensorflow/tfjs-models face-landmarks-detection |
| width | `number` | — | Constant width of the mesh |
| height | `number` | — | Or constant height of the mesh |
| depth | `number` | `1` | Or constant depth of the mesh |
| verticalTri | `[number, number, number]` | `[159, 386, 152]` | A landmarks tri supposed to be vertical (see [keypoints](https://github.com/tensorflow/tfjs-models/tree/master/face-landmarks-detection#mediapipe-facemesh-keypoints)) |
| origin | `number \| THREE.Vector3` | bbox center | A landmark index (to get the position from) or a vec3 to be the origin of the mesh |
| facialTransformationMatrix | `object` | — | As returned by `FaceLandmarkerResult.facialTransformationMatrixes` |
| offset | `boolean` | — | Apply position offset extracted from `facialTransformationMatrix` |
| offsetScalar | `number` | `80` | Offset sensitivity factor, less is more sensible |
| faceBlendshapes | `object` | — | Face blendshapes, as returned by `FaceLandmarkerResult.faceBlendshapes` |
| eyes | `boolean` | `true` | Whether to enable eyes (`faceBlendshapes` is required) |
| eyesAsOrigin | `boolean` | `false` | Force `origin` to be the middle of the 2 eyes (`eyes` is required) |
| debug | `boolean` | `false` | Debug mode |

Other `group` props are passed through.

### FacemeshApi

| Name | Type | Description |
| --- | --- | --- |
| meshRef | `React.RefObject<THREE.Mesh>` | Face mesh |
| outerRef | `React.RefObject<THREE.Group>` | Group that carries the face orientation |
| eyeRightRef | `React.RefObject<FacemeshEyeApi>` | Right eye |
| eyeLeftRef | `React.RefObject<FacemeshEyeApi>` | Left eye |

## Notes

- Web only: exported from `@react-three/drei`, not from `@react-three/drei/native`.
- The published type comment gives `[159, 386, 200]` as the `verticalTri` default; v10.7.9 uses `[159, 386, 152]`.
- `depth` defaults to `1` and is applied after `width` and `height`, so pass `depth={0}` to size the mesh by `width` or `height`.
- With `eyes` enabled and no `faceBlendshapes`, only a console warning is emitted and the eyes are skipped.
- With React 19 types `useRef` needs an argument; the ref-api example is kept as published.
- The official first example has an extra `},` line that is a syntax error.
- `api` is a ref, so the official `api.meshRef` and `api.eyeRightRef` accesses need `api.current`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/web/Facemesh.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/shapes/facemesh.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [FaceLandmarker](../misc/face-landmarker.md)
- [FaceControls](../controls/face-controls.md)
