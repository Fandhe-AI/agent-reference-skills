# Sheet Object

Represents everything that is animated in Theatre.js — a Three.js mesh, a DOM element, or a purely virtual entity. Each object holds typed props whose values are driven by the Sequence timeline.

## Signature / Usage

```javascript
import { types } from '@theatre/core'

// Create an object with typed props
const obj = sheet.object('Box', {
  position: { x: 0, y: 0, z: 0 },
  opacity: types.number(1, { range: [0, 1] }),
})

// Subscribe to value changes and apply them to your scene
obj.onValuesChange((values) => {
  mesh.position.set(values.position.x, values.position.y, values.position.z)
  mesh.material.opacity = values.opacity
})
```

## Notes

- Calling `sheet.object()` with an existing key returns the same instance; passing different props without `{ reconfigure: true }` throws an error in development builds
- **Namespacing**: use `/` in the key (e.g. `'Scene / Boxes / box-1'`) to organise objects into collapsible groups in the Studio Outline Panel
- **Reconfiguration** (v0.5.1+): pass `{ reconfigure: true }` as the third argument to add or remove props without a page reload. This works only in development builds; production builds ignore it and return the existing object with its old props
- **Detachment** (v0.5.1+): call `sheet.detachObject(key)` to remove the object while preserving its stored prop values; recreating with the same key restores them
- Props without an explicit `types.*` wrapper default to the type inferred from their initial value
- Source: https://www.theatrejs.com/docs/latest/api/core (fetched 2026-12-24) and https://unpkg.com/@theatre/core@0.7.2/dist/index.js

## Related

- [Sheet](./sheet.md)
- [Sequence](./sequence.md)
- [Prop Types](./prop-types.md)
