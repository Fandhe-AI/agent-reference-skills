# studio.extend

Registers an extension to enhance Studio's UI and functionality.

## Signature / Usage

Declared as a member of `IStudio`; call it on the `studio` instance.

```ts
extend(
extension: IExtension, opts?: {
    __experimental_reconfigure?: boolean;
}): void;
```

Adapted (not in the official docs): combines the Buttons snippet of the Authoring extensions manual with import lines, a cleanup return and the `studio.extend()` call.

```ts
import studio from '@theatre/studio'
import type { IExtension, ToolsetConfig } from '@theatre/studio'

const extensionConfig: IExtension = {
  id: 'hello-world-extension',
  toolbars: {
    global(set, studio) {
      const toolsetConfig: ToolsetConfig = [{
          type: 'Icon',
          title: 'Example Button',
          svgSource: '👁',
          onClick: () => console.log('button clicked!')
      }]
      set(toolsetConfig)
      return () => console.log('toolbar removed!')
    },
  },
  panes: [],
}

studio.extend(extensionConfig)
```

## Options / Props

### IExtension object

| Name | Type | Description |
|------|------|-------------|
| `id` | `string` | Unique identifier for the extension |
| `toolbars` | `{ [name]: (set: (config: ToolsetConfig) => void, studio: IStudio) => () => void }` | Toolbar functions; each calls `set()` with the items and returns a cleanup function |
| `panes` | `PaneClassDefinition[]` | Pane class definitions with `class` and `mount` |

### Toolbar item — Button

| Name | Type | Description |
|------|------|-------------|
| `type` | `'Icon'` | Renders as an icon button |
| `title` | `string` | Tooltip text |
| `svgSource` | `string` | Icon content (emoji or SVG string) |
| `onClick` | `() => void` | Click handler |

### Toolbar item — Switch

| Name | Type | Description |
|------|------|-------------|
| `type` | `'Switch'` | Renders as a mutually exclusive option group |
| `value` | `string` | Currently selected option value |
| `options` | `array` | Items with `value`, `label`, and `svgSource` |
| `onChange` | `(value: string) => void` | Called when user changes selection; call `set()` again with the new `value` |

### Toolbar item — Flyout

| Name | Type | Description |
|------|------|-------------|
| `type` | `'Flyout'` | Renders as a flyout menu (v0.6.0+) |
| `label` | `string` | Label of the trigger button |
| `items` | `{ label: string; onClick?: () => void }[]` | Menu items |

### Pane definition

| Name | Type | Description |
|------|------|-------------|
| `class` | `string` | Unique pane class identifier (3 or more characters) |
| `mount` | `(opts: { paneId: string, node: HTMLElement }) => () => void` | Called when pane opens; returns a cleanup function |

### extend() options

| Name | Type | Description |
|------|------|-------------|
| `__experimental_reconfigure` | `boolean` | Enable hot-reloading of the extension (since v0.7.0) |

## Notes

- Call order relative to `studio.initialize()`: the Authoring extensions manual calls `studio.extend()` first, while the React Three Fiber getting-started guide calls `studio.initialize()` first. Both orders appear in official examples.
- Open a pane programmatically with `studio.createPane(paneClass)`
- Render a toolset inside a pane's `node` with `studio.ui.renderToolset(toolsetId, node)`
- To persist extension state across reloads, use `studio.getStudioProject().sheet(...).object(...)`
- Adapted: the usage example combines a manual snippet with import lines and a cleanup return.
- Source: https://unpkg.com/@theatre/studio@0.7.2/dist/index.d.ts (fetched 2026-12-24), https://www.theatrejs.com/docs/latest/manual/authoring-extensions, https://www.theatrejs.com/docs/latest/releases and https://github.com/theatre-js/theatre/blob/0.7.1/theatre/studio/src/Studio.ts

## Related

- [studio.initialize](./studio-initialize.md)
- [studio.createPane](./studio-create-pane.md)
- [Authoring Extensions](./authoring-extensions.md)
