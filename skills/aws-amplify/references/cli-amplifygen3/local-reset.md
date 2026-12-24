---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/reset.html
---

# reset

## Signature / Usage

### Description

Drop ALL local data and replay the migrations from scratch against the local development stack: drops every object in the public schema and clears migration tracking, then replays every `migrations/*.sql`. It also clears the auth users (with their sessions) and pending verifications. This is destructive: on a terminal it asks first, and answering no changes nothing and exits 0. Where it cannot ask (not a terminal, or CI mode) it requires `--yes`; without it, it changes nothing and fails with confirmation_required (exit 252). With `--seed`, seed.sql is re-applied after the replay.

### Synopsis

```
  reset
[--seed]
[--yes]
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
| `--seed` | boolean | — | After replaying migrations, re-apply seed.sql from the current directory (if present). |
| `--yes` | boolean | — | Skip the confirmation prompt and reset the local data immediately. Required when the command runs without a terminal, where there is no prompt to answer. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/reset.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/reset.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [local](./local.md)
- [local-backend](./local-backend.md)
- [local-db](./local-db.md)
- [local-destroy](./local-destroy.md)
- [local-gen-types](./local-gen-types.md)
- [local-init](./local-init.md)
- [local-logs](./local-logs.md)
- [local-migration](./local-migration.md)
- [local-run](./local-run.md)
- [local-status](./local-status.md)
- [local-stop](./local-stop.md)
