# getProject

Creates or retrieves a Theatre.js `Project` by ID. If a project with the given ID already exists, it is returned rather than created anew.

## Signature / Usage

```ts
import { getProject } from '@theatre/core'
```

```ts
declare function getProject(id: string, config?: IProjectConfig): IProject;
```

```ts
// Without Studio (production): pass saved state
import state from './state.json'
const project = getProject('My Project', { state })

// With Studio: state is managed automatically
const project = getProject('My Project')
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `id` | `string` | — | Unique project identifier |
| `config.state` | `object` | `undefined` | Saved project state JSON (required in production without Studio) |
| `config.assets.baseUrl` | `string` | `'/'` (manual value; see Notes) | Base URL where exported assets are hosted |

## Notes

- Project IDs must be unique per application; reusing an ID returns the same instance, and passing a `config` with different contents for it throws an error in development builds
- In production (without `@theatre/studio`), always pass `config.state` with exported state, otherwise animations have no keyframe data
- `project.ready` is a Promise that resolves once the project finishes loading its state
- `assets.baseUrl` default: the Assets manual says `'/'`, while the 0.7.2 core build concatenates `config.assets?.baseUrl` with no fallback of its own. Set it explicitly. Give a value without a trailing slash (e.g. `'/theatrejs-assets'`), because the core build appends `/<assetId>` itself.
- Source: https://unpkg.com/@theatre/core@0.7.2/dist/index.d.ts (fetched 2026-12-24), https://unpkg.com/@theatre/core@0.7.2/dist/index.js and https://www.theatrejs.com/docs/latest/manual/assets

## Related

- [Project](./project.md)
- [Sheet](./sheet.md)
