# studio.createPane

Opens a new pane window from an extension-registered pane class.

## Signature / Usage

Declared as a member of `IStudio`; call it on the `studio` instance.

```ts
createPane<PaneClass extends string>(paneClass: PaneClass): PaneInstance<PaneClass>;
```

```ts
import studio from '@theatre/studio'

// Open a pane whose class was registered via studio.extend()
studio.createPane('my-pane')
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `paneClass` | `string` | The `class` identifier defined in the extension's `panes` array |

Returns `PaneInstance<PaneClass>`: `{ extensionId, instanceId, definition }`.

## Notes

- The pane class must be registered via `studio.extend()` before calling `createPane()`; an unregistered class throws an error
- Each call opens a new independent pane instance
- The pane's `mount` callback receives `{ paneId, node }` — use `node` to insert custom HTML, and return a cleanup function to run when the pane closes
- Render extension toolbars inside the pane with `studio.ui.renderToolset(toolbarName, node)`
- Source: https://unpkg.com/@theatre/studio@0.7.2/dist/index.d.ts (fetched 2026-12-24) and https://unpkg.com/@theatre/studio@0.7.2/dist/index.js

## Related

- [studio.extend](./studio-extend.md)
- [Studio UI](./studio-ui.md)
- [Authoring Extensions](./authoring-extensions.md)
