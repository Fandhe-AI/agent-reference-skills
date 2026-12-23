# editable (e)

Creates animatable versions of React Three Fiber elements, binding them to Theatre.js for keyframe animation. Typically imported as `e` for brevity.

## Signature / Usage

```tsx
import { editable as e } from '@theatre/r3f'

// As a JSX tag — built-in r3f element types
<e.mesh theatreKey="Cube">
  <boxGeometry args={[1, 1, 1]} />
  <meshStandardMaterial color="orange" />
</e.mesh>

<e.pointLight theatreKey="Key light" position={[10, 10, 10]} />
<e.group theatreKey="Group" />
```

```tsx
// As a function — wraps a custom component
import { editable } from '@theatre/r3f'
import { PerspectiveCamera } from '@react-three/drei'

const EditableCamera = editable(PerspectiveCamera, 'perspectiveCamera')
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `theatreKey` | `string` | **Required.** Unique identifier for the backing Theatre.js sheet object |
| `visible` | `boolean \| 'editor'` | Visibility control; `'editor'` shows only in the snapshot editor |
| `additionalProps` | `object` | Extra Theatre.js properties beyond standard r3f props |
| `objRef` | `ref` | Ref that receives the backing `ISheetObject` instance |
| `editableType` | `keyof JSX.IntrinsicElements` | Element type to assume for `editable.primitive` |

## Notes

- `theatreKey` must be unique within its enclosing `SheetProvider`
- `editable` as a function takes `(Component, editableType)` — `editableType` is one of the supported types: `group`, `mesh`, `points`, `line`, `lineLoop`, `lineSegments`, `perspectiveCamera`, `orthographicCamera`, `spotLight`, `pointLight`, `directionalLight`, `hemisphereLight`, `ambientLight`, `fog`
- The same names are available as `editable.<type>` elements, plus `editable.primitive`
- `additionalProps` values are observable on the `ISheetObject` accessed via `objRef`
- All `editable` elements must be inside a `<SheetProvider>`
- Source: https://unpkg.com/@theatre/r3f@0.7.2/dist/main/editable.d.ts (fetched 2026-12-24) and https://www.theatrejs.com/docs/latest/api/r3f

## Related

- [SheetProvider.md](./SheetProvider.md)
- [PerspectiveCamera.md](./PerspectiveCamera.md)
