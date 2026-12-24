---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/report.html
---

# report

## Signature / Usage

### Description

Run every read-only Postgres diagnostic against the backend database and write one \<name>.csv per diagnostic into `--output-dir` (default: current directory). On a database without the pg_stat_statements extension, calls and outliers are skipped with a warning (listed under "skipped" in JSON) and the report still succeeds. Any other failed diagnostic fails the report before it writes a CSV. Targets the branch of `--env` (preview by default), `--deployment-id` or `--branch-arn`. Connects through the branch’s Postgres relay with an AWS Sign-In token as the password. Runs psql in a container from the local backend image, as the `aws amplifygen3 local db` commands do, so it needs Docker running and no PostgreSQL client on this machine.

### Synopsis

```
  report
[--app <value>]
[--env <value>]
[--branch-arn <value>]
[--deployment-id <value>]
[--psql <value>]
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
| `--app` | string | — | App name. If omitted, the name is read from amplify.jsonc in the current directory, then package.json, then the current directory name. Shorthand: -a. |
| `--env` | string | — | Environment whose backend database to use. Defaults to preview. Shorthand: -e. |
| `--branch-arn` | string | — | Target this branch ARN directly (`arn:aws:amplifygen3:<region>:<account>:app/<app>/environment/<env>/branch/<name>`), skipping `--app`/`--env` resolution. `aws amplifygen3 branch get` shows a branch ARN. |
| `--deployment-id` | string | — | Target the branch this deployment ran against, rather than the environment’s branch. Useful once an environment holds more than one branch, which `backend restore` creates. It must be a deployment of the `--env` environment; an ID of another environment fails with a not-found error. Shorthand: -d. |
| `--psql` | string | — | Run this psql 16+ on this machine instead of the one in the local backend image (also AWS_AMPLIFY_PSQL_BIN). |
| `--output-dir` | string | — | Directory to write the CSV files into. Created if missing. Defaults to the current directory. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/report.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/report.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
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
- [db-query](./db-query.md)
- [db-token](./db-token.md)
