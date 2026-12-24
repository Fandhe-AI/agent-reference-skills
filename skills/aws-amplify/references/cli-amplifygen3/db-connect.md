---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/connect.html
---

# connect

## Signature / Usage

### Description

Open an interactive psql shell against the backend database. Targets the branch of `--env` (preview by default), `--deployment-id` or `--branch-arn`. Connects through the branch’s Postgres relay with an AWS Sign-In token as the password. The relay checks amplifygen3:Connect on the branch. A missing or expired AWS sign-in fails when connect looks up the branch: run `aws login` (`aws sso login` for a profile that signs in through IAM Identity Center), then retry. Runs psql in a container from the local backend image, as the `aws amplifygen3 local db` commands do, so it needs Docker running and no PostgreSQL client on this machine. Nothing on this machine is mounted into the container, so file commands (\\i, \\o, \\copy with a file) and ~/.psqlrc act inside it; pass `--psql` to use a psql here for them. `--print` and `--service` NAME show or save the connection instead, and `--print` `--format` duckdb shows a DuckDB command that attaches the branch READ_ONLY on DuckDB’s side. To run SQL from a script use `aws amplifygen3 db query`, and for scriptable connection info `aws amplifygen3 db token`.

### Synopsis

```
  connect
[--app <value>]
[--env <value>]
[--branch-arn <value>]
[--deployment-id <value>]
[--psql <value>]
[--remote]
[--service <value>]
[--print]
[--format <value>]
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
| `--remote` | boolean | — | If a sign-in is needed, show the sign-in URL and read the authorization code you paste from it, instead of opening a local browser (as "aws login `--remote`"). For hosts reached over SSH. |
| `--service` | string | — | Write this connection as a pg_service.conf entry with this name (in $PGSERVICEFILE, else ~/.pg_service.conf) instead of running psql, so any libpq tool connects with service=NAME. |
| `--print` | boolean | — | Print the psql command, with the command that mints its password, instead of running it. |
| `--format` | string | — | With `--print`, the client the printed command runs: psql (the default), or duckdb, which attaches the branch as catalog "app" through DuckDB’s postgres extension. The attach is READ_ONLY, which DuckDB enforces on its side: the login is the same owner-level user as psql’s, so the database does not. Its libpq predates sslrootcert=system, so the attach verifies the server against a CA file: the profile’s ca_bundle when set, else the bundle the CLI trusts. DuckDB opens new connections as it needs them, and each one needs a token that has not expired, so run the command again after an hour.<br>• `psql`<br>• `duckdb` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/connect.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/connect.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- Curly double quotes that the source renders (U+201C and U+201D) are written as straight double quotes so that names and values can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [db-dump](./db-dump.md)
- [db-inspect](./db-inspect.md)
- [db-lint](./db-lint.md)
- [db-query](./db-query.md)
- [db-report](./db-report.md)
- [db-token](./db-token.md)
