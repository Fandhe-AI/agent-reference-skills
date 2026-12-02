---
source: https://docs.aws.amazon.com/cli/latest/reference/cloudwatch/wait/index.html
---

# aws cloudwatch wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### alarm-exists

Wait until JMESPath query length(MetricAlarms[]) > 0 returns True when polling with `describe-alarms`. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/monitoring-2010-08-01/DescribeAlarms)

`alarm-exists` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `MetricAlarms`, `CompositeAlarms`, `LogAlarms`

#### Synopsis

```
  alarm-exists
[--alarm-names <value>]
[--alarm-name-prefix <value>]
[--alarm-types <value>]
[--children-of-alarm-name <value>]
[--parents-of-alarm-name <value>]
[--state-value <value>]
[--action-prefix <value>]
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

#### Examples

**To wait until an alarm exists**

The following `wait alarm-exists` example pauses and resumes running only after it confirms that the specified CloudWatch alarm exists.

```bash
aws cloudwatch wait alarm-exists \
    --alarm-names demo
```

This command produces no output.

For more information, see [Using Amazon CloudWatch alarms](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Alarms.html) in the *Amazon CloudWatch User Guide*.

#### Output

None

### alarm-mute-rule-exists

Wait until 200 response is received when polling with `get-alarm-mute-rule`. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/monitoring-2010-08-01/GetAlarmMuteRule)

#### Synopsis

```
  alarm-mute-rule-exists
--alarm-mute-rule-name <value>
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

### composite-alarm-exists

Wait until JMESPath query length(CompositeAlarms[]) > 0 returns True when polling with `describe-alarms`. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/monitoring-2010-08-01/DescribeAlarms)

`composite-alarm-exists` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `MetricAlarms`, `CompositeAlarms`, `LogAlarms`

#### Synopsis

```
  composite-alarm-exists
[--alarm-names <value>]
[--alarm-name-prefix <value>]
[--alarm-types <value>]
[--children-of-alarm-name <value>]
[--parents-of-alarm-name <value>]
[--state-value <value>]
[--action-prefix <value>]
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

#### Examples

**To wait until a composite alarm exists**

The following `wait composite-alarm-exists` example pauses and resumes running only after it confirms that the specified CloudWatch alarm exists.

```bash
aws cloudwatch wait composite-alarm-exists \
    --alarm-names demo \
    --alarm-types CompositeAlarm
```

This command produces no output.

For more information, see [Composite alarms](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarm-combining.html) in the *Amazon CloudWatch User Guide*.

#### Output

None

### log-alarm-exists

Wait until JMESPath query length(LogAlarms[]) > 0 returns True when polling with `describe-alarms`. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/monitoring-2010-08-01/DescribeAlarms)

`log-alarm-exists` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `MetricAlarms`, `CompositeAlarms`, `LogAlarms`

#### Synopsis

```
  log-alarm-exists
[--alarm-names <value>]
[--alarm-name-prefix <value>]
[--alarm-types <value>]
[--children-of-alarm-name <value>]
[--parents-of-alarm-name <value>]
[--state-value <value>]
[--action-prefix <value>]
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

