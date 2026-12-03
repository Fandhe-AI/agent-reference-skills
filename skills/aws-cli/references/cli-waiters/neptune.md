---
source: https://docs.aws.amazon.com/cli/latest/reference/neptune/wait/index.html
---

# aws neptune wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### db-instance-available

Wait until JMESPath query DBInstances[].DBInstanceStatus returns available for all elements when polling with `describe-db-instances`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/neptune-2014-10-31/DescribeDBInstances)

`db-instance-available` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `DBInstances`

#### Synopsis

```
  db-instance-available
[--db-instance-identifier <value>]
[--filters <value>]
[--starting-token <value>]
[--page-size <value>]
[--max-items <value>]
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

### db-instance-deleted

Wait until JMESPath query DBInstances[].DBInstanceStatus returns deleted for all elements when polling with `describe-db-instances`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/neptune-2014-10-31/DescribeDBInstances)

`db-instance-deleted` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `DBInstances`

#### Synopsis

```
  db-instance-deleted
[--db-instance-identifier <value>]
[--filters <value>]
[--starting-token <value>]
[--page-size <value>]
[--max-items <value>]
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

### db-instance-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--db-instance-identifier` | string | no | The user-supplied instance identifier. If this parameter is specified, information from only the specific DB instance is returned. This parameter isn’t case-sensitive.<br>Constraints:<br>- If supplied, must match the identifier of an existing DBInstance. |
| `--filters` | list | no | A filter that specifies one or more DB instances to describe.<br>Supported filters:<br>- `db-cluster-id` - Accepts DB cluster identifiers and DB cluster Amazon Resource Names (ARNs). The results list will only include information about the DB instances associated with the DB clusters identified by these ARNs.<br>- `engine` - Accepts an engine name (such as `neptune` ), and restricts the results list to DB instances created by that engine.<br>For example, to invoke this API from the Amazon CLI and filter so that only Neptune DB instances are returned, you could use the following command:<br>(structure)<br>&nbsp;&nbsp;This type is not currently supported.<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;This parameter is not currently supported.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;This parameter is not currently supported.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### db-instance-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--db-instance-identifier` | string | no | The user-supplied instance identifier. If this parameter is specified, information from only the specific DB instance is returned. This parameter isn’t case-sensitive.<br>Constraints:<br>- If supplied, must match the identifier of an existing DBInstance. |
| `--filters` | list | no | A filter that specifies one or more DB instances to describe.<br>Supported filters:<br>- `db-cluster-id` - Accepts DB cluster identifiers and DB cluster Amazon Resource Names (ARNs). The results list will only include information about the DB instances associated with the DB clusters identified by these ARNs.<br>- `engine` - Accepts an engine name (such as `neptune` ), and restricts the results list to DB instances created by that engine.<br>For example, to invoke this API from the Amazon CLI and filter so that only Neptune DB instances are returned, you could use the following command:<br>(structure)<br>&nbsp;&nbsp;This type is not currently supported.<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;This parameter is not currently supported.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;This parameter is not currently supported.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/neptune/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/neptune/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/neptune/wait/db-instance-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/neptune/wait/db-instance-available.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/neptune/wait/db-instance-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/neptune/wait/db-instance-deleted.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/neptune/2014-10-31/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
