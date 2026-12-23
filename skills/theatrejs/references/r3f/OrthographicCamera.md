# OrthographicCamera

Pre-built editable orthographic camera component for Theatre.js + React Three Fiber. Implemented by `@theatre/r3f` itself (`@react-three/drei` is not a runtime or peer dependency).

## Signature / Usage

```tsx
import { OrthographicCamera } from '@theatre/r3f'

<OrthographicCamera
  theatreKey="OrthoCamera"
  makeDefault
  position={[0, 5, 10]}
/>
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `theatreKey` | `string` | **Required.** Unique identifier for the Theatre.js sheet object |
| `makeDefault` | `boolean` | Sets this camera as the active rendering camera |
| `position` | `[number, number, number]` | Initial camera position |
| `lookAt` | `[number, number, number] \| Vector3 \| MutableRefObject<Object3D \| null \| undefined>` | Target the camera tracks every frame |
| `manual` | `boolean` | Skips the camera update that runs on canvas size changes |

## Notes

- Must be inside a `<SheetProvider>`
- Unlike `PerspectiveCamera`, there is no `fov` prop; use `zoom` instead (standard Three.js camera prop)
- See `PerspectiveCamera` for the perspective equivalent
- `lookAt`: the API reference says it accepts any Three.js object or object ref; the type lists a position tuple, a `Vector3` or a ref.
- Source: https://www.theatrejs.com/docs/latest/api/r3f (fetched 2026-12-24), https://unpkg.com/@theatre/r3f@0.7.2/dist/drei/OrthographicCamera.d.ts and https://github.com/theatre-js/theatre/blob/0.7.1/packages/r3f/src/drei/OrthographicCamera.tsx

## Related

- [PerspectiveCamera.md](./PerspectiveCamera.md)
- [SheetProvider.md](./SheetProvider.md)
