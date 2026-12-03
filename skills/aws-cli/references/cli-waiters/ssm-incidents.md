---
source: https://docs.aws.amazon.com/cli/latest/reference/ssm-incidents/wait/index.html
---

# aws ssm-incidents wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### wait-for-replication-set-active

Wait for a replication set to become ACTIVE It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 5 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/ssm-incidents-2018-05-10/GetReplicationSet)

#### Synopsis

```
  wait-for-replication-set-active
--arn <value>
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

### wait-for-replication-set-deleted

Wait for a replication set to be deleted It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 5 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/ssm-incidents-2018-05-10/GetReplicationSet)

#### Synopsis

```
  wait-for-replication-set-deleted
--arn <value>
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

### wait-for-replication-set-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--arn` | string | yes | The Amazon Resource Name (ARN) of the replication set you want to retrieve.<br>Constraints:<br>- min: `0`<br>- max: `1000`<br>- pattern: `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` |

### wait-for-replication-set-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--arn` | string | yes | The Amazon Resource Name (ARN) of the replication set you want to retrieve.<br>Constraints:<br>- min: `0`<br>- max: `1000`<br>- pattern: `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/ssm-incidents/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ssm-incidents/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/ssm-incidents/wait/wait-for-replication-set-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ssm-incidents/wait/wait-for-replication-set-active.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/ssm-incidents/wait/wait-for-replication-set-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ssm-incidents/wait/wait-for-replication-set-deleted.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/ssm-incidents/2018-05-10/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
