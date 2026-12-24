---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/token.html
---

# token

## Signature / Usage

### Description

Generate a short-lived password for the backend database and print the connection details so you can connect with your own psql or GUI client: an AWS Sign-In token, the password the branch’s Postgres relay takes. The token authenticates new connections until it expires; re-run for a fresh one. Prints a ready-to-run psql command, or with `--output` or `--query` the connection record (`--output` text `--query` uri prints the connection URL alone). The URL ends sslrootcert=system (the OS trust store), which needs libpq 16+; a client that reads sslrootcert as a file path, such as Node’s pg, fails on it, so give that client the record’s host, port, user, database and token, with TLS on. Targets the branch of `--env` (preview by default), `--deployment-id` or `--branch-arn`. Connects through the branch’s Postgres relay with an AWS Sign-In token as the password.

### Synopsis

```
  token
[--app <value>]
[--env <value>]
[--branch-arn <value>]
[--deployment-id <value>]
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

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/token.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/db/token.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [db-connect](./db-connect.md)
- [db-dump](./db-dump.md)
- [db-inspect](./db-inspect.md)
- [db-lint](./db-lint.md)
- [db-query](./db-query.md)
- [db-report](./db-report.md)
