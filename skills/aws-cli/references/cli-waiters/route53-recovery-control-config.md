---
source: https://docs.aws.amazon.com/cli/latest/reference/route53-recovery-control-config/wait/index.html
---

# aws route53-recovery-control-config wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### cluster-created

Wait until a cluster is created It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 26 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/route53-recovery-control-config-2020-11-02/DescribeCluster)

#### Synopsis

```
  cluster-created
--cluster-arn <value>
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

### cluster-deleted

Wait for a cluster to be deleted It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 26 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/route53-recovery-control-config-2020-11-02/DescribeCluster)

#### Synopsis

```
  cluster-deleted
--cluster-arn <value>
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

### control-panel-created

Wait until a control panel is created It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 26 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/route53-recovery-control-config-2020-11-02/DescribeControlPanel)

#### Synopsis

```
  control-panel-created
--control-panel-arn <value>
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

### control-panel-deleted

Wait until a control panel is deleted It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 26 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/route53-recovery-control-config-2020-11-02/DescribeControlPanel)

#### Synopsis

```
  control-panel-deleted
--control-panel-arn <value>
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

### routing-control-created

Wait until a routing control is created It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 26 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/route53-recovery-control-config-2020-11-02/DescribeRoutingControl)

#### Synopsis

```
  routing-control-created
--routing-control-arn <value>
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

### routing-control-deleted

Wait for a routing control to be deleted It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 26 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/route53-recovery-control-config-2020-11-02/DescribeRoutingControl)

#### Synopsis

```
  routing-control-deleted
--routing-control-arn <value>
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

### cluster-created

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-arn` | string | yes | The Amazon Resource Name (ARN) of the cluster. |

### cluster-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-arn` | string | yes | The Amazon Resource Name (ARN) of the cluster. |

### control-panel-created

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--control-panel-arn` | string | yes | The Amazon Resource Name (ARN) of the control panel. |

### control-panel-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--control-panel-arn` | string | yes | The Amazon Resource Name (ARN) of the control panel. |

### routing-control-created

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--routing-control-arn` | string | yes | The Amazon Resource Name (ARN) of the routing control. |

### routing-control-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--routing-control-arn` | string | yes | The Amazon Resource Name (ARN) of the routing control. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/route53-recovery-control-config/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/route53-recovery-control-config/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53-recovery-control-config/wait/cluster-created.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/route53-recovery-control-config/wait/cluster-created.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53-recovery-control-config/wait/cluster-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/route53-recovery-control-config/wait/cluster-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53-recovery-control-config/wait/control-panel-created.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/route53-recovery-control-config/wait/control-panel-created.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53-recovery-control-config/wait/control-panel-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/route53-recovery-control-config/wait/control-panel-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53-recovery-control-config/wait/routing-control-created.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/route53-recovery-control-config/wait/routing-control-created.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53-recovery-control-config/wait/routing-control-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/route53-recovery-control-config/wait/routing-control-deleted.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/route53-recovery-control-config/2020-11-02/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
