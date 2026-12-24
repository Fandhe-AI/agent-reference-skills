---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/seed.html
---

# seed

## Signature / Usage

### Description

Run seed (data) SQL against the backend database of a cloud environment. Seeds are data, not schema history: they are not recorded in the migration history and are re-runnable. Reads seed.sql from the current directory by default (override with `--file`) and runs the whole file in one transaction, connecting through the branch’s Postgres relay with an AWS Sign-In token as the password. Runs psql in a container from the local backend image, as the `aws amplifygen3 local db` commands do, so it needs Docker running and no PostgreSQL client on this machine. To seed the local stack, use `aws amplifygen3 local backend seed`.

### Synopsis

```
  seed
[--app <value>]
[--env <value>]
[--branch-arn <value>]
[--deployment-id <value>]
[--file <value>]
[--psql <value>]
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
| `--env` | string | — | Environment whose backend to seed. Defaults to preview. Shorthand: -e. |
| `--branch-arn` | string | — | Target this branch ARN directly (`arn:aws:amplifygen3:<region>:<account>:app/<app>/environment/<env>/branch/<name>`), skipping `--app`/`--env` resolution. `aws amplifygen3 branch get` shows a branch ARN. |
| `--deployment-id` | string | — | Target the branch this deployment ran against, rather than the environment’s branch. Useful once an environment holds more than one branch, which `backend restore` creates. It must be a deployment of the `--env` environment; an ID of another environment fails with a not-found error. Shorthand: -d. |
| `--file` | string | — | Seed SQL file to apply, relative to the current directory. Defaults to seed.sql. |
| `--psql` | string | — | Run this psql 16+ on this machine instead of the one in the local backend image (also AWS_AMPLIFY_PSQL_BIN). |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/seed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/seed.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [backend](./backend.md)
- [backend-gen-types](./backend-gen-types.md)
- [backend-info](./backend-info.md)
- [backend-publishable-key](./backend-publishable-key.md)
- [backend-restore](./backend-restore.md)
- [backend-restore-window](./backend-restore-window.md)
- [backend-resume](./backend-resume.md)
- [backend-user](./backend-user.md)
