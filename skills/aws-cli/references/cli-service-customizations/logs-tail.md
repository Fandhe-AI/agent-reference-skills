---
source: https://docs.aws.amazon.com/cli/latest/reference/logs/tail.html
---

# tail

## Signature / Usage

### Description

Tails the logs for a CloudWatch Logs group. By default, the command returns logs from all associated CloudWatch Logs streams during the past ten minutes. Note that there is no guarantee for exact timestamp ordering of logs.

### Synopsis

```
  tail
group_name <value>
[--since <value>]
[--follow]
[--format <value>]
[--filter-pattern <value>]
[--log-stream-names <value> [<value>...]]
[--log-stream-name-prefix <value>]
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

`group_name` (string)
The name of the CloudWatch Logs group.

`--since` (string)
From what time to begin displaying logs. By default, logs will be displayed starting from ten minutes in the past. The value provided can be an ISO 8601 timestamp or a relative time. For relative times, provide a number and a single unit. Supported units include:

> - `s` - seconds
> - `m` - minutes
> - `h` - hours
> - `d` - days
> - `w` - weeks

> For example, a value of `5m` would indicate to display logs starting five minutes in the past. Note that multiple units are **not** supported (i.e. `5h30m`)

`--follow` (boolean)
Whether to continuously poll for new logs. By default, the command will exit once there are no more logs to display. To exit from this mode, use Control-C.

`--format` (string)
The format to display the logs. The following formats are supported:

> - detailed - This the default format. It prints out the timestamp with millisecond precision and timezones, the log stream name, and the log message.
> - short - A shortened format. It prints out the a shortened timestamp and the log message.
> - json - Pretty print any messages that are entirely JSON.

`--filter-pattern` (string)
The filter pattern to use. See [Filter and Pattern Syntax](http://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/FilterAndPatternSyntax.html) for details. If not provided, all the events are matched

`--log-stream-names` (string)
The list of stream names to filter logs by. This parameter cannot be specified when `--log-stream-name-prefix` is also specified.

`--log-stream-name-prefix` (string)
The prefix to filter logs by. Only events from log streams with names beginning with this prefix will be returned. This parameter cannot be specified when `log-stream-names` is also specified.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/logs/tail.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/logs/tail.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.

## Related

- [cli-service-customizations](./README.md)
- [lightsail-push-container-image](./lightsail-push-container-image.md)
