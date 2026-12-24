---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/inspect.html
---

# inspect

## Signature / Usage

### Description

Run one read-only Postgres diagnostic against the backend database and render its rows. Choose the diagnostic with the positional name (db-stats, bloat, blocking, calls, index-stats, locks, long-running-queries, outliers, replication-slots, role-stats, table-stats, vacuum-stats, traffic-profile). Some diagnostics (calls, outliers) require the pg_stat_statements extension. Use `aws amplifygen3 db report` to run every diagnostic at once. Without a name, the command lists the diagnostics to pick from; in CI (CI=true) you must pass one. Targets the branch of `--env` (preview by default), `--deployment-id` or `--branch-arn`. Connects through the branch’s Postgres relay with an AWS Sign-In token as the password. Runs psql in a container from the local backend image, as the `aws amplifygen3 local db` commands do, so it needs Docker running and no PostgreSQL client on this machine.

### Synopsis

```
  inspect
[--app <value>]
[--env <value>]
[--branch-arn <value>]
[--deployment-id <value>]
[--psql <value>]
[<name>]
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
| `name` | string | — | The diagnostic to run. If omitted, the command lists the diagnostics to pick from; in CI (CI=true) you must pass it.<br>• `db-stats`<br>• `bloat`<br>• `blocking`<br>• `calls`<br>• `index-stats`<br>• `locks`<br>• `long-running-queries`<br>• `outliers`<br>• `replication-slots`<br>• `role-stats`<br>• `table-stats`<br>• `vacuum-stats`<br>• `traffic-profile` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/inspect.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/inspect.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [db-connect](./db-connect.md)
- [db-dump](./db-dump.md)
- [db-lint](./db-lint.md)
- [db-query](./db-query.md)
- [db-report](./db-report.md)
- [db-token](./db-token.md)
