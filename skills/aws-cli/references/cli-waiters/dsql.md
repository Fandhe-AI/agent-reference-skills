---
source: https://docs.aws.amazon.com/cli/latest/reference/dsql/wait/index.html
---

# aws dsql wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### cluster-active

Wait until a Cluster is ACTIVE It will poll every 2 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dsql-2018-05-10/GetCluster)

#### Synopsis

```
  cluster-active
--identifier <value>
[--include-deleted | --no-include-deleted]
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

### cluster-not-exists

Wait until a Cluster is gone It will poll every 2 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dsql-2018-05-10/GetCluster)

#### Synopsis

```
  cluster-not-exists
--identifier <value>
[--include-deleted | --no-include-deleted]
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

### stream-active

Wait until a Stream is ACTIVE It will poll every 2 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dsql-2018-05-10/GetStream)

#### Synopsis

```
  stream-active
--cluster-identifier <value>
--stream-identifier <value>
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

### stream-not-exists

Wait until a Stream is gone It will poll every 2 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dsql-2018-05-10/GetStream)

#### Synopsis

```
  stream-not-exists
--cluster-identifier <value>
--stream-identifier <value>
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

### cluster-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--identifier` | string | yes | The ID of the cluster to retrieve.<br>Constraints:<br>- pattern: `[a-z0-9]{26}` |
| `--include-deleted` \| `--no-include-deleted` | boolean | no | Specifies whether to return a deleted cluster that you can still recover. If `true` , a deleted cluster is returned with the status `DELETED` until its `recoverableUntil` time. If you omit this parameter or specify `false` , a deleted cluster isn’t found. |

### cluster-not-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--identifier` | string | yes | The ID of the cluster to retrieve.<br>Constraints:<br>- pattern: `[a-z0-9]{26}` |
| `--include-deleted` \| `--no-include-deleted` | boolean | no | Specifies whether to return a deleted cluster that you can still recover. If `true` , a deleted cluster is returned with the status `DELETED` until its `recoverableUntil` time. If you omit this parameter or specify `false` , a deleted cluster isn’t found. |

### stream-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-identifier` | string | yes | The ID of the cluster containing the stream to retrieve.<br>Constraints:<br>- pattern: `[a-z0-9]{26}` |
| `--stream-identifier` | string | yes | The ID of the stream to retrieve.<br>Constraints:<br>- pattern: `[a-z0-9]{26}` |

### stream-not-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-identifier` | string | yes | The ID of the cluster containing the stream to retrieve.<br>Constraints:<br>- pattern: `[a-z0-9]{26}` |
| `--stream-identifier` | string | yes | The ID of the stream to retrieve.<br>Constraints:<br>- pattern: `[a-z0-9]{26}` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/dsql/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dsql/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-23)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dsql/wait/cluster-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dsql/wait/cluster-active.md; retrieved 2026-12-23)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dsql/wait/cluster-not-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dsql/wait/cluster-not-exists.md; retrieved 2026-12-23)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dsql/wait/stream-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dsql/wait/stream-active.md; retrieved 2026-12-23)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dsql/wait/stream-not-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dsql/wait/stream-not-exists.md; retrieved 2026-12-23)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.45.7 (`botocore/data/dsql/2018-05-10/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
