---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Monitoring-metrics-creating-cloudwatch-alarms.html
---

# Creating CloudWatch alarms in DynamoDB

## Signature / Usage

A [CloudWatch alarm](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html) watches a single metric over a specified time period, and performs one or more specified actions, based on the value of the metric relative to a threshold over time. The action is a notification sent to an Amazon SNS topic or Auto Scaling policy. You can also add alarms to dashboards so you can monitor and receive alerts about your AWS resources and applications across multiple regions. There is no limit to the number of alarms you can create. CloudWatch alarms do not invoke actions simply because they are in a particular state; the state must have changed and been maintained for a specified number of periods. For a list of recommended DynamoDB alarms, see [Recommended alarms](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Best_Practice_Recommended_Alarms_AWS_Services.html#DynamoDB).

> [!NOTE]
> You must specify all the required dimensions when creating your CloudWatch alarm, since CloudWatch will not aggregate metrics for a missing dimension. Creating a CloudWatch alarm with a missing dimension will not result in an error, when creating the alarm.

Assume you have a provisioned table with five read capacity units. You want to be notified before you consume the entire provisioned read capacity, so you decide to create a CloudWatch alarm to get notified when the consumed capacity reaches 80% of what you have provisioned for the table. You can create alarms in the CloudWatch console or using the AWS CLI.

### Creating an alarm in the CloudWatch console

**To create an alarm in the CloudWatch console**

1. Sign in to the AWS Management Console and open the CloudWatch console at [https://console.aws.amazon.com/cloudwatch/](https://console.aws.amazon.com/cloudwatch/).

1. In the navigation pane, choose **Alarms**, **All alarms**.

1. Choose **Create alarm**.

1. Find the row with the table that you want to monitor and **`ConsumedReadCapacityUnits`** in the **Metric Name** column. Select the check box next to this row and choose **Select metric**.

1. Under **Specify metric and conditions**, for **Statistic** choose **Sum**. Choose a **Period** of **1 minute**.

1. Under **Conditions**, specify the following:

   1. For **Threshold type**, choose **Static**.

   1. For **Whenever `ConsumedReadCapacityUnits` is**, choose **Greater/Equal** and specify the threshold as 240.

1. Choose **Next**.

1. Under **Notification**, choose **`In alarm`** and select an SNS topic to notify when the alarm is in `ALARM` state.

1. When finished, choose **Next**.

1. Enter a name and description for the alarm and choose **Next**.

1. Under **Preview and create**, confirm that the information and conditions are what you want, then choose **Create alarm**.

### Creating an alarm in the AWS CLI

Adapted (not in the official docs): the escaped option prefixes `-\-` are written as `--`, and the trailing spaces after the line-continuation backslash are removed.

```
aws cloudwatch put-metric-alarm \
    --alarm-name ReadCapacityUnitsLimitAlarm \
    --alarm-description "Alarm when read capacity reaches 80% of my provisioned read capacity" \
    --namespace AWS/DynamoDB \
    --metric-name ConsumedReadCapacityUnits \
    --dimensions Name=TableName,Value=myTable \
    --statistic Sum \
    --threshold 240 \
    --comparison-operator GreaterThanOrEqualToThreshold \
    --period 60 \
    --evaluation-periods 1 \
    --alarm-actions arn:aws:sns:us-east-1:123456789012:capacity-alarm
```

Test the alarm.

Adapted (not in the official docs): the escaped option prefixes `-\-` are written as `--`.

```
aws cloudwatch set-alarm-state --alarm-name ReadCapacityUnitsLimitAlarm --state-reason "initializing" --state-value OK
```

Adapted (not in the official docs): the escaped option prefixes `-\-` are written as `--`.

```
aws cloudwatch set-alarm-state --alarm-name ReadCapacityUnitsLimitAlarm --state-reason "initializing" --state-value ALARM
```

### More AWS CLI examples

The following procedure describes how you're notified if you have requests that exceed the provisioned througput quotas of a table.

1. Create an Amazon SNS topic `arn:aws:sns:us-east-1:123456789012:requests-exceeding-throughput`. For more information, see [Set up Amazon Simple Notification Service](http://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/US_SetupSNS.html).

1. Create the alarm.

   Adapted (not in the official docs): the escaped option prefixes `-\-` are written as `--`, and the trailing spaces after the line-continuation backslash are removed. The example metric, alarm name and notification target are changed to match the stated purpose (throttled requests): the alarm is named `RequestsExceedingThroughputAlarm` (the name tested in the next step), watches `ThrottledRequests`, treats missing data as `notBreaching`, and notifies the SNS topic created in step 1.

   ```
   aws cloudwatch put-metric-alarm \
           --alarm-name RequestsExceedingThroughputAlarm \
           --alarm-description "Alarm when requests are throttled because they exceed the provisioned throughput of my table" \
           --namespace AWS/DynamoDB \
           --metric-name ThrottledRequests \
           --dimensions Name=TableName,Value=myTable Name=Operation,Value=PutItem \
           --statistic Sum \
           --threshold 0 \
           --comparison-operator GreaterThanThreshold \
           --period 60 \
           --evaluation-periods 1 \
           --treat-missing-data notBreaching \
           --alarm-actions arn:aws:sns:us-east-1:123456789012:requests-exceeding-throughput
   ```

1. Test the alarm.

   ```
   aws cloudwatch set-alarm-state --alarm-name RequestsExceedingThroughputAlarm --state-reason "initializing" --state-value OK
   ```

   ```
   aws cloudwatch set-alarm-state --alarm-name RequestsExceedingThroughputAlarm --state-reason "initializing" --state-value ALARM
   ```

The following procedure describes how you're notified if you get system errors.

1. Create an Amazon SNS topic `arn:aws:sns:us-east-1:123456789012:notify-on-system-errors`. For more information, see [Set up Amazon Simple Notification Service](http://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/US_SetupSNS.html).

1. Create the alarm.

   Adapted (not in the official docs): `--treat-missing-data` is `notBreaching` instead of `breaching`, so that periods without requests for the operation do not put the alarm in `ALARM` and send an error notification. Monitoring for missing data, if needed, is a separate alarm.

   ```
   aws cloudwatch put-metric-alarm \
       --alarm-name SystemErrorsAlarm \
       --alarm-description "Alarm when system errors occur" \
       --namespace AWS/DynamoDB \
       --metric-name SystemErrors \
       --dimensions Name=TableName,Value=myTable Name=Operation,Value=aDynamoDBOperation \
       --statistic Sum \
       --threshold 0 \
       --comparison-operator GreaterThanThreshold \
       --period 60 \
       --unit Count \
       --evaluation-periods 1 \
       --treat-missing-data notBreaching \
       --alarm-actions arn:aws:sns:us-east-1:123456789012:notify-on-system-errors
   ```

1. Test the alarm.

   ```
   aws cloudwatch set-alarm-state --alarm-name SystemErrorsAlarm --state-reason "initializing" --state-value OK
   ```

   ```
   aws cloudwatch set-alarm-state --alarm-name SystemErrorsAlarm --state-reason "initializing" --state-value ALARM
   ```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Monitoring-metrics-creating-cloudwatch-alarms.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Monitoring-metrics-creating-cloudwatch-alarms.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Corrected from the official docs: the source says "**`ConsumeReadCapacityUnits`**"; the metric is `ConsumedReadCapacityUnits` (step 6 of the same procedure and the DynamoDB metrics page https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/metrics-dimensions.html, retrieved 2026-12-02, name it `ConsumedReadCapacityUnits`).
- Adapted (not in the official docs): the source writes the option names of the AWS CLI examples in the "Creating an alarm in the AWS CLI" section and in the first `put-metric-alarm` example of "More AWS CLI examples" with a Markdown escape (`-\-alarm-name`); they are written as `--` so that the AWS CLI accepts them. The trailing spaces after the line-continuation backslash of `--period 60 \` are removed because a backslash followed by spaces does not continue the command. Names and values are unchanged.
- Corrected from the official docs: the first example of "More AWS CLI examples" (notification when requests exceed the provisioned throughput) creates `ReadCapacityUnitsLimitAlarm` on `ConsumedReadCapacityUnits` with the undefined topic `capacity-alarm`, while the next step tests `RequestsExceedingThroughputAlarm`; it is adapted to a `ThrottledRequests` alarm named `RequestsExceedingThroughputAlarm` notifying the topic `requests-exceeding-throughput` created in step 1.
- Adapted (not in the official docs): `--treat-missing-data` of the `SystemErrorsAlarm` example is `notBreaching` instead of `breaching`, because `breaching` puts the alarm in `ALARM` and sends an error notification during periods with no requests; an alarm for missing data, if needed, is a separate alarm.
- Caution: `set-alarm-state --state-value ALARM` moves the alarm to the `ALARM` state and runs its alarm actions, such as sending a notification to the SNS topic; use it only with an alarm created for testing.
- The ARNs use the placeholder account ID `123456789012` from the source.

## Related

- [monitoring-metrics-with-amazon-cloudwatch](./monitoring-metrics-with-amazon-cloudwatch.md)
- [metrics-dimensions](./metrics-dimensions.md)
- [monitoring-and-logging](./README.md)
