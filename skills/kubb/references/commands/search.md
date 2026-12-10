# kubb search

`kubb search <query>` looks up plugins / adapters / parsers in the Kubb registry. Every word of the query must appear in the id, package name, display name or description (case-insensitive).

## Signature / Usage

```shell
kubb search react query
```

```text
ID                              VERSION  DESCRIPTION
plugin-react-query (installed)  5.14.4   Generates typed TanStack Query helpers for React from your Open…
```

Fewer words widen the search (for example `kubb search query`).

## Arguments

| Name | Required | Description |
| --- | --- | --- |
| `<query>` | `true` | The words to search for. With several words, all must match |

## Columns

| Name | Description |
| --- | --- |
| `ID` | The id to pass to `kubb add`. `(installed)` means the project's `package.json` already lists the package |
| `VERSION` | The version the registry pins |
| `DESCRIPTION` | The first sentence of the description (cut at 64 characters) |

## Environment variables

| Name | Default | Description |
| --- | --- | --- |
| `KUBB_REGISTRY` | `https://kubb.dev/registry` | Base URL of the registry. Only `https://`, or `http://` for `localhost` / `127.0.0.1` / `[::1]` |

## Exit codes

| Code | When |
| --- | --- |
| `0` | The search ran (even when nothing matched) |
| `1` | The registry cannot be read, or `KUBB_REGISTRY` is not in the form above |
| `2` | The query is missing, or an unknown flag |

## Notes

- Matches are shown in id order, at most 20; when there are more, it prints `and <n> more. Add a word to narrow the search.` With no match it prints `No extensions match "<query>". Try one word, such as zod.`
- `(installed)` follows the same rule as [list](./list.md) (a dependency in the `package.json` of the current folder).
- Migration (5.20 → 5.40): `kubb search` was added in 5.34.0 (@kubb/cli, #4912).
- Source: https://kubb.dev/docs/5.x/reference/commands/search (kubb@5.40.0, docs/5.x/reference/commands/search.md, retrieved 2026-12-10)

## Related

- [add](./add.md)
- [list](./list.md)
