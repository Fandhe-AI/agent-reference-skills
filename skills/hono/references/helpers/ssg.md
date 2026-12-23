# SSG Helper

Generate a static site from a Hono application by crawling registered routes and writing HTML files.

## Signature / Usage

```ts
import { toSSG } from 'hono/ssg'
import fs from 'node:fs/promises'

const result = await toSSG(app, fs, { dir: './dist' })
// result: { success: boolean; files: string[]; error?: Error }
```

Platform-specific exports are also available, provided by the `@hono/deno` and `@hono/bun` packages:

```ts
import { toSSG } from '@hono/deno'  // Deno
import { toSSG } from '@hono/bun'   // Bun
```

## Options / Props

### `toSSG(app, fsModule, options?)`

| Parameter | Type | Description |
|-----------|------|-------------|
| `app` | `Hono` | Application with registered routes |
| `fsModule` | `FileSystemModule` | Object implementing `writeFile()` and `mkdir()` |
| `options.dir` | `string` | Output directory (default: `'./static'`) |
| `options.concurrency` | `number` | Parallel file generation count (default: `2`) |
| `options.extensionMap` | `Record<string, string>` | Maps `Content-Type` to file extension |
| `options.plugins` | `SSGPlugin[]` | Plugins for custom generation behavior |

### `FileSystemModule` interface

Must implement:
- `writeFile(path, data): Promise<void>`
- `mkdir(path, { recursive }): Promise<void | string>`

Optional (v5.0.3+ / v5.0.5+):
- `realpath(path): Promise<string>` — when given, files are not written through a symlink that points outside the output directory
- `lstat(path): Promise<{ isSymbolicLink(): boolean }>` — used with `realpath` to cover a file that is itself such a symlink

### Plugin hook types

```ts
export type BeforeRequestHook = (
  req: Request
) => Request | false | Promise<Request | false>
export type AfterResponseHook = (
  res: Response
) => Response | false | Promise<Response | false>
export type AfterGenerateHook = (
  result: ToSSGResult,
  fsModule: FileSystemModule,
  options?: ToSSGOptions
) => void | Promise<void>
```

### Return value

`{ success: boolean; files: string[]; error?: Error }`

## Notes

- Route-to-path mapping: `/` → `index.html`, `/path` → `path.html`, `/path/` → `path/index.html`
- File extension is derived from the route's `Content-Type` response header
- By default, `defaultPlugin()` skips routes that return non-200 status codes
- Custom plugins must explicitly include `defaultPlugin()` to retain the default skip behavior
- `defaultPlugin` is a function: write `plugins: [defaultPlugin()]` (the official examples were corrected from `defaultPlugin` to `defaultPlugin()`).
- v5: the `beforeRequestHook`, `afterResponseHook`, and `afterGenerateHook` options of `toSSG()` are removed; pass them as a plugin, e.g. `{ plugins: [{ beforeRequestHook }, defaultPlugin()] }`. `SSG_DISABLED_RESPONSE` is removed in favor of `X_HONO_DISABLE_SSG_HEADER_KEY`. See guides/migrating-to-v5.md.
- Source: https://hono.dev/docs/helpers/ssg (honojs/website@7b9e9a7, retrieved 2026-12-23)
- With `node:fs/promises` the symlink checks work as is. `@hono/bun` 1.0.3 and `@hono/deno` 1.0.6 pass `realpath` / `lstat`; the check itself is in `hono` (v5.0.3 for directories, v5.0.5 for file symlinks). Sources: https://github.com/honojs/hono/releases/tag/v5.0.3, https://github.com/honojs/hono/releases/tag/v5.0.5

## Related

- [Dev Helper](./dev.md)
