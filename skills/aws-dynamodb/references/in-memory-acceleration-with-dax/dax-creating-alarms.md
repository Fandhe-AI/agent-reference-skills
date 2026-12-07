---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-creating-alarms.html
---

# Creating CloudWatch alarms to monitor DAX

## Signature / Usage

You can create an Amazon CloudWatch alarm that sends an Amazon Simple Notification Service (Amazon SNS) message when the alarm changes state. An alarm watches a single metric over a time period that you specify. It performs one or more actions based on the value of the metric relative to a given threshold over a number of time periods. The action is a notification that is sent to an Amazon SNS topic or Auto Scaling policy. Alarms invoke actions for sustained state changes only. CloudWatch alarms do not invoke actions simply because they are in a particular state. The state must have changed and been maintained for a specified number of periods.

### How can I be notified of query cache misses?

1. Create an Amazon SNS topic, `arn:aws:sns:us-west-2:123456789012:QueryMissAlarm`.

   For more information, see [Set Up Amazon Simple Notification Service](http://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/US_SetupSNS.html) in the *Amazon CloudWatch User Guide*.

1. Create the alarm.

   Adapted (not in the official docs): the dimension name is `ClusterId` (the source example writes `ClusterID`) and the account ID in the SNS topic ARN is the placeholder `123456789012` (the source example uses a different account ID; see Notes).

   Adapted (not in the official docs): the `--alarm-actions` Region is `us-west-2` to match the SNS topic created above.

   ```
   aws cloudwatch put-metric-alarm \
       --alarm-name QueryCacheMissesAlarm  \
       --alarm-description "Alarm over query cache misses" \
       --namespace AWS/DAX \
       --metric-name QueryCacheMisses  \
       --dimensions Name=ClusterId,Value=myCluster \
       --statistic Sum \
       --threshold 8 \
       --comparison-operator GreaterThanOrEqualToThreshold \
       --period 60 \
       --evaluation-periods 1 \
       --alarm-actions arn:aws:sns:us-west-2:123456789012:QueryMissAlarm
   ```

1. Test the alarm.

   ```
   aws cloudwatch set-alarm-state --alarm-name QueryCacheMissesAlarm --state-reason "initializing" --state-value OK
   ```

   ```
   aws cloudwatch set-alarm-state --alarm-name QueryCacheMissesAlarm --state-reason "initializing" --state-value ALARM
   ```

> [!NOTE]
> You can increase or decrease the threshold to one that makes sense for your application. You can also use [CloudWatch Metric Math](http://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/using-metric-math.html) to define a cache miss rate metric and set an alarm over that metric.

### How can I be notified if requests cause an internal error in the cluster?

1. Create an Amazon SNS topic, `arn:aws:sns:us-west-2:123456789012:notify-on-system-errors`.

   For more information, see [Set Up Amazon Simple Notification Service](http://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/US_SetupSNS.html) in the *Amazon CloudWatch User Guide*.

1. Create the alarm.

   Adapted (not in the official docs): the dimension name is `ClusterId` (the source example writes `ClusterID`).

   ```
   aws cloudwatch put-metric-alarm \
       --alarm-name FaultRequestCountAlarm \
       --alarm-description "Alarm when a request causes an internal error" \
       --namespace AWS/DAX \
       --metric-name FaultRequestCount \
       --dimensions Name=ClusterId,Value=myCluster \
       --statistic Sum \
       --threshold 0 \
       --comparison-operator GreaterThanThreshold \
       --period 60 \
       --unit Count \
       --evaluation-periods 1 \
       --alarm-actions arn:aws:sns:us-west-2:123456789012:notify-on-system-errors
   ```

1. Test the alarm.

   ```
   aws cloudwatch set-alarm-state --alarm-name FaultRequestCountAlarm --state-reason "initializing" --state-value OK
   ```

   ```
   aws cloudwatch set-alarm-state --alarm-name FaultRequestCountAlarm --state-reason "initializing" --state-value ALARM
   ```

### Production monitoring

You should establish a baseline for normal DAX performance in your environment, by measuring performance at various times and under different load conditions. As you monitor DAX, you should consider storing historical monitoring data. This stored data gives you a baseline from which to compare current performance data, identify normal performance patterns and performance anomalies, and devise methods to address issues.

To establish a baseline, you should, at minimum, monitor the following items both during load testing and in production.
- CPU utilization and throttled requests, so that you can determine whether you might need to use a larger node type in your cluster. The CPU utilization of your cluster is available through the `CPUUtilization` CloudWatch metric. The average stat on this metric provides an average CPU utilization view across all the nodes in your cluster. For cluster scaling decisions, we recommend that you use the maximum stat which is the maximum utilization across all the nodes.

> [!NOTE]
> AWS has improved the `CPUUtilization` metric's granularity. You might observe changes to the metric starting from 2024-05-17 to 2024-06-22.

- Operation latency (as measure on the client side) should remain consistent within your application's latency requirements.
- Error rates should remain low, as seen from the `ErrorRequestCount`, `FaultRequestCount`, and `FailedRequestCount` CloudWatch metrics.
- Network bytes consumption, so that you can determine if you should use more nodes or a larger node type in your cluster. To monitor consumption, you can set alerts on `BaselineNetworkBytesInUtilization` and `BaselineNetworkBytesOutUtilization` metrics available in CloudWatch, which indicates percentage consumption of available network bandwidth for your instance type, for ingress and egress traffic respectively.
- Cache memory utilization and evicted size, so that you can determine whether the cluster's node type has sufficient memory to hold your working set, and if not, switch to a larger node type.

> [!NOTE]
> In case of a large number of cache misses and writes, cache memory utilization can increase up to 100% and might cause availability downtime.

- Client connections, so that you can monitor for any unexplained spikes in connections to the cluster.

### Logging DAX operations using AWS CloudTrail

Amazon DynamoDB Accelerator (DAX) is integrated with AWS CloudTrail, a service that provides a record of actions taken by a user, role, or an AWS service in DAX.

To learn more about DAX and CloudTrail, see the DynamoDB Accelerator (DAX) section in [Logging DynamoDB operations by using AWS CloudTrail](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/logging-using-cloudtrail.html).

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-creating-alarms.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-creating-alarms.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-production-monitoring.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-production-monitoring.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Production monitoring" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-logging-using-cloudtrail.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-logging-using-cloudtrail.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Logging DAX operations using AWS CloudTrail" (decision 2026-12-02).
- Adapted (not in the official docs): the source examples use `--dimensions Name=ClusterID`; the DAX dimensions table of the same guide (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-metrics-dimensions-dax.html, retrieved 2026-12-02; dax-metrics-dimensions-dax.md) names the dimension `ClusterId`, so the examples use `ClusterId`.
- Adapted (not in the official docs): the source says "522194210714"; the account ID in the SNS topic ARN of the first example (prose and `put-metric-alarm` example) is replaced with the placeholder account ID `123456789012`, which the second example of the page already uses, so that no account ID that looks real is reproduced.
- Source inconsistency: in the second example the SNS topic ARN is `arn:aws:sns:us-west-2:123456789012:notify-on-system-errors`, while the `--alarm-actions` ARN of the `put-metric-alarm` example names `us-east-1`; the ARN in the command is adapted to `us-west-2` to match the topic.

## Related

- [in-memory-acceleration-with-dax](./README.md)
- [dax-monitoring-automated-manual](./dax-monitoring-automated-manual.md)
- [dax-metrics-dimensions-dax](./dax-metrics-dimensions-dax.md)
- [dax-cluster-management](./dax-cluster-management.md)
