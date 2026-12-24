---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/report.html
---

# report

## Signature / Usage

### Description

Run every read-only Postgres diagnostic against the local development stack and write one \<name>.csv per diagnostic into `--output-dir` (default: current directory). Runs psql in the running stack’s container (Docker required). On a database without the pg_stat_statements extension, calls and outliers are skipped with a warning (listed under "skipped" in JSON) and the report still succeeds. Any other failed diagnostic fails the report before it writes a CSV. Use "db inspect \<name>" to run a single diagnostic.

### Synopsis

```
  report
[--output-dir <value>]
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
| `--output-dir` | string | — | Directory to write the CSV files into. Created if missing. Defaults to the current directory. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/report.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/report.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- Curly double quotes that the source renders (U+201C and U+201D) are written as straight double quotes so that names and values can be copied.

## Related

- [local-db](./local-db.md)
- [local-db-connect](./local-db-connect.md)
- [local-db-dump](./local-db-dump.md)
- [local-db-inspect](./local-db-inspect.md)
- [local-db-lint](./local-db-lint.md)
- [local-db-query](./local-db-query.md)
- [local-db-token](./local-db-token.md)
