# Authoring Extensions

Guide to building custom Theatre.js Studio extensions that add toolbar buttons, custom panes, and programmatic scene control.

Extensions are plain JavaScript objects registered via `studio.extend()`. They can:

- Add buttons and switches to the Global Toolbar
- Open custom draggable/resizable pane windows
- Listen to and modify the current selection
- Persist configuration using the Studio project

A toolbar function does not return the items. It passes them to `set()` and returns a cleanup function.

## Signature / Usage

### Toolbar and Pane

Adapted (not in the official docs): the import lines and the final `studio.extend()` / `studio.initialize()` calls are added to the manual example.

```ts
import studio from '@theatre/studio'
import type { IExtension, ToolsetConfig } from '@theatre/studio'

const extensionConfig: IExtension = {
  id: 'hello-world-extension',
  toolbars: {
    exampleToolbar(set, studio) {
      const toolsetConfig: ToolsetConfig = [
        {
          type: 'Icon',
          title: 'Example Button',
          svgSource: '🍕',
          onClick: () => {},
        },
      ]
      set(toolsetConfig)
      return () => console.log('toolbar removed!')
    },
  },
  panes: [
    {
      class: 'example',
      mount({ paneId, node }) {
        studio.ui.renderToolset('exampleToolbar', node)
        return () => console.log('pane closed!')
      },
    },
  ],
}

studio.extend(extensionConfig)
studio.initialize()
```

```ts
studio.createPane('example')
```

A toolbar under the key `global` is shown in the Global Toolbar.

### Switch Toolbar Item

Adapted (not in the official docs): the manual `global()` function is wrapped in a `studio.extend()` call with an import of `studio`.

```ts
import studio from '@theatre/studio'
import type {ToolsetConfig} from '@theatre/studio'

const getToolsetConfig = (
  switchValue: string,
  switchOnChange: (value: string) => void,
): ToolsetConfig => [
  {
    type: 'Switch',
    value: switchValue,
    onChange: switchOnChange,
    options: [
      {
        value: 'no',
        label: 'say no',
        svgSource: '👎',
      },
      {
        value: 'yes',
        label: 'say yes',
        svgSource: '👍',
      },
    ],
  },
]

studio.extend({
  id: 'mode-switcher',
  toolbars: {
    global(set, studio) {
      const setSwitchConfig =
        (value: string) => set(getToolsetConfig(value, setSwitchConfig))
      setSwitchConfig('no')
      return () => console.log('toolbar removed!')
    },
  },
  panes: [],
})
```

### Reacting to Selection

Adapted (not in the official docs): composed from the 0.7.2 type declarations; `updateMyEditor` stands for your own function.

```ts
studio.onSelectionChange((selection) => {
  const obj = selection.find((item) => 'props' in item)
  if (obj) updateMyEditor(obj)
})
```

### Persisting Extension State

Adapted (not in the official docs): composed from the 0.7.2 type declarations; `applyTheme` stands for your own function.

```ts
import { types } from '@theatre/core'

const configObj = studio.getStudioProject()
  .sheet('my-extension')
  .object('config', {
    theme: types.stringLiteral('light', { light: 'Light', dark: 'Dark' }),
  })

configObj.onValuesChange(({ theme }) => applyTheme(theme))
```

### Hot Reloading (v0.7.0+)

```ts
studio.extend(extension, { __experimental_reconfigure: true })
```

## Notes

- Call order relative to `studio.initialize()`: the Authoring extensions manual calls `studio.extend()` first, while the React Three Fiber getting-started guide calls `studio.initialize()` first. Both orders appear in official examples.
- Extension `id` must be globally unique
- Render a registered toolbar inside a pane's DOM node: `studio.ui.renderToolset(toolsetId, node)`
- The `mount` function's return value (cleanup) is called when the pane is closed
- The Hello World snippet of the manual omits `onClick` and the cleanup return that the `IExtension` type requires, so it is not reproduced here
- Adapted: import lines and `studio.extend()` wrappers are added to the manual examples. The selection and state examples are not in the manual; they are composed from the type declarations.
- Source: https://www.theatrejs.com/docs/latest/manual/authoring-extensions (fetched 2026-12-24), https://www.theatrejs.com/docs/latest/getting-started/with-react-three-fiber and https://unpkg.com/@theatre/studio@0.7.2/dist/index.d.ts

## Related

- [studio.extend](./studio-extend.md)
- [studio.createPane](./studio-create-pane.md)
- [studio.selection](./studio-selection.md)
- [studio.getStudioProject](./studio-get-studio-project.md)
