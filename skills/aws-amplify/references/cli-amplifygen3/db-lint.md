---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/lint.html
---

# lint

## Signature / Usage

### Description

Type-check the backend database’s schema. Uses the plpgsql_check extension when installed to lint every plpgsql function; otherwise falls back to catalog smell checks (tables with no primary key, foreign keys with no covering index). Always runs row level security checks: RLS disabled on a table, policies on a table with RLS off, RLS on with no policy, tables and views anon and authenticated have no grant on, views that bypass RLS, functions with a mutable search_path, always-true write policies, and slow policy patterns. Use `--level` to set the minimum severity reported and `--fail-on` to exit non-zero when a finding at that severity is present (useful in CI). Targets the branch of `--env` (preview by default), `--deployment-id` or `--branch-arn`. Connects through the branch’s Postgres relay with an AWS Sign-In token as the password. Runs psql in a container from the local backend image, as the `aws amplifygen3 local db` commands do, so it needs Docker running and no PostgreSQL client on this machine.

### Synopsis

```
  lint
[--app <value>]
[--env <value>]
[--branch-arn <value>]
[--deployment-id <value>]
[--psql <value>]
[--schema <value>]
[--level <value>]
[--fail-on <value>]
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
| `--schema` | string | — | Schema to check. Repeatable, and accepts a comma-separated list. Defaults to "public". |
| `--level` | string | — | Minimum severity to report (error, warning, performance, notice, info). Defaults to "warning".<br>• `error`<br>• `warning`<br>• `performance`<br>• `notice`<br>• `info` |
| `--fail-on` | string | — | Exit non-zero when a reported finding is at or above this severity. Omitted by default (always exit 0 on a clean run).<br>• `error`<br>• `warning`<br>• `performance`<br>• `notice`<br>• `info` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/lint.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/lint.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- Curly double quotes that the source renders (U+201C and U+201D) are written as straight double quotes so that names and values can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [db-connect](./db-connect.md)
- [db-dump](./db-dump.md)
- [db-inspect](./db-inspect.md)
- [db-query](./db-query.md)
- [db-report](./db-report.md)
- [db-token](./db-token.md)
