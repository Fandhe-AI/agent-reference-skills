---
source: https://docs.aws.amazon.com/cli/latest/reference/elasticbeanstalk/wait/index.html
---

# aws elasticbeanstalk wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### environment-exists

Wait until JMESPath query Environments[].Status returns Ready for all elements when polling with `describe-environments`. It will poll every 20 seconds until a successful state has been reached. This will exit with a return code of 255 after 20 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/elasticbeanstalk-2010-12-01/DescribeEnvironments)

`environment-exists` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Environments`

#### Synopsis

```
  environment-exists
[--application-name <value>]
[--version-label <value>]
[--environment-ids <value>]
[--environment-names <value>]
[--include-deleted | --no-include-deleted]
[--included-deleted-back-to <value>]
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

### environment-terminated

Wait until JMESPath query Environments[].Status returns Terminated for all elements when polling with `describe-environments`. It will poll every 20 seconds until a successful state has been reached. This will exit with a return code of 255 after 20 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/elasticbeanstalk-2010-12-01/DescribeEnvironments)

`environment-terminated` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Environments`

#### Synopsis

```
  environment-terminated
[--application-name <value>]
[--version-label <value>]
[--environment-ids <value>]
[--environment-names <value>]
[--include-deleted | --no-include-deleted]
[--included-deleted-back-to <value>]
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

### environment-updated

Wait until JMESPath query Environments[].Status returns Ready for all elements when polling with `describe-environments`. It will poll every 20 seconds until a successful state has been reached. This will exit with a return code of 255 after 20 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/elasticbeanstalk-2010-12-01/DescribeEnvironments)

`environment-updated` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Environments`

#### Synopsis

```
  environment-updated
[--application-name <value>]
[--version-label <value>]
[--environment-ids <value>]
[--environment-names <value>]
[--include-deleted | --no-include-deleted]
[--included-deleted-back-to <value>]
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

### environment-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--application-name` | string | no | If specified, Elastic Beanstalk restricts the returned descriptions to include only those that are associated with this application.<br>Constraints:<br>- min: `1`<br>- max: `100` |
| `--version-label` | string | no | If specified, Elastic Beanstalk restricts the returned descriptions to include only those that are associated with this application version.<br>Constraints:<br>- min: `1`<br>- max: `100` |
| `--environment-ids` | list | no | If specified, Elastic Beanstalk restricts the returned descriptions to include only those that have the specified IDs.<br>(string)<br>Syntax:<br>`"string" "string" ...` |
| `--environment-names` | list | no | If specified, Elastic Beanstalk restricts the returned descriptions to include only those that have the specified names.<br>(string)<br>Constraints:<br>- min: `4`<br>- max: `40`<br>Syntax:<br>`"string" "string" ...` |
| `--include-deleted` \| `--no-include-deleted` | boolean | no | Indicates whether to include deleted environments:<br>`true` : Environments that have been deleted after `IncludedDeletedBackTo` are displayed.<br>`false` : Do not include deleted environments. |
| `--included-deleted-back-to` | timestamp | no | If specified when `IncludeDeleted` is set to `true` , then environments deleted after this date are displayed. |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `1`<br>- max: `1000` |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### environment-terminated

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--application-name` | string | no | If specified, Elastic Beanstalk restricts the returned descriptions to include only those that are associated with this application.<br>Constraints:<br>- min: `1`<br>- max: `100` |
| `--version-label` | string | no | If specified, Elastic Beanstalk restricts the returned descriptions to include only those that are associated with this application version.<br>Constraints:<br>- min: `1`<br>- max: `100` |
| `--environment-ids` | list | no | If specified, Elastic Beanstalk restricts the returned descriptions to include only those that have the specified IDs.<br>(string)<br>Syntax:<br>`"string" "string" ...` |
| `--environment-names` | list | no | If specified, Elastic Beanstalk restricts the returned descriptions to include only those that have the specified names.<br>(string)<br>Constraints:<br>- min: `4`<br>- max: `40`<br>Syntax:<br>`"string" "string" ...` |
| `--include-deleted` \| `--no-include-deleted` | boolean | no | Indicates whether to include deleted environments:<br>`true` : Environments that have been deleted after `IncludedDeletedBackTo` are displayed.<br>`false` : Do not include deleted environments. |
| `--included-deleted-back-to` | timestamp | no | If specified when `IncludeDeleted` is set to `true` , then environments deleted after this date are displayed. |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `1`<br>- max: `1000` |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### environment-updated

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--application-name` | string | no | If specified, Elastic Beanstalk restricts the returned descriptions to include only those that are associated with this application.<br>Constraints:<br>- min: `1`<br>- max: `100` |
| `--version-label` | string | no | If specified, Elastic Beanstalk restricts the returned descriptions to include only those that are associated with this application version.<br>Constraints:<br>- min: `1`<br>- max: `100` |
| `--environment-ids` | list | no | If specified, Elastic Beanstalk restricts the returned descriptions to include only those that have the specified IDs.<br>(string)<br>Syntax:<br>`"string" "string" ...` |
| `--environment-names` | list | no | If specified, Elastic Beanstalk restricts the returned descriptions to include only those that have the specified names.<br>(string)<br>Constraints:<br>- min: `4`<br>- max: `40`<br>Syntax:<br>`"string" "string" ...` |
| `--include-deleted` \| `--no-include-deleted` | boolean | no | Indicates whether to include deleted environments:<br>`true` : Environments that have been deleted after `IncludedDeletedBackTo` are displayed.<br>`false` : Do not include deleted environments. |
| `--included-deleted-back-to` | timestamp | no | If specified when `IncludeDeleted` is set to `true` , then environments deleted after this date are displayed. |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `1`<br>- max: `1000` |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/elasticbeanstalk/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/elasticbeanstalk/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/elasticbeanstalk/wait/environment-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/elasticbeanstalk/wait/environment-exists.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/elasticbeanstalk/wait/environment-terminated.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/elasticbeanstalk/wait/environment-terminated.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/elasticbeanstalk/wait/environment-updated.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/elasticbeanstalk/wait/environment-updated.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/elasticbeanstalk/2010-12-01/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
