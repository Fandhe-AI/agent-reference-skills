---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Monitoring-metrics-with-Amazon-CloudWatch.html
---

# Monitoring metrics in DynamoDB with Amazon CloudWatch

## Signature / Usage

You can monitor DynamoDB using CloudWatch, which collects and processes raw data from DynamoDB into readable, near real-time metrics. These statistics are retained for a period of time, so you can access historical information for a better perspective on how your web application or service is performing. By default, DynamoDB metric data is sent to CloudWatch automatically. For more information, see [What is Amazon CloudWatch?](https://docs.aws.amazon.com/AmazonCloudWatch/latest/DeveloperGuide/WhatIsCloudWatch.html) and [Metrics retention](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html#metrics-retention) in the *Amazon CloudWatch User Guide*.

### How do I use DynamoDB metrics?

The metrics reported by DynamoDB provide information that you can analyze in different ways. The following list shows some common uses for the metrics. These are suggestions to get you started, not a comprehensive list.

**How do I use DynamoDB metrics?**

|  How can I?  |  Relevant metrics  |
| --- | --- |
| How can I monitor the rate of TTL deletions on my table?  | You can monitor `TimeToLiveDeletedItemCount` over the specified time period, to track the rate of TTL deletions on your table. For an example of a server-less application using the `TimeToLiveDeletedItemCount` metric, see [Automatically archive items to S3 using DynamoDB time to live (TTL) with AWS Lambda and Amazon Data Firehose](https://aws.amazon.com/blogs/database/automatically-archive-items-to-s3-using-dynamodb-time-to-live-with-aws-lambda-and-amazon-kinesis-firehose/). |
| How can I determine how much of my provisioned throughput is being used? | You can monitor `ConsumedReadCapacityUnits` or `ConsumedWriteCapacityUnits` over the specified time period, to track how much of your provisioned throughput is being used. |
| How can I determine which requests exceed the provisioned throughput quotas of a table? | `ThrottledRequests` is incremented by one if any event within a request exceeds a provisioned throughput quota. Then, to gain insight into which event is throttling a request, compare `ThrottledRequests` with the `ReadThrottleEvents` and `WriteThrottleEvents` metrics for the table and its indexes. |
| How can I determine if any system errors occurred? | You can monitor `SystemErrors` to determine if any requests resulted in an HTTP 500 (server error) code. In a distributed system such as DynamoDB, occasional HTTP 500 errors are expected, and you can retry the affected request. If system errors persist over a prolonged period, contact AWS Support at [https://aws.amazon.com/support](https://aws.amazon.com/support). |
| How can I monitor the latency value for my table operations? | You can monitor `SuccessfulRequestLatency` by tracking the average latency and median latency through percentile metrics (p50). Occasional spikes in latency aren't a cause for concern. However, if average latency or p50 (median) is high, there could be an underlying issue that you must resolve. See [Troubleshooting latency issues in Amazon DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TroubleshootingLatency.html) for more information. For `BatchGetItem`, `BatchWriteItem`, and `BatchExecuteStatement` requests that specify more than one table, see [SuccessfulRequestLatency](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/metrics-dimensions.html#SuccessfulRequestLatency). |

### Viewing metrics in the CloudWatch console

Metrics are grouped by the service namespace first and then by the various dimension combinations within each namespace.

**To view metrics in the CloudWatch console**

1. Open the CloudWatch console at [https://console.aws.amazon.com/cloudwatch/](https://console.aws.amazon.com/cloudwatch/).

1. In the navigation pane, choose **Metrics, All metrics**.

1. Select the **DynamoDB** namespace. You can also select **Usage** namespace to view DynamoDB usage metrics. For more information about usage metrics, see [AWS usage metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Service-Quota-Integration.html).

1. The **Browse** tab displays all metrics in the namespace.

1. (Optional) To add the metric graph to a CloudWatch dashboard, choose **Actions, Add to dashboard**.

### Viewing metrics in the AWS CLI

To obtain metric information using the AWS CLI, use the CloudWatch command `list-metrics`. In the following example, you list all metrics in the `AWS/DynamoDB` namespace.

Adapted (not in the official docs): the display line number `1.` at the start of the command is removed.

```
aws cloudwatch list-metrics --namespace "AWS/DynamoDB"
```

To obtain metric statistics, use the command `get-metric-statistics`. The following command gets `ConsumedReadCapacityUnits` statistics for the table `ProductCatalog` over the specific 24-hour period, with a 5-minute granularity.

Adapted (not in the official docs): the em dashes (`—`) before the option names are written as `--`, and `--period 360` (6 minutes) is changed to `--period 300` to match the 5-minute granularity described above.

```
aws cloudwatch get-metric-statistics --namespace AWS/DynamoDB \
     --metric-name ConsumedReadCapacityUnits \
     --start-time 2023-11-01T00:00:00Z \
     --end-time 2023-11-02T00:00:00Z \
     --period 300 \
     --statistics Average \
     --dimensions Name=TableName,Value=ProductCatalog
```

Sample output appears as follows:

```
{
    "Datapoints": [
        {
            "Timestamp": "2023-11-01T 09:18:00+00:00",
            "Average": 20,
            "Unit": "Count"
        },
        {
            "Timestamp": "2023-11-01T 04:36:00+00:00",
            "Average": 22.5,
            "Unit": "Count"
        },
        {
            "Timestamp": "2023-11-01T 15:12:00+00:00",
            "Average": 20,
            "Unit": "Count"
        }, ...
        {
            "Timestamp": "2023-11-01T 17:30:00+00:00",
            "Average": 25,
            "Unit": "Count"
        }
    ],
    "Label": " ConsumedReadCapacityUnits "
}
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Monitoring-metrics-with-Amazon-CloudWatch.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Monitoring-metrics-with-Amazon-CloudWatch.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Adapted (not in the official docs): the source writes the first command as `1.                 aws cloudwatch list-metrics ...`; the display line number `1.` is removed so that the command can be run as shown.
- Adapted (not in the official docs): the source writes the option names of `get-metric-statistics` with em dashes (`—namespace`, `—metric-name`, `—start-time`, `—end-time`, `—period`, `—statistics`, `—dimensions`); they are written as `--` so that the AWS CLI accepts them. Values are unchanged.
- Corrected from the official docs: the source describes the `get-metric-statistics` example as having "a 5-minute granularity" while its example sets `--period 360` (seconds, that is 6 minutes); the example uses `--period 300` to match the text.
- The sample output is an excerpt of the source (it ends with `...`), and its timestamps are reproduced as in the source.

## Related

- [metrics-dimensions](./metrics-dimensions.md)
- [monitoring-metrics-creating-cloudwatch-alarms](./monitoring-metrics-creating-cloudwatch-alarms.md)
- [monitoring-and-logging](./README.md)
