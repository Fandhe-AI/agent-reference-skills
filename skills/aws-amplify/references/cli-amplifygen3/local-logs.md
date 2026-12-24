---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/logs.html
---

# logs

## Signature / Usage

### Description

Tail the local backend container’s logs via "docker logs". Use `--follow` to stream new lines (Ctrl-C to stop) and `--tail` to control how many lines of history to show. Use `--log-type` backend-access or database to read the backend’s request log or Postgres log instead, the same records the deployed backend delivers to CloudWatch.

### Synopsis

```
  logs
[--log-type <value>]
[--tail <value>]
[--follow]
[--request-id <value>]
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
| `--log-type` | string | — | Which log to read: `container` (the container’s own output), `backend-access` (one JSON line per request), or `database` (one JSON line per Postgres log line). Default: container.<br>• `container`<br>• `backend-access`<br>• `database` |
| `--tail` | string | — | Number of lines to show from the end (default: 100). For `backend-access` and `database`, continues into the rotated files when the current file has fewer lines; local history is limited to the few rotated files the backend keeps. |
| `--follow` | boolean | — | Follow log output (stream new lines). |
| `--request-id` | string | — | Show only the lines of the request with this ID. Requires `--log-type backend-access`; searches the current file and its rotated files. With `--follow`, then streams the request’s new lines. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/logs.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/logs.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- Curly double quotes that the source renders (U+201C and U+201D) are written as straight double quotes so that names and values can be copied.

## Related

- [local](./local.md)
- [local-backend](./local-backend.md)
- [local-db](./local-db.md)
- [local-destroy](./local-destroy.md)
- [local-gen-types](./local-gen-types.md)
- [local-init](./local-init.md)
- [local-migration](./local-migration.md)
- [local-reset](./local-reset.md)
- [local-run](./local-run.md)
- [local-status](./local-status.md)
- [local-stop](./local-stop.md)
