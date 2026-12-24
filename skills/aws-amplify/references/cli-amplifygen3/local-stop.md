---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/stop.html
---

# stop

## Signature / Usage

### Description

Stop the local development stack and the frontend dev server that `aws amplifygen3 local run` started, with everything the dev server spawned. It says which it stopped, the dev server by its process ID and port. Data persists in the named Docker volumes – use `aws amplifygen3 local run` to restart, or `aws amplifygen3 local destroy` to wipe it.

### Synopsis

```
  stop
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

### Options

*None*

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/stop.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/stop.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.

## Related

- [local](./local.md)
- [local-backend](./local-backend.md)
- [local-db](./local-db.md)
- [local-destroy](./local-destroy.md)
- [local-gen-types](./local-gen-types.md)
- [local-init](./local-init.md)
- [local-logs](./local-logs.md)
- [local-migration](./local-migration.md)
- [local-reset](./local-reset.md)
- [local-run](./local-run.md)
- [local-status](./local-status.md)
