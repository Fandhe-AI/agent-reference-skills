---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/query.html
---

# query

## Signature / Usage

### Description

Run a SQL statement against the backend database and render the result set. Provide the SQL as a positional argument or read it from a file with `--file`. Prints a table; with `--output` or `--query`, prints the rows in the `--output` format (JSON by default), filtered by `--query`. Targets the branch of `--env` (preview by default), `--deployment-id` or `--branch-arn`. Connects through the branch’s Postgres relay with an AWS Sign-In token as the password. Runs psql in a container from the local backend image, as the `aws amplifygen3 local db` commands do, so it needs Docker running and no PostgreSQL client on this machine. Nothing on this machine is mounted into the container, so a \\copy, \\i, \\o or \\g naming a file is refused: read a file through COPY table_name FROM STDIN (or \\copy table_name from stdin) and a redirect, or pass `--psql`. Standard input reaches psql only for SQL that can read it: SQL that names stdin (COPY … FROM STDIN) or a psql meta-command such as \\copy. Other SQL leaves it unread, so a script fed by a heredoc or a shell loop keeps its remaining lines. With neither SQL nor `--file`, the command prompts for the SQL when standard input is a terminal and CI is not set.

### Synopsis

```
  query
[--app <value>]
[--env <value>]
[--branch-arn <value>]
[--deployment-id <value>]
[--psql <value>]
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
| `--app` | string | — | App name. If omitted, the name is read from amplify.jsonc in the current directory, then package.json, then the current directory name. Shorthand: -a. |
| `--env` | string | — | Environment whose backend database to use. Defaults to preview. Shorthand: -e. |
| `--branch-arn` | string | — | Target this branch ARN directly (`arn:aws:amplifygen3:<region>:<account>:app/<app>/environment/<env>/branch/<name>`), skipping `--app`/`--env` resolution. `aws amplifygen3 branch get` shows a branch ARN. |
| `--deployment-id` | string | — | Target the branch this deployment ran against, rather than the environment’s branch. Useful once an environment holds more than one branch, which `backend restore` creates. It must be a deployment of the `--env` environment; an ID of another environment fails with a not-found error. Shorthand: -d. |
| `--psql` | string | — | Run this psql 16+ on this machine instead of the one in the local backend image (also AWS_AMPLIFY_PSQL_BIN). |
| `sql` | string | — | The SQL statement to run. If omitted, provide the SQL with `--file`. |
| `--file` | string | — | Path to a .sql file to run when no inline SQL is given. It runs as inline SQL does. |
| `--all-results` | boolean | — | Print every result of SQL that holds several statements. With `--output` or `--query` (and for a local command, when the output is piped), prints one entry per result in order: {"result", "columns", "rows", "rowCount"} for a result set, {"result", "command"} (plus "rowCount" when the command reports one) for a statement that returns no rows, such as BEGIN or INSERT. Without it, that output holds the rows of the one result set the SQL returned, and the command fails when it returned more than one. The table printed on a terminal always shows every result. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/query.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/query.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- Curly double quotes that the source renders (U+201C and U+201D) are written as straight double quotes so that names and values can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [db-connect](./db-connect.md)
- [db-dump](./db-dump.md)
- [db-inspect](./db-inspect.md)
- [db-lint](./db-lint.md)
- [db-report](./db-report.md)
- [db-token](./db-token.md)
