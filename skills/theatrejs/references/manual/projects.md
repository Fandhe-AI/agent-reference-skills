# Projects

Top-level organizational unit in Theatre.js. All animations and state belong to a project. Multiple projects can coexist on a single page, though one typically suffices.

## Signature / Usage

```javascript
import { getProject } from '@theatre/core'
import projectState from './state.json'

// Create or retrieve a project
const project = getProject('My Project')

// Load with persisted state
const project = getProject('My Project', { state: projectState })

// Wait for project to be ready (when using Studio)
project.ready.then(() => console.log('Project loaded!'))
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `state` | `object` | Previously exported JSON state to initialize the project |
| `assets.baseUrl` | `string` | Base URL where exported assets are hosted (default `'/'` per the manual; see Notes) |

## Notes

- Calling `getProject()` with an existing name returns the same instance; passing a config with different contents for it throws an error in development builds
- When Studio is active, state is automatically persisted to `localStorage`
- Export state as JSON via the Studio UI; load it back via the `state` option
- `project.ready` is a Promise; `project.isReady` is a boolean for synchronous checks
- Use `project.ready` to defer animation start until state is fully loaded
- `assets.baseUrl` default: the Assets manual says `'/'`, while the 0.7.2 core build concatenates `config.assets?.baseUrl` with no fallback of its own. Set it explicitly. Give a value without a trailing slash (e.g. `'/theatrejs-assets'`), because the core build appends `/<assetId>` itself.
- Source: https://www.theatrejs.com/docs/latest/manual/assets (fetched 2026-12-24), https://unpkg.com/@theatre/core@0.7.2/dist/index.d.ts and https://unpkg.com/@theatre/core@0.7.2/dist/index.js

## Related

- [Sheets](./sheets.md)
- [Sheet Objects](./objects.md)
- [Assets](./assets.md)
