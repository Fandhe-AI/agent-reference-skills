---
source: https://docs.aws.amazon.com/cli/latest/reference/transfer/wait/index.html
---

# aws transfer wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### server-offline

Wait until JMESPath query Server.State returns OFFLINE when polling with `describe-server`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 120 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/transfer-2018-11-05/DescribeServer)

#### Synopsis

```
  server-offline
--server-id <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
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

#### Output

None

### server-online

Wait until JMESPath query Server.State returns ONLINE when polling with `describe-server`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 120 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/transfer-2018-11-05/DescribeServer)

#### Synopsis

```
  server-online
--server-id <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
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

#### Output

None

## Options / Props

### server-offline

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--server-id` | string | yes | A system-assigned unique identifier for a server.<br>Constraints:<br>- min: `19`<br>- max: `19`<br>- pattern: `s-([0-9a-f]{17})` |

### server-online

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--server-id` | string | yes | A system-assigned unique identifier for a server.<br>Constraints:<br>- min: `19`<br>- max: `19`<br>- pattern: `s-([0-9a-f]{17})` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/transfer/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/transfer/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/transfer/wait/server-offline.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/transfer/wait/server-offline.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/transfer/wait/server-online.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/transfer/wait/server-online.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/transfer/2018-11-05/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