### alarm-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--alarm-names` | list | no | The names of the alarms to retrieve information about.<br>Constraints:<br>- max: `100`<br>(string)<br>Constraints:<br>- min: `1`<br>- max: `255`<br>Syntax:<br>`"string" "string" ...` |
| `--alarm-name-prefix` | string | no | An alarm name prefix. If you specify this parameter, you receive information about all alarms that have names that start with this prefix.<br>If this parameter is specified, you cannot specify `AlarmNames` .<br>Constraints:<br>- min: `1`<br>- max: `255` |
| `--alarm-types` | list | no | Use this parameter to specify whether you want the operation to return metric alarms, composite alarms, or log alarms. If you omit this parameter, only metric alarms are returned, even if composite alarms or log alarms exist in the account.<br>For example, if you omit this parameter or specify `MetricAlarm` , the operation returns only a list of metric alarms. It does not return any composite alarms or log alarms, even if they exist in the account.<br>If you specify `CompositeAlarm` , the operation returns only a list of composite alarms, and does not return any metric alarms or log alarms.<br>If you specify `LogAlarm` , the operation returns only a list of log alarms, and does not return any metric alarms or composite alarms.<br>(string)<br>Possible values:<br>- `CompositeAlarm`<br>- `MetricAlarm`<br>- `LogAlarm`<br>Syntax:<br>`"string" "string" ...` |
| `--children-of-alarm-name` | string | no | If you use this parameter and specify the name of a composite alarm, the operation returns information about the “children” alarms of the alarm you specify. These are the metric alarms and composite alarms referenced in the `AlarmRule` field of the composite alarm that you specify in `ChildrenOfAlarmName` . Information about the composite alarm that you name in `ChildrenOfAlarmName` is not returned.<br>If you specify `ChildrenOfAlarmName` , you cannot specify any other parameters in the request except for `MaxRecords` and `NextToken` . If you do so, you receive a validation error.<br>NOTE<br>Only the `Alarm Name` , `ARN` , `StateValue` (OK/ALARM/INSUFFICIENT_DATA), and `StateUpdatedTimestamp` information are returned by this operation when you use this parameter. To get complete information about these alarms, perform another `DescribeAlarms` operation and specify the parent alarm names in the `AlarmNames` parameter.<br>Constraints:<br>- min: `1`<br>- max: `255` |
| `--parents-of-alarm-name` | string | no | If you use this parameter and specify the name of a metric or composite alarm, the operation returns information about the “parent” alarms of the alarm you specify. These are the composite alarms that have `AlarmRule` parameters that reference the alarm named in `ParentsOfAlarmName` . Information about the alarm that you specify in `ParentsOfAlarmName` is not returned.<br>If you specify `ParentsOfAlarmName` , you cannot specify any other parameters in the request except for `MaxRecords` and `NextToken` . If you do so, you receive a validation error.<br>NOTE<br>Only the Alarm Name and ARN are returned by this operation when you use this parameter. To get complete information about these alarms, perform another `DescribeAlarms` operation and specify the parent alarm names in the `AlarmNames` parameter.<br>Constraints:<br>- min: `1`<br>- max: `255` |
| `--state-value` | string | no | Specify this parameter to receive information only about alarms that are currently in the state that you specify.<br>Possible values:<br>- `OK`<br>- `ALARM`<br>- `INSUFFICIENT_DATA` |
| `--action-prefix` | string | no | Use this parameter to filter the results of the operation to only those alarms that use a certain alarm action. For example, you could specify the ARN of an SNS topic to find all alarms that send notifications to that topic.<br>Constraints:<br>- min: `1`<br>- max: `1024` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `1`<br>- max: `100` |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### alarm-mute-rule-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--alarm-mute-rule-name` | string | yes | The name of the alarm mute rule to retrieve.<br>Constraints:<br>- min: `1`<br>- max: `255` |

