# source

Source: https://syncpack.dev/config/source/

Glob patterns to discover which package.json files syncpack should manage. Useful for monorepos and distributed project structures.

## Property

| Name | Type | Default |
|------|------|---------|
| `source` | `string[]` | Workspace/Lerna config or `["package.json", "packages/*/package.json"]` |

## Resolution Priority

Syncpack resolves package.json files in the following order (highest to lowest priority):

1. `--source` CLI option
2. `source` configuration property
3. If the project uses pnpm, `packages` from `pnpm-workspace.yaml`; otherwise `workspaces` from `package.json` (npm, Yarn and Bun)
4. Lerna configuration
5. Default patterns: `"package.json"` and `"packages/*/package.json"`

Syncpack decides which package manager the project uses from `packageManager` in `./package.json`, such as `"pnpm@9.1.0"`. Without one, it looks for `pnpm-lock.yaml` or `pnpm-workspace.yaml`, then `yarn.lock`, then `package-lock.json`, then `bun.lock` or `bun.lockb`, and the first one found decides. pnpm ignores `workspaces`, and npm, Yarn and Bun ignore `pnpm-workspace.yaml`, so only the file the project's package manager reads is used.

Paths ignored by `.gitignore` are always skipped, even when a pattern matches them, as are `node_modules` and `.git`.

## Example

```json
{
  "source": ["./*/package.json", "./*/packages/*/package.json"]
}
```

## Notes

- Supports any glob pattern valid for your file system
- Before 15.6.0, `workspaces` was read first, so a pnpm project which still had that field was read from the wrong list
- Can target multiple repository structures simultaneously
- Syncpack does not require a monorepo setup; `source` can point to multiple separate repositories
- Placing a `.syncpackrc.json` with appropriate `source` patterns in a shared parent directory allows cross-repo dependency management
- Source: https://syncpack.dev/config/source/ (tag `15.6.0`, retrieved 2026-12-23)
