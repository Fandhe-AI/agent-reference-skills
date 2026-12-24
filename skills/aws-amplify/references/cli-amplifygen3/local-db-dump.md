---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/dump.html
---

# dump

## Signature / Usage

### Description

Run pg_dump against the local development stack’s Postgres database. Writes the dump to `--output-file` or prints it to stdout. With `--schema` the named schemas are dumped verbatim; without it, the schemas the backend manages itself (auth, the one recording applied migrations, and storage and realtime, which it reserves) are excluded so the dump captures your own data. So that your own login can restore it, the dump leaves out the backend’s event triggers, its roles’ default privileges and the comments on its extensions, and creates the extensions schema only when it is missing. Runs pg_dump in the running stack’s container (Docker required).

### Synopsis

```
  dump
[--output-file <value>]
[--data-only]
[--schema <value>]
[--table <value>]
[--exclude <value>]
[--use-copy]
[--keep-comments]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--output-file` | string | — | Path to write the dump to. When omitted, the dump is printed to stdout. |
| `--data-only` | boolean | — | Dump only the data, not the schema (pg_dump `--data-only`). |
| `--schema` | string | — | Restrict the dump to this schema. Repeatable, and accepts a comma-separated list. When omitted, the backend’s internal schemas are excluded. Not with `--table`: qualify the table instead (`--table` shop.orders). |
| `--table` | string | — | Dump only this table (pg_dump `--table`), for example public.slots. Repeatable, and accepts a comma-separated list. Each one must match a table, or the dump fails. The backend’s internal schemas stay excluded. With `--data-only`, the dump holds just those rows, ready to load into another environment with psql. |
| `--exclude` | string | — | Exclude a table from the dump (pg_dump `--exclude-table`). Repeatable, and accepts a comma-separated list. |
| `--use-copy` | boolean | — | Dump data as COPY statements. This is already the default, so the flag is accepted for compatibility and has no effect. |
| `--keep-comments` | boolean | — | Keep object comments (COMMENT ON) in the dump. This is already the default, so the flag is accepted for compatibility and has no effect. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/dump.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/dump.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [local-db](./local-db.md)
- [local-db-connect](./local-db-connect.md)
- [local-db-inspect](./local-db-inspect.md)
- [local-db-lint](./local-db-lint.md)
- [local-db-query](./local-db-query.md)
- [local-db-report](./local-db-report.md)
- [local-db-token](./local-db-token.md)
