---
source: https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/index.html
---

# aws neptune-graph wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### export-task-cancelled

Wait until Export Task is Cancelled It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/neptune-graph-2023-11-29/GetExportTask)

#### Synopsis

```
  export-task-cancelled
--task-identifier <value>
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

### export-task-successful

Wait until Export Task is Successful It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 480 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/neptune-graph-2023-11-29/GetExportTask)

#### Synopsis

```
  export-task-successful
--task-identifier <value>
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

### graph-available

Wait until Graph is Available It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 480 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/neptune-graph-2023-11-29/GetGraph)

#### Synopsis

```
  graph-available
--graph-identifier <value>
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

### graph-deleted

Wait until Graph is Deleted It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/neptune-graph-2023-11-29/GetGraph)

#### Synopsis

```
  graph-deleted
--graph-identifier <value>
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

### graph-snapshot-available

Wait until GraphSnapshot is Available It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 120 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/neptune-graph-2023-11-29/GetGraphSnapshot)

#### Synopsis

```
  graph-snapshot-available
--snapshot-identifier <value>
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

### graph-snapshot-deleted

Wait until GraphSnapshot is Deleted It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/neptune-graph-2023-11-29/GetGraphSnapshot)

#### Synopsis

```
  graph-snapshot-deleted
--snapshot-identifier <value>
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

### graph-stopped

Wait until Graph is Stopped It will poll every 20 seconds until a successful state has been reached. This will exit with a return code of 255 after 90 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/neptune-graph-2023-11-29/GetGraph)

#### Synopsis

```
  graph-stopped
--graph-identifier <value>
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

### import-task-cancelled

Wait until Import Task is Cancelled It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/neptune-graph-2023-11-29/GetImportTask)

#### Synopsis

```
  import-task-cancelled
--task-identifier <value>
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

### import-task-successful

Wait until Import Task is Successful It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 480 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/neptune-graph-2023-11-29/GetImportTask)

#### Synopsis

```
  import-task-successful
--task-identifier <value>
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

### private-graph-endpoint-available

Wait until PrivateGraphEndpoint is Available It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 180 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/neptune-graph-2023-11-29/GetPrivateGraphEndpoint)

#### Synopsis

```
  private-graph-endpoint-available
--graph-identifier <value>
--vpc-id <value>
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

### private-graph-endpoint-deleted

Wait until PrivateGraphEndpoint is Deleted It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 180 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/neptune-graph-2023-11-29/GetPrivateGraphEndpoint)

#### Synopsis

```
  private-graph-endpoint-deleted
--graph-identifier <value>
--vpc-id <value>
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

### export-task-cancelled

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--task-identifier` | string | yes | The unique identifier of the export task.<br>Constraints:<br>- pattern: `t-[a-z0-9]{10}` |

### export-task-successful

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--task-identifier` | string | yes | The unique identifier of the export task.<br>Constraints:<br>- pattern: `t-[a-z0-9]{10}` |

### graph-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--graph-identifier` | string | yes | The unique identifier of the Neptune Analytics graph.<br>Constraints:<br>- pattern: `g-[a-z0-9]{10}` |

### graph-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--graph-identifier` | string | yes | The unique identifier of the Neptune Analytics graph.<br>Constraints:<br>- pattern: `g-[a-z0-9]{10}` |

### graph-snapshot-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--snapshot-identifier` | string | yes | The ID of the snapshot to retrieve.<br>Constraints:<br>- pattern: `gs-[a-z0-9]{10}` |

### graph-snapshot-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--snapshot-identifier` | string | yes | The ID of the snapshot to retrieve.<br>Constraints:<br>- pattern: `gs-[a-z0-9]{10}` |

### graph-stopped

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--graph-identifier` | string | yes | The unique identifier of the Neptune Analytics graph.<br>Constraints:<br>- pattern: `g-[a-z0-9]{10}` |

### import-task-cancelled

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--task-identifier` | string | yes | The unique identifier of the import task.<br>Constraints:<br>- pattern: `t-[a-z0-9]{10}` |

### import-task-successful

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--task-identifier` | string | yes | The unique identifier of the import task.<br>Constraints:<br>- pattern: `t-[a-z0-9]{10}` |

### private-graph-endpoint-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--graph-identifier` | string | yes | The unique identifier of the Neptune Analytics graph.<br>Constraints:<br>- pattern: `g-[a-z0-9]{10}` |
| `--vpc-id` | string | yes | The ID of the VPC where the private endpoint is located.<br>Constraints:<br>- pattern: `vpc-[a-z0-9]+` |

### private-graph-endpoint-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--graph-identifier` | string | yes | The unique identifier of the Neptune Analytics graph.<br>Constraints:<br>- pattern: `g-[a-z0-9]{10}` |
| `--vpc-id` | string | yes | The ID of the VPC where the private endpoint is located.<br>Constraints:<br>- pattern: `vpc-[a-z0-9]+` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/export-task-cancelled.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/export-task-cancelled.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/export-task-successful.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/export-task-successful.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/graph-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/graph-available.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/graph-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/graph-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/graph-snapshot-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/graph-snapshot-available.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/graph-snapshot-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/graph-snapshot-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/graph-stopped.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/graph-stopped.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/import-task-cancelled.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/import-task-cancelled.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/import-task-successful.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/import-task-successful.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/private-graph-endpoint-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/private-graph-endpoint-available.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/private-graph-endpoint-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/wait/private-graph-endpoint-deleted.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/neptune-graph/2023-11-29/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
