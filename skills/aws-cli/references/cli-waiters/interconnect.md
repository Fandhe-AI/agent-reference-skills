---
source: https://docs.aws.amazon.com/cli/latest/reference/interconnect/wait/index.html
---

# aws interconnect wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### connection-available

Wait until JMESPath query connection.state returns available when polling with `get-connection`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 5 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/interconnect-2022-07-26/GetConnection)

#### Synopsis

```
  connection-available
--identifier <value>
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

### connection-deleted

Wait until JMESPath query connection.state returns deleted when polling with `get-connection`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 5 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/interconnect-2022-07-26/GetConnection)

#### Synopsis

```
  connection-deleted
--identifier <value>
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

### connection-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--identifier` | string | yes | The identifier of the requested  Connection<br>Constraints:<br>- min: `1`<br>- max: `32`<br>- pattern: `(mcc\|lmcc)-[a-z0-9]{8}` |

### connection-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--identifier` | string | yes | The identifier of the requested  Connection<br>Constraints:<br>- min: `1`<br>- max: `32`<br>- pattern: `(mcc\|lmcc)-[a-z0-9]{8}` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/interconnect/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/interconnect/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/interconnect/wait/connection-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/interconnect/wait/connection-available.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/interconnect/wait/connection-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/interconnect/wait/connection-deleted.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/interconnect/2022-07-26/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
