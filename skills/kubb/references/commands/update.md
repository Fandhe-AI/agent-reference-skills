# kubb update

## Signature / Usage

`kubb update` moves installed extensions to their pinned registry version. Run `kubb generate` afterward to regenerate. It never changes `kubb.config.ts` and never downgrades. See [Extension commands](../helpers/cli.md#extension-commands).

```shell [Usage]
kubb update [ids...] [options]
```

### Examples

```shell [Terminal]
kubb update --dry-run                    # list updates, install nothing
kubb update plugin-zod plugin-ts --yes   # two extensions, no prompt
```

### Which extensions it updates

An extension is outdated when it is older than the pinned version, or listed in `package.json` but not installed. Kubb skips an update that does not support the Kubb or Node.js version and prints `Skipped <id>: <reason>`.

- The picker sorts rows by id, such as `plugin-zod · 5.2.0 → 6.0.0 · major`, and marks extensions outside `kubb-labs` with `(community)`.
- Minor and patch updates start selected. A major starts unselected unless its id was named.
- It then installs the [runtime libraries](./add.md#runtime-libraries) the new versions list and the project lacks. Regeneration needs a separate [`kubb generate`](./generate.md) run.

### Exit codes

| Code | When                                                                                                                                                                                   |
| ---- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `0`  | The updates are installed, nothing is outdated, or a prompt was canceled.                                                                    |
| `1`  | An id is not installed (other ids still update), a named update is incompatible, the registry is unreadable, or the install fails. A failed runtime library install keeps the updates. |
| `2`  | An id is not `owner/slug` or `slug` (nothing updates), or a flag is unknown.                                                                                                           |

### Less common cases

The summary lists installed and skipped packages. Its title marks exceptions:

| Summary title                                   | When                                                                                                    |
| ----------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| `Some extensions not updated`                   | A named id matched nothing installed. Kubb also prints `<id> is not installed, or not in the registry.` |
| `Already up to date`                            | Nothing is outdated.                                                                                    |
| `Extensions updated; runtime libraries missing` | The runtime library install failed. It names the libraries to add.                                      |

## Options / Props

### Arguments

| Argument   | What it does                                                                                                                         |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| `[ids...]` | The [registry ids](../helpers/cli.md#registry-ids) to update. Without ids, it checks every installed extension the registry lists. |

### Options

| Flag          | Default | What it does                                                               |
| ------------- | ------- | -------------------------------------------------------------------------- |
| `--yes`, `-y` | `false` | Skip the prompts. Installs every update except majors that were not named. |
| `--dry-run`   | `false` | List the updates, then stop.                                               |

## Notes

- Migration (5.40 → 5.42): `kubb update` no longer offers to regenerate after the install; run `kubb generate` afterward (5.41.6, #5010). `kubb list` was removed (5.41.7); use `kubb update --dry-run` to list updates.
- Migration (5.20 → 5.40): installation of `runtimeDependencies` (5.33.0, #4902). The camelCase `--check`-style flags were removed; use `--dry-run` (5.34.0, #4921).
- Migration (5.11 → 5.20): `--check` was replaced by `--dry-run` (5.11.5 changelog, @kubb/cli, #4355). `kubb update <id>` exits with code 1 when the id is not installed (5.13.1, #4431) and when it skips a named extension that needs a newer Kubb or Node.js (5.14.1, #4440).
- Corrected from the official docs: the page says `kubb update` "asks before it generates again" and that exit code `0` applies "even when the generation afterward fails". The 5.43.0 source (`packages/cli/src/runners/update/run.ts`) generates nothing and prints `Next: run kubb generate to regenerate with the new versions.`
- Source: https://kubb.dev/docs/5.x/reference/commands/update (`docs/5.x/reference/commands/update.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [add](./add.md)
- [generate](./generate.md)
