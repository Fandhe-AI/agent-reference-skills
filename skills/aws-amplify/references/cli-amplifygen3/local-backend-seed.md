---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/seed.html
---

# seed

## Signature / Usage

### Description

Run seed (data) SQL against the local development stack started by `aws amplifygen3 local run`. Unlike migrations, seeds are data, not schema history: they are NOT recorded in the migration history and are re-runnable. Reads seed.sql from the current directory by default (override with `--file`) and applies it via POST /mgmt/seed. This command is local-only; to seed a cloud environment, use `aws amplifygen3 backend seed`.

### Synopsis

```
  seed
[--file <value>]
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
| `--file` | string | — | Seed SQL file to apply, relative to the current directory. Defaults to seed.sql. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/seed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/seed.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [local-backend](./local-backend.md)
- [local-backend-add](./local-backend-add.md)
- [local-backend-user](./local-backend-user.md)
