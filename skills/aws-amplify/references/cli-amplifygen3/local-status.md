---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/status.html
---

# status

## Signature / Usage

### Description

Show the current local app state: the local backend’s name (the app’s name and a hash of this checkout’s path), the local container status, the recorded endpoint, database URL and local console URL, and a per-subsystem health report (gateway, db, auth) when the container is running, plus whether the Mailpit mail catcher that captures local auth email is running: its web UI URL when it is, and when it is not, the backend.auth settings that sign-up or sign-in needs it for.

### Synopsis

```
  status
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

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/status.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/status.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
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
- [local-stop](./local-stop.md)
