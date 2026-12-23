---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-replication-metrics.html
---

# Using S3 Tables replication metrics

## Signature / Usage

With S3 Tables replication metrics, you can track how up to date each replica table is in Amazon CloudWatch, with metrics updated every minute. You can track replication latency, table updates pending replication, and whether table updates replicated successfully for each replicated table and destination. You can also set CloudWatch alarms to notify you when a metric crosses a threshold that you choose, such as your recovery point objective (RPO).

Replication metrics are opt in. You turn them on for each destination in your replication configuration. Replication metrics are delivered on a best-effort basis and are billed at the same rate as CloudWatch custom metrics. For more information, see [Amazon CloudWatch pricing](https://aws.amazon.com/cloudwatch/pricing/) on the AWS website.

### Turning on replication metrics

You turn on replication metrics for each destination when you create or edit a replication configuration:
- **Table bucket replication configuration** – Every table that the configuration replicates publishes metrics, including tables that you create later.
- **Table replication configuration** – Only that table publishes metrics. This setting overrides the table bucket replication configuration for that table.

Turning metrics on or off doesn't interrupt replication. After you turn on metrics, they might take a few minutes to appear in CloudWatch.

You don't need additional permissions. You use the same permissions that you use to configure replication. For more information, see [Required permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-replication-setting-up.html#s3-tables-replication-required-permissions). To view the metrics, you need CloudWatch read permissions, such as `cloudwatch:GetMetricData`.

#### Using the S3 console

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation pane, choose **Table buckets**, and then choose the source table bucket.

1. Do one of the following:
   - For a table bucket replication configuration, choose the **Management** tab.
   - For a table replication configuration, choose the **Tables** tab, choose the table, and then choose the **Management** tab.

1. Create or edit the replication configuration. For more information, see [Setting up replication by using the Amazon S3 console](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-replication-setting-up.html#s3-tables-replication-console).

1. For each destination, under **Replication metrics**, select **Publish metrics**. To turn off metrics, clear the check box.

1. Save the replication configuration.

The **Replication metrics** column on the **Management** tab shows the metrics status for each destination.

#### Using the AWS CLI

Add a `metrics` element to each destination in your replication configuration. Set `status` to `enabled` to turn on metrics, or to `disabled` to turn them off.

The following JSON configuration turns on metrics for one destination and turns them off for another. Save it as `bucket-replication-config.json`.

```json
{
  "role": "arn:aws:iam::{{111122223333}}:role/{{S3TablesReplicationRole}}",
  "rules": [
    {
      "destinations": [
        {
          "destinationTableBucketARN": "arn:aws:s3tables:{{us-west-2}}:{{111122223333}}:bucket/{{amzn-s3-demo-table-bucket-dr}}",
          "metrics": { "status": "enabled" }
        },
        {
          "destinationTableBucketARN": "arn:aws:s3tables:{{eu-west-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-table-bucket-eu}}",
          "metrics": { "status": "disabled" }
        }
      ]
    }
  ]
}
```

The following AWS CLI command applies the configuration to the source table bucket.

```bash
aws s3tables put-table-bucket-replication \
    --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-table-bucket}} \
    --configuration file://bucket-replication-config.json
```

For a single table, use the same `metrics` element with the `put-table-replication` command.

> [!IMPORTANT]
> The request replaces the entire replication configuration. Include all of your existing destinations. To get your current configuration, use the `get-table-bucket-replication` or `get-table-replication` command.

### Viewing replication metrics

You can view replication metrics from the source table bucket or source table in the Amazon S3 console. You can also use the CloudWatch console or the AWS CLI.

#### Using the S3 console

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation pane, choose **Table buckets**, and then choose the source table bucket.

1. Do one of the following:
   - For the whole table bucket, choose the **Metrics** tab.
   - For one table, choose the **Tables** tab, choose the table, and then choose the **Metrics** tab.

1. In the **Replication metrics** section, choose **View in CloudWatch** for a destination.

   CloudWatch opens a graph with all three metrics for that destination.

**View in CloudWatch** stays available after you turn off metrics, so you can view past data.

A table's **Metrics** tab shows replication metrics only if the table has its own table replication configuration. For a table that uses the table bucket replication configuration, use the table bucket's **Metrics** tab.

A replica table doesn't have its own replication metrics. On the replica table's **Metrics** tab, use the button in the information banner to go to the metrics for its source. If the source table is in another account, the button opens the replica table's **Properties** tab, where you can find the source table. You can then view its metrics from the source account.

#### Using the AWS CLI

The following AWS CLI command gets the maximum `TableReplicationLatency` across a table bucket for one destination. Set `--region` to the Region where the metric is published.

```bash
aws cloudwatch get-metric-statistics \
    --region {{us-west-2}} \
    --namespace AWS/S3/Tables \
    --metric-name TableReplicationLatency \
    --dimensions \
        Name=SourceRegion,Value={{us-east-1}} \
        Name=TableBucketName,Value={{amzn-s3-demo-table-bucket}} \
        Name=Namespace,Value=ALL \
        Name=TableName,Value=ALL \
        Name=DestinationTableBucketName,Value={{amzn-s3-demo-table-bucket-dr}} \
        Name=DestinationRegion,Value={{us-west-2}} \
        Name=DestinationAccount,Value={{111122223333}} \
    --start-time {{2026-12-01T00:00:00Z}} \
    --end-time {{2026-12-01T01:00:00Z}} \
    --period 60 \
    --statistics Maximum
```

### Setting alarms on replication metrics

To know when replication needs attention, set the following CloudWatch alarms:
- **Replication failed** – The Sum of `TableReplicationFailed` is greater than 0.
- **Replica is behind your RPO** – The Maximum of `TableReplicationLatency` is greater than your RPO, in seconds.

The following AWS CLI command creates an alarm that notifies an Amazon SNS topic when replication fails for any table in the table bucket.

```bash
aws cloudwatch put-metric-alarm \
    --region {{us-east-1}} \
    --alarm-name {{s3tables-replication-failed}} \
    --namespace AWS/S3/Tables \
    --metric-name TableReplicationFailed \
    --dimensions \
        Name=SourceRegion,Value={{us-east-1}} \
        Name=TableBucketName,Value={{amzn-s3-demo-table-bucket}} \
        Name=Namespace,Value=ALL \
        Name=TableName,Value=ALL \
        Name=DestinationTableBucketName,Value={{amzn-s3-demo-table-bucket-dr}} \
        Name=DestinationRegion,Value={{us-west-2}} \
        Name=DestinationAccount,Value={{111122223333}} \
    --statistic Sum \
    --period 60 \
    --evaluation-periods 1 \
    --comparison-operator GreaterThanThreshold \
    --threshold 0 \
    --alarm-actions arn:aws:sns:{{us-east-1}}:{{111122223333}}:{{replication-alerts}}
```

When an alarm fires, use `GetTableReplicationStatus` on the affected table to get the failure message and the last update that replicated. For more information, see [Managing S3 Tables replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-replication-managing.html).

## Options / Props

### Replication metrics

S3 Tables publishes the following metrics to the `AWS/S3/Tables` namespace every minute. The metrics are based on table updates. A table update is any Apache Iceberg commit to the source table, such as an insert, delete, schema change, or compaction.

| Metric name | Description | Units | Published in | 
| --- | --- | --- | --- | 
| TableReplicationLatency | The maximum number of seconds that the replica table is behind its source table. This is the age of the oldest table update that hasn't replicated yet. | Seconds | The Region of the destination table bucket | 
| TableUpdatesPendingReplication | The number of source table updates that haven't replicated to the replica table yet. | Count | The Region of the destination table bucket | 
| TableReplicationFailed | Whether table updates replicated successfully to the destination. The value is 1 when table updates fail to replicate, and 0 when they replicate successfully. To find the cause of a failure, use the GetTableReplicationStatus API operation. | Count | The Region of the source table bucket | 

When nothing is pending, the metrics report 0. S3 Tables publishes the metrics in the source account, including for cross-account replication. The destination account doesn't receive them.

### Dimensions and aggregation

S3 Tables publishes each metric for each table, each namespace, and each table bucket, separately for each destination. Every replication metric has the same seven dimensions. To choose a level, set the `Namespace` and `TableName` dimensions as shown in the following table.

| Level | `Namespace` | `TableName` | 
| --- | --- | --- | 
| Table | The namespace name | The table name | 
| Namespace | The namespace name | ALL | 
| Table bucket | ALL | ALL | 

`SourceRegion`, `TableBucketName`, `Namespace`, and `TableName` identify the source table. `DestinationTableBucketName`, `DestinationRegion`, and `DestinationAccount` identify the destination table bucket. When you get a metric or create an alarm, specify all seven dimensions.

At the namespace and table bucket levels, choose the statistic that answers your question:
- **Maximum of `TableReplicationLatency`** – The latency of the replica table that is furthest behind.
- **Sum of `TableUpdatesPendingReplication`** – The total number of updates waiting to replicate.
- **Sum of `TableReplicationFailed`** – The number of tables whose table updates failed to replicate.

These values include only tables that have replication metrics turned on.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-replication-metrics.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-replication-metrics.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)

## Related

- [directly-ingest-data-into-s3-tables](./README.md)
- [Setting up S3 Tables replication](./s3-tables-replication-setting-up.md)
- [Managing S3 Tables replication](./s3-tables-replication-managing.md)
- [Replicating S3 tables](./s3-tables-replication-tables.md)
- [Monitoring metrics with Amazon CloudWatch](../logging-and-monitoring/s3-tables-cloudwatch-metrics.md)
- [Metrics and dimensions](../logging-and-monitoring/s3-tables-metrics-dimensions.md)