### composite-alarm-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--alarm-names` | list | no | The names of the alarms to retrieve information about.<br>Constraints:<br>- max: `100`<br>(string)<br>Constraints:<br>- min: `1`<br>- max: `255`<br>Syntax:<br>`"string" "string" ...` |
| `--alarm-name-prefix` | string | no | An alarm name prefix. If you specify this parameter, you receive information about all alarms that have names that start with this prefix.<br>If this parameter is specified, you cannot specify `AlarmNames` .<br>Constraints:<br>- min: `1`<br>- max: `255` |
| `--alarm-types` | list | no | Use this parameter to specify whether you want the operation to return metric alarms, composite alarms, or log alarms. If you omit this parameter, only metric alarms are returned, even if composite alarms or log alarms exist in the account.<br>For example, if you omit this parameter or specify `MetricAlarm` , the operation returns only a list of metric alarms. It does not return any composite alarms or log alarms, even if they exist in the account.<br>If you specify `CompositeAlarm` , the operation returns only a list of composite alarms, and does not return any metric alarms or log alarms.<br>If you specify `LogAlarm` , the operation returns only a list of log alarms, and does not return any metric alarms or composite alarms.<br>(string)<br>Possible values:<br>- `CompositeAlarm`<br>- `MetricAlarm`<br>- `LogAlarm`<br>Syntax:<br>`"string" "string" ...` |
| `--children-of-alarm-name` | string | no | If you use this parameter and specify the name of a composite alarm, the operation returns information about the “children” alarms of the alarm you specify. These are the metric alarms and composite alarms referenced in the `AlarmRule` field of the composite alarm that you specify in `ChildrenOfAlarmName` . Information about the composite alarm that you name in `ChildrenOfAlarmName` is not returned.<br>If you specify `ChildrenOfAlarmName` , you cannot specify any other parameters in the request except for `MaxRecords` and `NextToken` . If you do so, you receive a validation error.<br>NOTE<br>Only the `Alarm Name` , `ARN` , `StateValue` (OK/ALARM/INSUFFICIENT_DATA), and `StateUpdatedTimestamp` information are returned by this operation when you use this parameter. To get complete information about these alarms, perform another `DescribeAlarms` operation and specify the parent alarm names in the `AlarmNames` parameter.<br>Constraints:<br>- min: `1`<br>- max: `255` |
| `--parents-of-alarm-name` | string | no | If you use this parameter and specify the name of a metric or composite alarm, the operation returns information about the “parent” alarms of the alarm you specify. These are the composite alarms that have `AlarmRule` parameters that reference the alarm named in `ParentsOfAlarmName` . Information about the alarm that you specify in `ParentsOfAlarmName` is not returned.<br>If you specify `ParentsOfAlarmName` , you cannot specify any other parameters in the request except for `MaxRecords` and `NextToken` . If you do so, you receive a validation error.<br>NOTE<br>Only the Alarm Name and ARN are returned by this operation when you use this parameter. To get complete information about these alarms, perform another `DescribeAlarms` operation and specify the parent alarm names in the `AlarmNames` parameter.<br>Constraints:<br>- min: `1`<br>- max: `255` |
| `--state-value` | string | no | Specify this parameter to receive information only about alarms that are currently in the state that you specify.<br>Possible values:<br>- `OK`<br>- `ALARM`<br>- `INSUFFICIENT_DATA` |
| `--action-prefix` | string | no | Use this parameter to filter the results of the operation to only those alarms that use a certain alarm action. For example, you could specify the ARN of an SNS topic to find all alarms that send notifications to that topic.<br>Constraints:<br>- min: `1`<br>- max: `1024` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `1`<br>- max: `100` |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### log-alarm-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--alarm-names` | list | no | The names of the alarms to retrieve information about.<br>Constraints:<br>- max: `100`<br>(string)<br>Constraints:<br>- min: `1`<br>- max: `255`<br>Syntax:<br>`"string" "string" ...` |
| `--alarm-name-prefix` | string | no | An alarm name prefix. If you specify this parameter, you receive information about all alarms that have names that start with this prefix.<br>If this parameter is specified, you cannot specify `AlarmNames` .<br>Constraints:<br>- min: `1`<br>- max: `255` |
| `--alarm-types` | list | no | Use this parameter to specify whether you want the operation to return metric alarms, composite alarms, or log alarms. If you omit this parameter, only metric alarms are returned, even if composite alarms or log alarms exist in the account.<br>For example, if you omit this parameter or specify `MetricAlarm` , the operation returns only a list of metric alarms. It does not return any composite alarms or log alarms, even if they exist in the account.<br>If you specify `CompositeAlarm` , the operation returns only a list of composite alarms, and does not return any metric alarms or log alarms.<br>If you specify `LogAlarm` , the operation returns only a list of log alarms, and does not return any metric alarms or composite alarms.<br>(string)<br>Possible values:<br>- `CompositeAlarm`<br>- `MetricAlarm`<br>- `LogAlarm`<br>Syntax:<br>`"string" "string" ...` |
| `--children-of-alarm-name` | string | no | If you use this parameter and specify the name of a composite alarm, the operation returns information about the “children” alarms of the alarm you specify. These are the metric alarms and composite alarms referenced in the `AlarmRule` field of the composite alarm that you specify in `ChildrenOfAlarmName` . Information about the composite alarm that you name in `ChildrenOfAlarmName` is not returned.<br>If you specify `ChildrenOfAlarmName` , you cannot specify any other parameters in the request except for `MaxRecords` and `NextToken` . If you do so, you receive a validation error.<br>NOTE<br>Only the `Alarm Name` , `ARN` , `StateValue` (OK/ALARM/INSUFFICIENT_DATA), and `StateUpdatedTimestamp` information are returned by this operation when you use this parameter. To get complete information about these alarms, perform another `DescribeAlarms` operation and specify the parent alarm names in the `AlarmNames` parameter.<br>Constraints:<br>- min: `1`<br>- max: `255` |
| `--parents-of-alarm-name` | string | no | If you use this parameter and specify the name of a metric or composite alarm, the operation returns information about the “parent” alarms of the alarm you specify. These are the composite alarms that have `AlarmRule` parameters that reference the alarm named in `ParentsOfAlarmName` . Information about the alarm that you specify in `ParentsOfAlarmName` is not returned.<br>If you specify `ParentsOfAlarmName` , you cannot specify any other parameters in the request except for `MaxRecords` and `NextToken` . If you do so, you receive a validation error.<br>NOTE<br>Only the Alarm Name and ARN are returned by this operation when you use this parameter. To get complete information about these alarms, perform another `DescribeAlarms` operation and specify the parent alarm names in the `AlarmNames` parameter.<br>Constraints:<br>- min: `1`<br>- max: `255` |
| `--state-value` | string | no | Specify this parameter to receive information only about alarms that are currently in the state that you specify.<br>Possible values:<br>- `OK`<br>- `ALARM`<br>- `INSUFFICIENT_DATA` |
| `--action-prefix` | string | no | Use this parameter to filter the results of the operation to only those alarms that use a certain alarm action. For example, you could specify the ARN of an SNS topic to find all alarms that send notifications to that topic.<br>Constraints:<br>- min: `1`<br>- max: `1024` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `1`<br>- max: `100` |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudwatch/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudwatch/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudwatch/wait/alarm-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudwatch/wait/alarm-exists.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudwatch/wait/alarm-mute-rule-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudwatch/wait/alarm-mute-rule-exists.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudwatch/wait/composite-alarm-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudwatch/wait/composite-alarm-exists.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudwatch/wait/log-alarm-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudwatch/wait/log-alarm-exists.md; retrieved 2026-12-02)
- Corrected from the official docs: the `--alarm-types` description names the values `MetricAlarms`, `CompositeAlarms` and `LogAlarms` (plural), but the listed possible values are `MetricAlarm`, `CompositeAlarm` and `LogAlarm` (singular), which are what the service accepts; the description text was changed to the singular form.
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/cloudwatch/2010-08-01/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
