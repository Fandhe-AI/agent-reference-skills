---
source: https://docs.aws.amazon.com/cli/latest/reference/history/show.html
---


# show

## Signature / Usage

### Description

Shows the various events related to running a specific CLI command. If this command is ran without any positional arguments, it will display the events for the last CLI command ran.

### Synopsis

```
  show
command_id <value>
[--include <value> [<value>...]]
[--exclude <value> [<value>...]]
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

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `command_id` | string | no | The ID of the CLI command to show. If this positional argument is omitted, it will show the last the CLI command ran. |
| `--include` | string | no | Specifies which events to **only** include when showing the CLI command. This argument is mutually exclusive with `--exclude`. |
| `--exclude` | string | no | Specifies which events to exclude when showing the CLI command. This argument is mutually exclusive with `--include`. |
| `--format` | string | no | See below. |

### `--format`

Specifies which format to use in showing the events for the specified CLI command. The following formats are supported:

> - detailed - This the default format. It prints out a detailed overview of the CLI command ran. It displays all of the key events in the command lifecycle where each important event has a title and its important values underneath. The events are ordered by timestamp and events of the same API call are associated together with the [`api_id`] notation where events that share the same `api_id` belong to the lifecycle of the same API call.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/history/show.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/history/show.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.

## Related

- [cli-high-level-commands](./README.md)
- [history-list](./history-list.md)
