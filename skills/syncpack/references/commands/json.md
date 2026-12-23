# json

Source: https://syncpack.dev/command/json/

Export all dependency instance data from a monorepo as newline-delimited JSON (one object per instance). Each line contains version, location, and status information. Designed for piping into `jq` or other tooling.

> Note: `fix` and `format` also support `--reporter json` for machine-readable output.

## Usage

```bash
syncpack json [options]
```

## Options

| Flag | Type | Description |
|------|------|-------------|
| `--config <path>` | file path | Override default config file location (`.cjs`, `.cts`, `.js`, `.json`, `.mjs`, `.mts`, `.ts`, `.yaml`, `.yml`) |
| `--dependencies <pattern>` | glob | Filter by dependency name or key (as written); prefix with `!` to exclude. A scoped override is only included by a pattern that matches its key |
| `--dependency-types <types>` | comma-separated | Filter by dependency category (`dev`, `prod`, `peer`, etc.); prefix with `!` to exclude |
| `--log-levels <levels>` | comma-separated | Control verbosity: `off`, `error`, `warn`, `info`, `debug` |
| `--no-ansi` | boolean | Disable ANSI color codes and hyperlinks |
| `--sort <order>` | choice | Ordering: `count` (descending) or `name` (A–Z) |
| `--source <pattern>` | glob | Target specific `package.json` files |
| `--specifier-types <types>` | comma-separated | Filter by version specifier: `exact`, `missing`, `unsupported`, `latest`, `workspace-protocol`, etc. |
| `--help` / `-h` | boolean | Display command documentation |

## Examples

```bash
# All dependencies as NDJSON
syncpack json

# Filter by scoped package name pattern
syncpack json --dependencies '@aws-sdk/**'

# Count dependencies by type using jq
syncpack json | jq -r '.dependencyType' | sort | uniq -c
```

## Output

Each line is a `JsonOutput` object containing:
- Dependency name and version (`dependency` and `dependencyGroup` hold the dependency name)
- `key`: the key the instance is written under within its dependency type, such as `qar@1>zoo` for a pnpm override; for a nested npm override, the keys on its path joined with `>`; equal to `dependency` for an ordinary dependency (added in 15.6.0)
- Location (which `package.json` file and field)
- Status (mismatch, valid, ignored, etc.)

## Notes

- A [scoped override](../reference/dependency-types.md#pnpm-override-keys) is only included by a `--dependencies` pattern that matches its key, such as `qar@1>zoo` or `**>zoo`: `--dependencies zoo` leaves out `qar@1>zoo`, and a query which only excludes, such as `'!zoo'`, leaves out every scoped override. Without `--dependencies`, every instance is included (15.6.0)
- Before 15.6.0, `dependency` was the override key, such as `qar@1>zoo`
- Source: https://syncpack.dev/command/json/ (tag `15.6.0`, retrieved 2026-12-23)

## Related

- [list](./list.md)
- [lint](./lint.md)
