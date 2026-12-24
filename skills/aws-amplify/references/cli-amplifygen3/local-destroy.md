---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/destroy.html
---

# destroy

## Signature / Usage

### Description

Stop the local development stack and permanently delete ALL local data: the local backend container and its data volume (the database), the Mailpit mail-catcher container with every email it caught, the network the two containers share, and any configuration-check container and network an interrupted `aws amplifygen3 local run` left behind. Project files (amplify.jsonc, amplify.local.json, migrations/, .secrets/) and downloaded images are kept. This is destructive: on a terminal it asks first, and answering no deletes nothing and exits 0. Where it cannot ask (not a terminal, or CI mode) it requires `--yes`; without it, it deletes nothing and fails with confirmation_required (exit 252), listing what would be removed.

### Synopsis

```
  destroy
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
| `--yes` | boolean | — | Skip the confirmation prompt and destroy the local stack immediately. Required when the command runs without a terminal, where there is no prompt to answer. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/destroy.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/destroy.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [local](./local.md)
- [local-backend](./local-backend.md)
- [local-db](./local-db.md)
- [local-gen-types](./local-gen-types.md)
- [local-init](./local-init.md)
- [local-logs](./local-logs.md)
- [local-migration](./local-migration.md)
- [local-reset](./local-reset.md)
- [local-run](./local-run.md)
- [local-status](./local-status.md)
- [local-stop](./local-stop.md)
