# Prop Types

Typed descriptors for Sheet Object properties. Explicit types unlock specialised Studio editing widgets (sliders, colour pickers, dropdowns) and correct keyframe interpolation behaviour.

## Signature / Usage

```javascript
import { types } from '@theatre/core'

const obj = sheet.object('Torus Knot', {
  // Compound groups related scalar props
  rotation: types.compound({
    x: types.number(0, { range: [-2, 2] }),
    y: types.number(0, { range: [-2, 2] }),
    z: types.number(0, { range: [-2, 2] }),
  }),
  color: types.rgba({ r: 1, g: 0.5, b: 0.2, a: 1 }),
  label: types.string('Hello'),
  visible: types.boolean(true),
  blendMode: types.stringLiteral('normal', {
    normal: 'Normal',
    multiply: 'Multiply',
    screen: 'Screen',
  }),
})
```

## Options / Props

| Type | Initial value | Notable options | Studio widget |
|------|--------------|-----------------|---------------|
| `types.number(value, opts?)` | `number` | `range: [min, max]`, `nudgeMultiplier`, `nudgeFn`, `label` | Slider |
| `types.compound(props, opts?)` | object literal | `label` | Collapsible group |
| `types.boolean(value, opts?)` | `boolean` | `label`, `interpolate` | Toggle |
| `types.string(value, opts?)` | `string` | `label`, `interpolate` | Text input |
| `types.stringLiteral(value, valuesAndLabels, opts?)` | `string` | `as: 'menu' \| 'switch'`, `label`, `interpolate` | Dropdown / radio |
| `types.rgba(value?, opts?)` | `{ r, g, b, a }` | `label` | Colour picker |
| `types.image(value, opts?)` | asset id (`string \| undefined`) | `label`, `interpolate` | Asset picker |
| `types.file(value, opts?)` | asset id (`string \| undefined`) | `label`, `interpolate` | Asset picker |

## Notes

- Props without an explicit `types.*` wrapper are typed by inference from their initial value (number → `types.number`, boolean → `types.boolean`, etc.)
- `types.compound()` nests props into a collapsible group in the Details Panel; compound props can be sequenced all at once
- The Studio editor for `types.rgba()` accepts hex syntax (`#RGB`, `#RGBA`, `#RRGGBB`, `#RRGGBBAA`); the default value passed in code is an `{ r, g, b, a }` object
- `types.image()` and `types.file()` take the id of the default asset, but the prop value you read back is an asset handle (`{ type, id }`); call `project.getAssetUrl(handle)` to get a usable URL
- Source: https://unpkg.com/@theatre/core@0.7.2/dist/index.d.ts (fetched 2026-12-24) and https://www.theatrejs.com/docs/latest/manual/prop-types

## Related

- [Sheet Object](./sheet-object.md)
- [Sequence](./sequence.md)
