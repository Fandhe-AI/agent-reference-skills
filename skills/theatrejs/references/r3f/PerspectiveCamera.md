# PerspectiveCamera

Pre-built editable perspective camera component for Theatre.js + React Three Fiber. Implemented by `@theatre/r3f` itself (`@react-three/drei` is not a runtime or peer dependency).

## Signature / Usage

```tsx
import { PerspectiveCamera } from '@theatre/r3f'

<PerspectiveCamera
  theatreKey="Camera"
  makeDefault
  position={[5, 5, -5]}
  fov={75}
/>
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `theatreKey` | `string` | **Required.** Unique identifier for the Theatre.js sheet object |
| `makeDefault` | `boolean` | Sets this camera as the active rendering camera |
| `position` | `[number, number, number]` | Initial camera position |
| `fov` | `number` | Field of view in degrees |
| `lookAt` | `[number, number, number] \| Vector3 \| MutableRefObject<Object3D \| null \| undefined>` | Target the camera tracks every frame |
| `manual` | `boolean` | Skips the camera update that runs on canvas size changes |

## Notes

- Must be inside a `<SheetProvider>`
- With a ref, `lookAt` tracks the `position` of the referenced object; the camera updates its target each frame
- An `OrthographicCamera` variant with the same props (except `fov`) is also available from `@theatre/r3f`
- `lookAt`: the API reference says it accepts any Three.js object or object ref; the type lists a position tuple, a `Vector3` or a ref.
- Source: https://www.theatrejs.com/docs/latest/api/r3f (fetched 2026-12-24), https://unpkg.com/@theatre/r3f@0.7.2/dist/drei/PerspectiveCamera.d.ts and https://github.com/theatre-js/theatre/blob/0.7.1/packages/r3f/src/drei/PerspectiveCamera.tsx

## Related

- [SheetProvider.md](./SheetProvider.md)
- [editable.md](./editable.md)
