---
source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/index.html
---

# aws dms wait (part 2 of 2)

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### replication-task-ready

Wait until DMS replication task is ready. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dms-2016-01-01/DescribeReplicationTasks)

`replication-task-ready` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `ReplicationTasks`

#### Synopsis

```
  replication-task-ready
[--filters <value>]
[--without-settings | --no-without-settings]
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

### replication-task-running

Wait until DMS replication task is running. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dms-2016-01-01/DescribeReplicationTasks)

`replication-task-running` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `ReplicationTasks`

#### Synopsis

```
  replication-task-running
[--filters <value>]
[--without-settings | --no-without-settings]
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

### replication-task-stopped

Wait until DMS replication task is stopped. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dms-2016-01-01/DescribeReplicationTasks)

`replication-task-stopped` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `ReplicationTasks`

#### Synopsis

```
  replication-task-stopped
[--filters <value>]
[--without-settings | --no-without-settings]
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

### test-connection-succeeds

Wait until testing connection succeeds. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dms-2016-01-01/DescribeConnections)

`test-connection-succeeds` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Connections`

#### Synopsis

```
  test-connection-succeeds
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

### replication-task-ready

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--filters` | list | no | Filters applied to replication tasks.<br>Valid filter names: replication-task-arn \| replication-task-id \| migration-type \| endpoint-arn \| replication-instance-arn<br>(structure)<br>&nbsp;&nbsp;Identifies the name and value of a filter object. This filter is used to limit the number and type of DMS objects that are returned for a particular `Describe*` call or similar operation. Filters are used as an optional parameter for certain API operations.<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter as specified for a `Describe*` or similar operation.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The filter value, which can specify one or more values used to narrow the returned results.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--without-settings` \| `--no-without-settings` | boolean | no | An option to set to avoid returning information about settings. Use this to reduce overhead when setting information is too large. To use this option, choose `true` ; otherwise, choose `false` (the default). |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### replication-task-running

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--filters` | list | no | Filters applied to replication tasks.<br>Valid filter names: replication-task-arn \| replication-task-id \| migration-type \| endpoint-arn \| replication-instance-arn<br>(structure)<br>&nbsp;&nbsp;Identifies the name and value of a filter object. This filter is used to limit the number and type of DMS objects that are returned for a particular `Describe*` call or similar operation. Filters are used as an optional parameter for certain API operations.<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter as specified for a `Describe*` or similar operation.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The filter value, which can specify one or more values used to narrow the returned results.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--without-settings` \| `--no-without-settings` | boolean | no | An option to set to avoid returning information about settings. Use this to reduce overhead when setting information is too large. To use this option, choose `true` ; otherwise, choose `false` (the default). |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### replication-task-stopped

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--filters` | list | no | Filters applied to replication tasks.<br>Valid filter names: replication-task-arn \| replication-task-id \| migration-type \| endpoint-arn \| replication-instance-arn<br>(structure)<br>&nbsp;&nbsp;Identifies the name and value of a filter object. This filter is used to limit the number and type of DMS objects that are returned for a particular `Describe*` call or similar operation. Filters are used as an optional parameter for certain API operations.<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter as specified for a `Describe*` or similar operation.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The filter value, which can specify one or more values used to narrow the returned results.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--without-settings` \| `--no-without-settings` | boolean | no | An option to set to avoid returning information about settings. Use this to reduce overhead when setting information is too large. To use this option, choose `true` ; otherwise, choose `false` (the default). |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### test-connection-succeeds

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--filters` | list | no | The filters applied to the connection.<br>Valid filter names: endpoint-arn \| replication-instance-arn<br>(structure)<br>&nbsp;&nbsp;Identifies the name and value of a filter object. This filter is used to limit the number and type of DMS objects that are returned for a particular `Describe*` call or similar operation. Filters are used as an optional parameter for certain API operations.<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter as specified for a `Describe*` or similar operation.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The filter value, which can specify one or more values used to narrow the returned results.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dms/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/replication-task-ready.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dms/wait/replication-task-ready.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/replication-task-running.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dms/wait/replication-task-running.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/replication-task-stopped.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dms/wait/replication-task-stopped.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/test-connection-succeeds.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dms/wait/test-connection-succeeds.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/dms/2016-01-01/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
