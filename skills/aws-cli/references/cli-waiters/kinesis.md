---
source: https://docs.aws.amazon.com/cli/latest/reference/kinesis/wait/index.html
---

# aws kinesis wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### channel-active

Wait until JMESPath query ChannelDescription.ChannelStatus returns ACTIVE when polling with `describe-channel`. It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 18 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/kinesis-2013-12-02/DescribeChannel)

#### Synopsis

```
  channel-active
--channel-arn <value>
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

### stream-exists

Wait until JMESPath query StreamDescription.StreamStatus returns ACTIVE when polling with `describe-stream`. It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 18 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/kinesis-2013-12-02/DescribeStream)

`stream-exists` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `StreamDescription.Shards`

#### Synopsis

```
  stream-exists
[--stream-name <value>]
[--stream-arn <value>]
[--stream-id <value>]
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

### stream-not-exists

Wait until ResourceNotFoundException is thrown when polling with `describe-stream`. It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 18 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/kinesis-2013-12-02/DescribeStream)

`stream-not-exists` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `StreamDescription.Shards`

#### Synopsis

```
  stream-not-exists
[--stream-name <value>]
[--stream-arn <value>]
[--stream-id <value>]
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

### channel-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--channel-arn` | string | yes | The Amazon Resource Name (ARN) of the channel to describe.<br>Constraints:<br>- min: `1`<br>- max: `2048`<br>- pattern: `arn:aws.*:kinesis:.*:\d{12}:channel/\S+` |

### stream-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--stream-name` | string | no | The name of the stream to describe.<br>Constraints:<br>- min: `1`<br>- max: `128`<br>- pattern: `[a-zA-Z0-9_.-]+` |
| `--stream-arn` | string | no | The ARN of the stream.<br>Constraints:<br>- min: `1`<br>- max: `2048`<br>- pattern: `arn:aws.*:kinesis:.*:\d{12}:stream/\S+` |
| `--stream-id` | string | no | Not Implemented. Reserved for future use.<br>Constraints:<br>- min: `1`<br>- max: `24`<br>- pattern: `[a-z0-9]{20}-[a-z0-9]{3}` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `1`<br>- max: `10000` |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### stream-not-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--stream-name` | string | no | The name of the stream to describe.<br>Constraints:<br>- min: `1`<br>- max: `128`<br>- pattern: `[a-zA-Z0-9_.-]+` |
| `--stream-arn` | string | no | The ARN of the stream.<br>Constraints:<br>- min: `1`<br>- max: `2048`<br>- pattern: `arn:aws.*:kinesis:.*:\d{12}:stream/\S+` |
| `--stream-id` | string | no | Not Implemented. Reserved for future use.<br>Constraints:<br>- min: `1`<br>- max: `24`<br>- pattern: `[a-z0-9]{20}-[a-z0-9]{3}` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `1`<br>- max: `10000` |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/kinesis/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/kinesis/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/kinesis/wait/channel-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/kinesis/wait/channel-active.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/kinesis/wait/stream-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/kinesis/wait/stream-exists.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/kinesis/wait/stream-not-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/kinesis/wait/stream-not-exists.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/kinesis/2013-12-02/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
