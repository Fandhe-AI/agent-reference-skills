---
source: https://docs.aws.amazon.com/cli/latest/reference/resiliencehubv2/wait/index.html
---

# aws resiliencehubv2 wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### failure-mode-assessment-success

Wait until a failure mode assessment completes successfully It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 5 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/resiliencehubv2-2026-02-17/ListFailureModeAssessments)

`failure-mode-assessment-success` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `assessmentSummaries`

#### Synopsis

```
  failure-mode-assessment-success
--service-arn <value>
[--assessment-statuses <value>]
[--started-after <value>]
[--ended-before <value>]
[--sort-by <value>]
[--sort-order <value>]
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

### report-succeeded

Wait until report generation succeeds It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 5 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/resiliencehubv2-2026-02-17/ListReports)

`report-succeeded` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `reportGenerationResults`

#### Synopsis

```
  report-succeeded
[--service-arn <value>]
[--report-type <value>]
[--test-run-id <value>]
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

### service-assessment-completed

Wait until a service assessment completes successfully It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 5 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/resiliencehubv2-2026-02-17/GetService)

#### Synopsis

```
  service-assessment-completed
--service-arn <value>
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

### service-resource-discovery-completed

Wait until service resource discovery completes It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 5 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/resiliencehubv2-2026-02-17/GetService)

#### Synopsis

```
  service-resource-discovery-completed
--service-arn <value>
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

### failure-mode-assessment-success

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--service-arn` | string | yes | ARN identifier.<br>Constraints:<br>- min: `31`<br>- pattern: `arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}` |
| `--assessment-statuses` | list | no | Specifies the assessment statuses to include in the results.<br>Constraints:<br>- min: `0`<br>- max: `5`<br>(string)<br>Possible values:<br>- `NOT_STARTED`<br>- `PENDING`<br>- `IN_PROGRESS`<br>- `FAILED`<br>- `SUCCESS`<br>Syntax:<br>`"string" "string" ...` |
| `--started-after` | timestamp | no | Specifies that only assessments that started at or after this timestamp appear in the results. |
| `--ended-before` | timestamp | no | Specifies that only assessments that ended at or before this timestamp appear in the results. |
| `--sort-by` | string | no | The field to use for sorting failure mode assessments.<br>Possible values:<br>- `STARTED_AT` |
| `--sort-order` | string | no | The sort order for results.<br>Possible values:<br>- `ASC`<br>- `DESC` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `1`<br>- max: `100` |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### report-succeeded

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--service-arn` | string | no | Optional. If not provided, lists all reports owned by the account.<br>Constraints:<br>- min: `31`<br>- pattern: `arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}` |
| `--report-type` | string | no | Filter reports by type.<br>Possible values:<br>- `FAILURE_MODE`<br>- `TESTING` |
| `--test-run-id` | string | no | The unique identifier of a test run.<br>Constraints:<br>- min: `1` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `1`<br>- max: `100` |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### service-assessment-completed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--service-arn` | string | yes | ARN identifier.<br>Constraints:<br>- min: `31`<br>- pattern: `arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}` |

### service-resource-discovery-completed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--service-arn` | string | yes | ARN identifier.<br>Constraints:<br>- min: `31`<br>- pattern: `arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/resiliencehubv2/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/resiliencehubv2/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/resiliencehubv2/wait/failure-mode-assessment-success.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/resiliencehubv2/wait/failure-mode-assessment-success.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/resiliencehubv2/wait/report-succeeded.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/resiliencehubv2/wait/report-succeeded.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/resiliencehubv2/wait/service-assessment-completed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/resiliencehubv2/wait/service-assessment-completed.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/resiliencehubv2/wait/service-resource-discovery-completed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/resiliencehubv2/wait/service-resource-discovery-completed.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/resiliencehubv2/2026-02-17/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
