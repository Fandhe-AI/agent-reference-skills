---
source: https://vite.dev/guide/cli#vite
---

# vite (dev server)

Start the Vite dev server in the current directory. `vite dev` and `vite serve` are aliases.

## Signature / Usage

```bash
vite [root]
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `--host [host]` | `string` | Specify hostname |
| `--port <port>` | `number` | Specify port |
| `--open [path]` | `boolean \| string` | Open browser on startup |
| `--cors` | `boolean` | Enable CORS |
| `--strictPort` | `boolean` | Exit if specified port is already in use |
| `--force` | `boolean` | Force the optimizer to ignore the cache and re-bundle |
| `--experimentalBundle` | `boolean` | Use experimental full bundle mode (this is highly experimental) |
| `--bypass-lock` | `boolean` | Allow running alongside another Vite process for this project |
| `-c, --config <file>` | `string` | Use specified config file |
| `--base <path>` | `string` | Public base path (default: `/`) |
| `-l, --logLevel <level>` | `string` | info \| warn \| error \| silent |
| `--clearScreen` | `boolean` | Allow/disable clear screen when logging |
| `--configLoader <loader>` | `string` | Use `bundle` to bundle the config with Rolldown, or `native` to load using the native runtime (default: `bundle`) |
| `--profile [name]` | `boolean \| string` | Start built-in Node.js inspector and write the profile to `<name>.cpuprofile` |
| `-d, --debug [feat]` | `string \| boolean` | Show debug logs |
| `-f, --filter <filter>` | `string` | Filter debug logs |
| `-m, --mode <mode>` | `string` | Set env mode |
| `-h, --help` | | Display available CLI options |
| `-v, --version` | | Display version number |

## Notes

- `--experimentalBundle` is documented as highly experimental.
- Process locks: `vite`, `vite build`, and `vite preview` create lock files in the `lock` subdirectory of `cacheDir`. If a lock belongs to another running process with the same command, project root, config file, and mode, Vite exits; pass `--bypass-lock` to run another instance.
- The documented `--configLoader` values are `bundle` and `native`.
- Source inconsistency: the Vite 8.4.2 `vite` package (`dist/node/index.d.ts`, `dist/node/chunks/node.js`) still accepts `configLoader: "runner"`, but logs a warning that the `runner` loader is deprecated and will be removed in Vite 9; the docs and `--help` no longer list it.

## Related

- [cli-build.md](./cli-build.md)
- [cli-optimize-preview.md](./cli-optimize-preview.md)
- [index-html-project-root.md](./index-html-project-root.md)
