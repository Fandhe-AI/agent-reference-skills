# kubb init

## Signature / Usage

`kubb init` asks three questions, shows the config, then installs Kubb, writes `kubb.config.ts`, and generates.

```shell [Usage]
npx kubb init [options]
```

### Examples

```shell [Terminal]
npx kubb init --yes   # the defaults, no prompts
npx kubb init --yes --input ./openapi.yaml --plugins ts,zod --output src/api
```

### What the wizard does

#### Detect the project

Kubb finds the package manager as in [Project files](../helpers/cli.md#project-files) and offers to create a missing `package.json`. It looks for `openapi*` or `swagger*` files (`.yaml`, `.yml`, or `.json`) up to three folders deep, skipping `node_modules`, `dist`, `build`, `coverage`, and hidden folders. For a spec with another name or a deeper path, pass [`--input`](#options).

#### Ask three questions

| Question                                         | Choices                                                     | Default                                     |
| ------------------------------------------------ | ----------------------------------------------------------- | ------------------------------------------- |
| Which spec to read                               | A file it found, a URL, or another file                     | The first file found, else `./openapi.yaml` |
| Which [plugins](https://kubb.dev/extensions/kind/plugins) to add | Registry plugins that support the Kubb and Node.js versions | `plugin-ts`                                 |
| Output folder                                    | Any path                                                    | `./src/gen`                                 |

The spec question shows the first spec's version and operation count.

#### Review the config

When a picked plugin needs another, such as a client plugin for `plugin-react-query`, or a [`requires`](../kit/manifest.md#requires) capability no picked plugin provides with default options, the wizard names it and asks again. It then shows `kubb.config.ts`, the packages to install, and the missing runtime libraries. **Change a choice** answers the prompts again.

#### Install, write, and generate

Kubb installs `kubb` at the CLI version, each plugin at its registry pin, and missing [runtime libraries](./add.md#runtime-libraries) as regular dependencies. It writes `kubb.config.ts`, adds a `"generate": "kubb generate"` script when `package.json` has none, and generates.

### Exit codes

| Code | When                                                                                                                                                                                                                                     |
| ---- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `0`  | Kubb is set up, or a prompt was canceled.                                                                                                                                                                                                |
| `1`  | The first generation or the runtime library install fails, and the setup stays. Or a plugin misses a dependency (with `--yes` or all three value flags), a `--plugins` id is unknown, the registry cannot be read, or the install fails. |
| `2`  | A flag is unknown or has an invalid value.                                                                                                                                                                                               |

## Options / Props

### Options

| Flag                    | Default | What it does                                                                                                                                                   |
| ----------------------- | ------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--yes`, `-y`           | `false` | Skip every prompt and the review, and use the defaults. Overwrites an existing `kubb.config.ts`.                                                               |
| `--input`, `-i <path>`  |         | Spec path or URL. Skips the spec question.                                                                                                                     |
| `--output`, `-o <path>` |         | Output folder. Skips the output question.                                                                                                                      |
| `--plugins <ids>`       |         | Comma-separated [registry ids](../helpers/cli.md#registry-ids) or short names, such as `ts,zod`. Skips the plugin question. An unknown id stops `kubb init`. |
| `--dry-run`             | `false` | Run the wizard without installing, writing, or generating.                                                                                                     |

All three value flags also skip the review. Without `--yes`, Kubb asks before it overwrites `kubb.config.ts`.

## Notes

- Migration (5.20 → 5.40): `kubb init` installs a plugin's `runtimeDependencies` (5.33.0, #4902). Paths written to `kubb.config.ts` are now escaped so that `'` and Windows paths no longer break it (5.26.0, #4762).
- Migration (5.11 → 5.20): terminal output was reworked with previews for `kubb init` (5.11.5 changelog, @kubb/cli, #4355). `kubb init` edits `kubb.config.ts` without `@kubb/studio` (5.13.1, #4433).
- Source: https://kubb.dev/docs/5.x/reference/commands/init (`docs/5.x/reference/commands/init.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [add](./add.md)
- [generate](./generate.md)
