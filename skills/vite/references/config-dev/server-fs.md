---
source: https://vite.dev/config/server-options#server-fs-strict
---

# server.fs.strict / allow / deny

Restrict which files the dev server may serve.

## Signature / Usage

```js
import { defineConfig, searchForWorkspaceRoot } from 'vite'

export default defineConfig({
  server: {
    fs: {
      allow: [
        // search up for workspace root
        searchForWorkspaceRoot(process.cwd()),
        // your custom rules
        '/path/to/custom/allow_directory',
        '/path/to/custom/allow_file.demo',
      ],
    },
  },
})
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `server.fs.strict` | `boolean \| 'extended'` | `true` (enabled by default since Vite 2.7) | Restrict serving files outside of `server.fs.allow`, which defaults to the workspace root. Set to `'extended'` to also apply the access checks to modules `load`ed by plugins except with the IDs starting with `\0` |
| `server.fs.allow` | `string[]` | auto-detected workspace root | Restrict which files the dev server can serve, both under the project root and through `/@fs/`. With `strict: true` or `'extended'`, accessing files outside this list that are not imported from an allowed file results in 403. Directories and files are accepted |
| `server.fs.deny` | `string[]` | `['.env', '.env.*', '*.{crt,pem,key,p12,pfx,cer,der}', '.npmrc', '.yarnrc.yml', '**/.git/**']` | Blocklist of sensitive files. Higher priority than `server.fs.allow`. picomatch patterns supported |

## Notes

- Default for `allow`: Vite searches for the potential workspace root (a `workspaces` field in `package.json`, or `lerna.json` / `pnpm-workspace.yaml`), otherwise falls back to the project root.
- `allow` accepts absolute paths or paths relative to the project root, e.g. `allow: ['..']` to allow one level up.
- When `server.fs.allow` is specified, auto workspace root detection is disabled. Use `searchForWorkspaceRoot` (as above) to extend the original behavior.
- Setting `server.fs.deny` replaces the default list entirely. Include any default patterns you want to keep in your custom list.
- The deny blocklist does not apply to the public directory: all files there are served without filtering.
- The deny filter is applied against the module id and the id with query parameters stripped. A plugin can read any file in its load hook (including resolving symlinks to denied paths), so Vite cannot guarantee a denied file is inaccessible through an alternative path; add alternative paths to the deny list as well.

- Vite 8.4 added an allow-list based file serve check: `server.fs.strict: 'extended'` also applies the checks to modules loaded by plugins, and Vite registers referenced modules in the allow list not only via `import` but also via other ways such as `url()` in CSS. Combining `server.fs.strict: 'extended'` with `server.fs.allow: []` opts in to the allow-list approach, which only allows files referenced from the entrypoint, including transitive references. The announcement states the intent to switch to this approach by default in the next major. A plugin that generates a module referencing an asset not by `import` can call `this.environment.addSafeModule` (see registering-safe-modules.md in `environment-api`).
- Source: https://vite.dev/config/server-options#server-fs-strict and https://vite.dev/blog/announcing-vite8-4 (docs at tag `v8.4.2`, fetched 2026-12-10). The 8.4.2 `vite` package declares `strict?: boolean | "extended"` on `FileSystemServeOptions` (`dist/node/index.d.ts`).

## Related

- [server-watch.md](./server-watch.md)
- [server-origin-sourcemap-ignore.md](./server-origin-sourcemap-ignore.md)
- [registering-safe-modules.md](../environment-api/registering-safe-modules.md)
