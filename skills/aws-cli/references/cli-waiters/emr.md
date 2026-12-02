---
source: https://docs.aws.amazon.com/cli/latest/reference/emr/wait/index.html
---

# aws emr wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### cluster-running

Wait until JMESPath query Cluster.Status.State returns RUNNING when polling with `describe-cluster`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/elasticmapreduce-2009-03-31/DescribeCluster)

#### Synopsis

```
  cluster-running
--cluster-id <value>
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

### cluster-terminated

Wait until JMESPath query Cluster.Status.State returns TERMINATED when polling with `describe-cluster`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/elasticmapreduce-2009-03-31/DescribeCluster)

#### Synopsis

```
  cluster-terminated
--cluster-id <value>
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

### step-complete

Wait until JMESPath query Step.Status.State returns COMPLETED when polling with `describe-step`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/elasticmapreduce-2009-03-31/DescribeStep)

#### Synopsis

```
  step-complete
--cluster-id <value>
--step-id <value>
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

### cluster-running

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-id` | string | yes | The identifier of the cluster to describe.<br>Constraints:<br>- max: `256` |

### cluster-terminated

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-id` | string | yes | The identifier of the cluster to describe.<br>Constraints:<br>- max: `256` |

### step-complete

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-id` | string | yes | The identifier of the cluster with steps to describe.<br>Constraints:<br>- max: `256` |
| `--step-id` | string | yes | The identifier of the step to describe. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/emr/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/emr/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/emr/wait/cluster-running.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/emr/wait/cluster-running.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/emr/wait/cluster-terminated.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/emr/wait/cluster-terminated.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/emr/wait/step-complete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/emr/wait/step-complete.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/emr/2009-03-31/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
