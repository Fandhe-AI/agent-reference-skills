---
source: https://docs.aws.amazon.com/cli/latest/reference/agent-registry-control/wait/index.html
---

# aws agent-registry-control wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### registry-ready

Wait until JMESPath query status returns READY when polling with `get-registry`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 5 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/agent-registry-control-2025-12-01/GetRegistry)

#### Synopsis

```
  registry-ready
--registry-id <value>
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

### registry-record-approved

Wait until JMESPath query status returns APPROVED when polling with `get-registry-record`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 5 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/agent-registry-control-2025-12-01/GetRegistryRecord)

#### Synopsis

```
  registry-record-approved
--registry-id <value>
--record-id <value>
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

### registry-ready

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--registry-id` | string | yes | The identifier of the registry to retrieve (ARN or ID)<br>Constraints:<br>- min: `1`<br>- max: `2048`<br>- pattern: `(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}` |

### registry-record-approved

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--registry-id` | string | yes | The identifier of the registry containing the record (ARN or ID)<br>Constraints:<br>- min: `1`<br>- max: `2048`<br>- pattern: `(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}` |
| `--record-id` | string | yes | The identifier of the registry record to retrieve (ARN or ID)<br>Constraints:<br>- min: `1`<br>- max: `2048`<br>- pattern: `(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/)?[a-zA-Z0-9]{12}` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/agent-registry-control/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/agent-registry-control/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/agent-registry-control/wait/registry-ready.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/agent-registry-control/wait/registry-ready.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/agent-registry-control/wait/registry-record-approved.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/agent-registry-control/wait/registry-record-approved.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/agent-registry-control/2025-12-01/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
