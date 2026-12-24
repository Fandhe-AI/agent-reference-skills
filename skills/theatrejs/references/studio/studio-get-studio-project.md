# studio.getStudioProject

Returns the internal Theatre.js `IProject` that Studio uses for its own sheets and objects. Extensions use this to persist configuration data across reloads.

## Signature / Usage

```ts
studio.getStudioProject(): IProject
```

```ts
import studio from '@theatre/studio'
import { types } from '@theatre/core'

const studioProject = studio.getStudioProject()

const configObj = studioProject
  .sheet('my-extension')
  .object('config', {
    mode: types.stringLiteral('default', { default: 'Default', advanced: 'Advanced' }),
  })

// React to config changes
configObj.onValuesChange((values) => {
  applyMode(values.mode)
})
```

## Notes

- Returns the Theatre.js project that contains the studio's sheets and objects. It is useful for sheets/objects that are present only when Studio is present
- Sheet objects created by an extension persist its data across reloads
- Combine with `studio.onSelectionChange` to build custom inspector panes that update when the user selects different objects
- Source: https://www.theatrejs.com/docs/latest/api/studio (fetched 2026-12-24) and https://www.theatrejs.com/docs/latest/manual/authoring-extensions

## Related

- [studio.extend](./studio-extend.md)
- [Authoring Extensions](./authoring-extensions.md)
