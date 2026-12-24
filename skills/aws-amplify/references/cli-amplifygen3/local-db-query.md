---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/query.html
---

# query

## Signature / Usage

### Description

Run a SQL statement against the local development stack’s Postgres database and render the result set. Provide the SQL as a positional argument or read it from a file with `--file`. Runs psql in the running stack’s container (Docker required). Prints a table on a terminal; with `--output` or `--query`, or when the output is piped, prints the rows in the `--output` format (JSON by default), filtered by `--query`. It logs in as amplify_admin, the login a deployed backend’s database uses, so what a deployed backend refuses is refused here too: creating a schema with a reserved name, creating an extension not on the allowed list, switching role, and reading the auth schema beyond the id, name, email, emailVerified and createdAt columns of auth."user". It can create schemas of its own and extensions on the allowed list.

### Synopsis

```
  query
[<sql>]
[--file <value>]
[--all-results]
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
| `sql` | string | — | The SQL statement to run. If omitted, provide the SQL with `--file`. |
| `--file` | string | — | Path to a .sql file to run when no inline SQL is given. It runs as inline SQL does. |
| `--all-results` | boolean | — | Print every result of SQL that holds several statements. With `--output` or `--query` (and for a local command, when the output is piped), prints one entry per result in order: {"result", "columns", "rows", "rowCount"} for a result set, {"result", "command"} (plus "rowCount" when the command reports one) for a statement that returns no rows, such as BEGIN or INSERT. Without it, that output holds the rows of the one result set the SQL returned, and the command fails when it returned more than one. The table printed on a terminal always shows every result. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/query.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/db/query.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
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
- [local-db-report](./local-db-report.md)
- [local-db-token](./local-db-token.md)
