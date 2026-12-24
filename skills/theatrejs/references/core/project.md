# Project

The top-level container for animations and tweaks. Created via `getProject()`.

## Signature / Usage

```ts
import { getProject } from '@theatre/core'

const project = getProject('My Project', { state })

// Wait for project to load before playing animations
await project.ready

// Create a sheet
const sheet = project.sheet('Scene')
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `project.ready` | `Promise<void>` | Resolves when the project finishes loading its state |
| `project.isReady` | `boolean` | `true` once state is loaded |
| `project.address` | `{ projectId: string }` | Unique identifier for this project |
| `project.sheet(name, instanceId?)` | `(sheetId: string, instanceId?: string) => ISheet` | Creates or returns a named Sheet |
| `project.getAssetUrl(asset)` | `(asset: Asset \| File) => string \| undefined` | Returns URL for an asset handle (v0.6.0+) |

## Notes

- `project.sheet(name)` always returns the same `Sheet` for a given name; use `instanceId` to create independent instances of the same sheet
- `getAssetUrl()` returns `undefined` (and logs an error) while `project.isReady` is `false`; call it after `await project.ready` (v0.6.0+)
- Saved state is exported from Studio as a JSON file and imported at runtime
- Source: https://unpkg.com/@theatre/core@0.7.2/dist/index.d.ts (fetched 2026-12-24) and https://github.com/theatre-js/theatre/blob/0.7.1/theatre/core/src/projects/TheatreProject.ts

## Related

- [getProject](./get-project.md)
- [Sheet](./sheet.md)
