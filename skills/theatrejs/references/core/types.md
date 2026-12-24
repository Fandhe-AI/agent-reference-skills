# types

Prop type constructors for `@theatre/core`. Used when defining typed props on a Sheet Object via `sheet.object()`.

## Signature / Usage

```ts
import { types } from '@theatre/core'

const obj = sheet.object('Box', {
  position: types.compound({
    x: types.number(0, { range: [-10, 10] }),
    y: types.number(0, { range: [-10, 10] }),
  }),
  color: types.rgba({ r: 1, g: 0, b: 0, a: 1 }),
  label: types.string('Hello'),
  visible: types.boolean(true),
  blendMode: types.stringLiteral('normal', {
    normal: 'Normal',
    multiply: 'Multiply',
  }),
})
```

## Options / Props

### `types.number(default, opts?)`

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `default` | `number` | — | Initial value |
| `opts.range` | `[number, number]` | none | The range allowed in the UI (just a visual guide, not a validation rule) |
| `opts.nudgeMultiplier` | `number` | — | Factor influencing the mouse-sensitivity when scrubbing the input |
| `opts.nudgeFn` | `NumberNudgeFn` | — | Custom nudging function |
| `opts.label` | `string` | — | Display label in Studio |

### `types.compound(props, opts?)`

Groups multiple props into a nested object.

| Name | Type | Description |
| --- | --- | --- |
| `props` | `UnknownShorthandCompoundProps` | Child prop definitions |
| `opts.label` | `string` | Display label in Studio |

### `types.rgba(default?, opts?)`

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `default` | `{ r, g, b, a }` | `{ r:0, g:0, b:0, a:1 }` | Initial color; all channels are 0–1 normalized |
| `opts.label` | `string` | — | Display label in Studio |

The default is an object only. Hex syntax (`#RGB`, `#RGBA`, `#RRGGBB`, `#RRGGBBAA`) applies to the color input in the Studio UI.

### `types.boolean(default, opts?)`

| Name | Type | Description |
| --- | --- | --- |
| `default` | `boolean` | Initial value |
| `opts.label` | `string` | Display label in Studio |
| `opts.interpolate` | `Interpolator<boolean>` | Custom interpolator between keyframes |

### `types.string(default, opts?)`

| Name | Type | Description |
| --- | --- | --- |
| `default` | `string` | Initial value |
| `opts.label` | `string` | Display label in Studio |
| `opts.interpolate` | `Interpolator<string>` | Custom interpolator between keyframes |

### `types.stringLiteral(default, choices, opts?)`

Renders as a radio group or dropdown in Studio.

| Name | Type | Description |
| --- | --- | --- |
| `default` | `string` | Initial choice key |
| `choices` | `Record<string, string>` | Map of value → display label |
| `opts.as` | `'menu' \| 'switch'` | UI style (default: `'menu'`) |
| `opts.label` | `string` | Display label in Studio |
| `opts.interpolate` | `Interpolator` | Custom interpolator between keyframes |

### `types.image(default, opts?)` (v0.6.0+)

Asset handle prop for images. `default` is the id of the default asset (`''` or `undefined` for none). `opts`: `label`, `interpolate`.

### `types.file(default, opts?)` (v0.7.0+)

Asset handle prop for arbitrary files. `default` is the id of the default asset (`''` or `undefined` for none). `opts`: `label`, `interpolate`.

## Notes

- Plain object literals in `sheet.object()` config are automatically treated as `types.compound`; explicit `types.compound` is needed only when passing `opts`
- `types.rgba` channels are normalized 0–1, not 0–255
- Asset prop values (`image`, `file`) are handle objects `{ type: 'image' | 'file', id }`, not strings; use `project.getAssetUrl(handle)` to resolve to a URL
- Source: https://unpkg.com/@theatre/core@0.7.2/dist/index.d.ts (fetched 2026-12-24), https://www.theatrejs.com/docs/latest/api/core and https://www.theatrejs.com/docs/latest/manual/prop-types

## Related

- [Object](./object.md)
- [Project](./project.md)
