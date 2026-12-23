# fix

Source: https://syncpack.dev/command/fix/

Autofix dependency version mismatches across your monorepo to match configured rules. Addresses issues identified by `lint` but does not handle formatting (use `format` for that).

## Usage

```bash
syncpack fix [options]
```

## Options

| Flag | Type | Description |
|------|------|-------------|
| `--config <path>` | file path | Override default config file location (`.cjs`, `.cts`, `.js`, `.json`, `.mjs`, `.mts`, `.ts`, `.yaml`, `.yml`) |
| `--dependencies <pattern>` | glob | Filter by dependency name or key (as written); prefix with `!` to exclude. A scoped override is only included by a pattern that matches its key |
| `--dependency-types <types>` | comma-separated | Include specific dependency categories (e.g. `prod,dev,peer`) |
| `--dry-run` | boolean | Preview changes without modifying files |
| `--log-levels <levels>` | comma-separated | Control verbosity: `off`, `error`, `warn`, `info`, `debug` |
| `--no-ansi` | boolean | Disable colored output and hyperlinks |
| `--reporter <format>` | choice | Output format: `pretty` (default) or `json` (NDJSON) |
| `--show <details>` | comma-separated | Display details: `instances`, `hints`, `statuses`, `all`, `none` |
| `--sort <order>` | choice | Ordering: `count` or `name` |
| `--source <pattern>` | glob | Target specific `package.json` files |
| `--specifier-types <types>` | comma-separated | Include version specifier types (e.g. `exact`, `latest`) |
| `--help` / `-h` | boolean | Display command documentation |

## Examples

```bash
# Preview changes without writing
syncpack fix --dry-run

# Fix production and dev dependencies only
syncpack fix --dependency-types prod,dev

# Fix exact versions only (e.g. "1.2.3", not ranges)
syncpack fix --specifier-types exact

# Fix a specific dependency across all packages
syncpack fix --dependencies react

# Fix scoped packages using a wildcard
syncpack fix --dependencies '@types/**'

# Output machine-readable NDJSON
syncpack fix --reporter json
```

## Notes

- Use `--dry-run` to preview what would change before committing
- Quote special characters (`!`, `{`, `}`, `*`) to prevent shell interpretation
- Package discovery order: `--source` flag → config file `source` setting → `packages` in `pnpm-workspace.yaml` for pnpm, otherwise `workspaces` in `package.json` → Lerna → defaults (`package.json` and `packages/*/package.json`); see [source](../config/source.md)
- Since 15.3.4: `fix` deletes a dependency matched by a Banned version group from `overrides` in `pnpm-workspace.yaml` as well as from package.json files and catalogs; files syncpack rewrites keep their line endings (a file mixing them is rewritten with the most common ending, LF on a tie); if a file cannot be written the others are still written, every failed path is listed and the exit code is `1`
- Exception to the above: catalog files are written before `package.json` files, so a catalog file which cannot be written leaves every `package.json` untouched (15.6.0)
- An empty `catalog:` key is filled in; any other non-mapping value is left alone and reported (15.6.0)
- Source: https://syncpack.dev/command/fix/ and https://syncpack.dev/guide/whats-new/ (tag `15.6.0`, retrieved 2026-12-23)
- A [scoped override](../reference/dependency-types.md#pnpm-override-keys) is only included by a `--dependencies` pattern that matches its key, such as `qar@1>zoo` or `**>zoo`: `--dependencies zoo` leaves out `qar@1>zoo`, and a query which only excludes, such as `'!zoo'`, leaves out every scoped override. Without `--dependencies`, every instance is included (15.6.0)
- `--reporter json` output includes a `key` field (added in 15.6.0), see [json](./json.md)
- `fix` writes a nested npm override value in place
- A pnpm override value of `"-"` (an npm override of `-` is treated as any other version) and a `$zoo` override value (pnpm or npm) are left as they are by version mismatch fixes, and [semver groups](../config/semver-groups.md) do not change them. A pinned [version group](../version-groups/README.md) overwrites the value, a banned group removes the instance and an ignored group ignores it, see [IsOverrideRemoval and IsOverrideReference](../reference/status.md)

## Related

- [lint](./lint.md)
- [format](./format.md)
