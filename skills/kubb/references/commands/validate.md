# kubb validate

## Signature / Usage

`kubb validate` checks a spec with the adapter in the Kubb config and generates nothing.

```shell [Usage]
kubb validate <input> [options]
```

### Examples

```shell [Terminal]
kubb validate ./petStore.yaml
kubb validate ./schema.graphql --config ./kubb.config.ts
```

### Which adapter runs

| Situation                                                                       | Adapter                                       |
| ------------------------------------------------------------------------------- | --------------------------------------------- |
| A config is [found](../reference/configuration.md#search-order) or passed | Each config entry's adapter.                  |
| No config, or a found config fails to load                                      | `@kubb/adapter-oas`, for OpenAPI and Swagger. |
| A `--config` file fails to load                                                 | None. The command stops.                      |

When `@kubb/adapter-oas` is needed but missing, Kubb prints the install command.

### Output

Outside an interactive terminal, Kubb prints [plain output](./generate.md#plain-output): a `✓ kubb validate` or `✗ kubb validate failed` line, then `at:`, `why:`, `fix:`, and `docs:` rows per problem.

### Exit codes

| Code | When                                                                                                                    |
| ---- | ----------------------------------------------------------------------------------------------------------------------- |
| `0`  | The spec is valid.                                                                                                      |
| `1`  | The spec is invalid, the `--config` file fails to load, a config entry has no adapter, or the adapter is not installed. |
| `2`  | The input argument is missing, or a flag is unknown or has an invalid value.                                            |

## Options / Props

### Arguments

| Argument  | What it does                                                                                           |
| --------- | ------------------------------------------------------------------------------------------------------ |
| `<input>` | Required. Path, URL, or git input of the spec. See [`input`](../reference/configuration.md#input). |

### Options

| Flag                | Default | What it does                                                                                                      |
| ------------------- | ------- | ----------------------------------------------------------------------------------------------------------------- |
| `--config`, `-c`    |         | Path to the Kubb config. Without it, Kubb searches like [`kubb generate`](./generate.md). |

## Notes

- Migration (5.40 → 5.42): `--reporter` was removed; outside an interactive terminal the command prints plain output (5.41.6, #5012).
- Migration (5.11 → 5.20): `kubb validate` accepts git inputs (5.12.0 changelog, @kubb/cli, #4375). The changelog does not record when the config-adapter behaviour and the `--config` option were introduced.
- Migration (5.20 → 5.40): `kubb validate` prints the line and column of a problem in the form `at: openapi.yaml:8:9` and names it with a JSON pointer. The JSON report gets `position` (5.32.0, #4896). OpenAPI 3.2 is validated (5.29.0, #4833). Plain output in CI, pipes, and AI agents (5.32.0 #4895 / 5.33.0 #4904). `adapterOas` validates the spec only when `validate: true`, so use `kubb validate` for standalone validation (5.29.3, #4856).
- Source: https://kubb.dev/docs/5.x/reference/commands/validate (`docs/5.x/reference/commands/validate.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [generate](./generate.md)
- [diagnostics](../reference/diagnostics.md)
