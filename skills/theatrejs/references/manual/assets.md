# Assets

File-based prop values (images, textures, etc.) managed through Theatre.js Studio. Available since v0.6.0.

## Signature / Usage

```javascript
import { getProject, types } from '@theatre/core'

// Configure project with asset base URL
const project = getProject('My Project', {
  assets: {
    baseUrl: '/theatrejs-assets',
  },
})

// Define an image prop on a sheet object
const obj = sheet.object('My Object', {
  texture: types.image('', { label: 'Texture' }),
})

// Resolve asset to a usable URL
obj.onValuesChange(({ texture }) => {
  const url = project.getAssetUrl(texture)
  if (url) myMesh.material.map = textureLoader.load(url)
})
```

## Options / Props

`getProject(name, { assets })`:

| Name | Type | Description |
|------|------|-------------|
| `assets.baseUrl` | `string` | Base URL where exported assets are hosted (default `'/'` per the manual; see Notes) |

`types.image(default, opts?)`:

| Name | Type | Description |
|------|------|-------------|
| `default` | `string \| undefined` | Id of the default asset; use `''` or `undefined` for none |
| `opts.label` | `string` | UI label shown in Studio |

## Notes

- Assign files to asset props in Studio; they are initially stored in the browser's IndexedDB
- When exporting project state, Studio generates a ZIP containing all assets — extract to `baseUrl`
- Once assets are served from `baseUrl`, Studio removes them from IndexedDB to save space
- The prop value you read back is an asset handle, `{ type: 'image', id }`, not a string; pass it to `project.getAssetUrl()`. An `id` that is an empty string or `undefined` means no asset is assigned
- Custom asset types require forking the Theatre.js repo and adding a new prop editor
- `assets.baseUrl` default: the Assets manual says `'/'`, while the 0.7.2 core build concatenates `config.assets?.baseUrl` with no fallback of its own. Set it explicitly. Give a value without a trailing slash (e.g. `'/theatrejs-assets'`), because the core build appends `/<assetId>` itself.
- Source: https://www.theatrejs.com/docs/latest/manual/assets (fetched 2026-12-24), https://unpkg.com/@theatre/core@0.7.2/dist/index.d.ts and https://unpkg.com/@theatre/core@0.7.2/dist/index.js

## Related

- [Prop Types](./prop-types.md)
- [Projects](./projects.md)
