---
source: https://docs.aws.amazon.com/cli/latest/reference/dynamodb/wait/index.html
---

# aws dynamodb wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### bulk-operation-completed

Wait until a bulk operation is completed. It will poll every 20 seconds until a successful state has been reached. This will exit with a return code of 255 after 180 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dynamodb-2012-08-10/DescribeBulkOperation)

#### Synopsis

```
  bulk-operation-completed
--bulk-operation-arn <value>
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

### contributor-insights-enabled

Wait until JMESPath query ContributorInsightsStatus returns ENABLED when polling with `describe-contributor-insights`. It will poll every 20 seconds until a successful state has been reached. This will exit with a return code of 255 after 30 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dynamodb-2012-08-10/DescribeContributorInsights)

#### Synopsis

```
  contributor-insights-enabled
--table-name <value>
[--index-name <value>]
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

### export-completed

Wait until JMESPath query ExportDescription.ExportStatus returns COMPLETED when polling with `describe-export`. It will poll every 20 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dynamodb-2012-08-10/DescribeExport)

#### Synopsis

```
  export-completed
--export-arn <value>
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

### import-completed

Wait until JMESPath query ImportTableDescription.ImportStatus returns COMPLETED when polling with `describe-import`. It will poll every 20 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dynamodb-2012-08-10/DescribeImport)

#### Synopsis

```
  import-completed
--import-arn <value>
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

### kinesis-streaming-destination-active

Wait until JMESPath query KinesisDataStreamDestinations[].DestinationStatus returns ACTIVE for any element when polling with `describe-kinesis-streaming-destination`. It will poll every 20 seconds until a successful state has been reached. This will exit with a return code of 255 after 30 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dynamodb-2012-08-10/DescribeKinesisStreamingDestination)

#### Synopsis

```
  kinesis-streaming-destination-active
--table-name <value>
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

### table-exists

Wait until JMESPath query Table.TableStatus returns ACTIVE when polling with `describe-table`. It will poll every 20 seconds until a successful state has been reached. This will exit with a return code of 255 after 25 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dynamodb-2012-08-10/DescribeTable)

#### Synopsis

```
  table-exists
--table-name <value>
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

#### Examples

**To wait for the existence of a table**

The following `wait table-exists` example pauses and resumes only after it can confirm that the specified table exists.

```bash
aws dynamodb wait table-exists \
    --table-name MusicCollection
```

This command produces no output.

For more information, see [Basic Operations for Tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithTables.Basics.html) in the *Amazon DynamoDB Developer Guide*.

#### Output

None

### table-not-exists

Wait until ResourceNotFoundException is thrown when polling with `describe-table`. It will poll every 20 seconds until a successful state has been reached. This will exit with a return code of 255 after 25 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dynamodb-2012-08-10/DescribeTable)

#### Synopsis

```
  table-not-exists
--table-name <value>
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

### bulk-operation-completed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--bulk-operation-arn` | string | yes | The Amazon Resource Name (ARN) of the bulk operation to describe.<br>Constraints:<br>- min: `37`<br>- max: `1024` |

### contributor-insights-enabled

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--table-name` | string | yes | The name of the table to describe. You can also provide the Amazon Resource Name (ARN) of the table in this parameter.<br>Constraints:<br>- min: `1`<br>- max: `1024` |
| `--index-name` | string | no | The name of the global secondary index to describe, if applicable.<br>Constraints:<br>- min: `3`<br>- max: `255`<br>- pattern: `[a-zA-Z0-9_.-]+` |

### export-completed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--export-arn` | string | yes | The Amazon Resource Name (ARN) associated with the export.<br>Constraints:<br>- min: `37`<br>- max: `1024` |

### import-completed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--import-arn` | string | yes | The Amazon Resource Name (ARN) associated with the table you’re importing to.<br>Constraints:<br>- min: `37`<br>- max: `1024` |

### kinesis-streaming-destination-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--table-name` | string | yes | The name of the table being described. You can also provide the Amazon Resource Name (ARN) of the table in this parameter.<br>Constraints:<br>- min: `1`<br>- max: `1024` |

### table-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--table-name` | string | yes | The name of the table to describe. You can also provide the Amazon Resource Name (ARN) of the table in this parameter.<br>Constraints:<br>- min: `1`<br>- max: `1024` |

### table-not-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--table-name` | string | yes | The name of the table to describe. You can also provide the Amazon Resource Name (ARN) of the table in this parameter.<br>Constraints:<br>- min: `1`<br>- max: `1024` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/dynamodb/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dynamodb/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dynamodb/wait/bulk-operation-completed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dynamodb/wait/bulk-operation-completed.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dynamodb/wait/contributor-insights-enabled.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dynamodb/wait/contributor-insights-enabled.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dynamodb/wait/export-completed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dynamodb/wait/export-completed.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dynamodb/wait/import-completed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dynamodb/wait/import-completed.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dynamodb/wait/kinesis-streaming-destination-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dynamodb/wait/kinesis-streaming-destination-active.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dynamodb/wait/table-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dynamodb/wait/table-exists.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dynamodb/wait/table-not-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dynamodb/wait/table-not-exists.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/dynamodb/2012-08-10/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
