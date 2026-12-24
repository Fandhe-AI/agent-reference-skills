---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-metrics-dimensions.html
---

# Metrics and dimensions

## Signature / Usage

The storage metrics and dimensions that S3 Tables sends to Amazon CloudWatch are listed in the following tables.

> [!NOTE]
> **Best-effort CloudWatch metrics delivery**  
> CloudWatch metrics are delivered on a best-effort basis. Most requests for an Amazon S3 object that have request metrics result in a data point being sent to CloudWatch.  
> The completeness and timeliness of metrics are not guaranteed. The data point for a particular request might be returned with a timestamp that is later than when the request was actually processed. The data point for a minute might be delayed before being available through CloudWatch, or it might not be delivered at all. CloudWatch request metrics give you an idea of the nature of traffic against your bucket in near-real time. It is not meant to be a complete accounting of all requests. It follows from the best-effort nature of this feature that the reports available at the Billing & Cost Management Dashboard might include one or more access requests that do not appear in the bucket metrics.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-accessing-cloudwatch-metrics.html

```
aws cloudwatch get-metric-statistics \
--namespace AWS/S3/Tables \
--metric-name TotalBucketStorage \
--dimensions Name=TableBucketName,Value=MyTableBucket \
--start-time 2025-03-01T00:00:00 \
--end-time 2025-03-02T00:00:00 \
--period 86400 \
--statistics Average
```

## Options / Props

### Daily storage metrics for table buckets in CloudWatch

The `AWS/S3/Tables` namespace includes the following daily storage metrics which are available at no additional cost. You can filter these metrics by table bucket, table, or namespace name.

**Daily storage metrics**  

| Metric Name | Description | Units | Statistics | Granularity | 
| --- | --- | --- | --- | --- | 
| Total Bucket Storage | The amount of storage in bytes used by all tables in a table bucket | Bytes | Sum | Daily | 
| Total number of files | The total count of all files stored in a table bucket | Count | Sum | Daily | 

### Table maintenance metrics

The `AWS/S3/Tables` namespace includes the following table maintenance metrics which are available at no additional cost. You can filter these metrics by table bucket, table, or namespace name.

**Table maintenance metrics**  

| Metric Name | Description | Units | Statistics | Granularity | 
| --- | --- | --- | --- | --- | 
| CompactionBytesProcessed | The number of bytes processed during table compaction operations | Bytes | Sum | Daily | 
| CompactionObjectsCount | The number of objects processed during table compaction operations | Count | Sum | Daily | 

### Request metrics for tables and table buckets in CloudWatch

The `AWS/S3/Tables` namespace includes the following request metrics which are billed at the same rate as CloudWatch custom metrics. You can filter these metrics by table bucket, table, or namespace name.

> [!NOTE]
> Request metrics are published only when all three dimensions (`TableBucketName`, `Namespace`, `TableName`) can be resolved. Requests that target a table or namespace that does not exist do not appear in CloudWatch request metrics. To monitor these requests, use AWS CloudTrail.

**Request metrics**  

| Metric Name | Description | Units | Statistics | Granularity | 
| --- | --- | --- | --- | --- | 
| All requests count | The total number of HTTP requests made to a table bucket, regardless of type. This metric does not include GetTableMetadataLocation or UpdateTableMetadataLocation requests. | Count | Sum | 1-minute | 
| Get requests count | The number of HTTP GET requests made to retrieve objects from tables. This metric does not include GetTableMetadataLocation requests. | Count | Sum | 1-minute | 
| Put requests count | The number of HTTP PUT requests made to add objects to tables. This metric does not include UpdateTableMetadataLocation requests. | Count | Sum | 1-minute | 
| Head requests count | The number of HTTP HEAD requests made to retrieve metadata from tables. | Count | Sum | 1-minute | 
| Post requests count | The number of HTTP POST requests made to tables. | Count | Sum | 1-minute | 
| UpdateTableMetadataLocation requests count | The number of UpdateTableMetadataLocation requests made to a table bucket. This metric is not included in Put requests count or All requests count. | Count | Sum | 1-minute | 
| GetTableMetadataLocation requests count | The number of GetTableMetadataLocation requests made to a table bucket. This metric is not included in Get requests count or All requests count. | Count | Sum | 1-minute | 
| BytesDownloaded | The number of bytes downloaded for table requests. | Bytes | Sum | 1-minute | 
| BytesUploaded | The number of bytes uploaded for table requests. | Bytes | Sum | 1-minute | 
| 4xxErrors | The count of HTTP 4xx client error status codes returned. | Count | Sum | 1-minute | 
| 5xxErrors | The count of HTTP 5xx server error status codes returned. | Count | Sum | 1-minute | 
| FirstByteLatency | The per-request time from the complete request being received to when the response starts being returned. | Milliseconds | Sum | 1-minute | 
| TotalRequestLatency | The elapsed per-request time from the first byte received to the last byte sent. | Milliseconds | Sum | 1-minute | 

### PutRows metrics in CloudWatch

The `AWS/S3/Tables` namespace includes the following PutRows metric. You can filter this metric by table bucket, namespace, table, or channel.

**PutRows metrics**  

| Metric Name | Description | Units | Statistics | Granularity | 
| --- | --- | --- | --- | --- | 
| PutRowsCommitBlocked | Reports a value of 1 while S3 Tables can't commit the rows that PutRows accepted for a channel, because of an issue that you can fix, such as a disabled or revoked AWS KMS key. No data is reported while commits succeed. To find the cause, call GetChannel. | Count | Sum | 1-minute | 

### Replication metrics for tables and table buckets in CloudWatch

The `AWS/S3/Tables` namespace includes the following replication metrics, which are billed at the same rate as CloudWatch custom metrics. You turn on these metrics for each destination in your replication configuration. You can filter them by source Region, table bucket, namespace, or table, and by destination table bucket, Region, or account. For more information, see [Using S3 Tables replication metrics](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-replication-metrics.html).

**Replication metrics**  

| Metric Name | Description | Units | Statistics | Granularity | 
| --- | --- | --- | --- | --- | 
| TableReplicationLatency | The maximum number of seconds that a replica table is behind its source table, measured as the age of the oldest table update that hasn't replicated yet. | Seconds | Maximum | 1-minute | 
| TableUpdatesPendingReplication | The number of source table updates that haven't replicated to the replica table yet. | Count | Maximum, Sum | 1-minute | 
| TableReplicationFailed | Whether table updates replicated successfully to the destination. For each table and destination, the value is 1 when table updates fail to replicate, and 0 when they replicate successfully. | Count | Sum | 1-minute |

### S3 Tables dimensions in CloudWatch

The following dimensions are used to filter S3 Tables metrics.

**S3 Tables dimensions**  

| Dimension Name | Description | Example Value | 
| --- | --- | --- | 
| TableBucketName | The name of the Amazon S3 table bucket | my-table-bucket | 
| Namespace | The namespace within the table bucket that contains one or more tables | my-department | 
| TableName | The name of a specific table within a namespace | transactions | 
| ChannelId | The PutRows channel for a table. Used only by PutRows metrics. | default | 
| DestinationTableBucketName | The name of the destination table bucket for a replication metric. Used only with replication metrics. | my-replica-table-bucket | 
| SourceRegion | The AWS Region of the source table bucket for a replication metric. Used only with replication metrics. | us-east-1 | 
| DestinationRegion | The AWS Region of the destination table bucket for a replication metric. Used only with replication metrics. | us-west-2 | 
| DestinationAccount | The AWS account ID that owns the destination table bucket for a replication metric. Used only with replication metrics. | 111122223333 | 

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-metrics-dimensions.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-metrics-dimensions.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-accessing-cloudwatch-metrics.html (retrieved 2026-12-02): it retrieves statistics for an S3 Tables metric by using the `TableBucketName` dimension that this page lists.

## Related

- [logging-and-monitoring](./README.md)
- [Logging with AWS CloudTrail for S3 Tables](./s3-tables-logging.md)
- [AWS CloudTrail data event log file examples for S3 Tables](./s3-tables-log-files.md)
- [Logging requests for S3 Tables using server access logging](./s3-tables-server-logs.md)
- [Monitoring metrics with Amazon CloudWatch](./s3-tables-cloudwatch-metrics.md)
- [Using S3 Tables replication metrics](../directly-ingest-data-into-s3-tables/s3-tables-replication-metrics.md)
- [Accessing CloudWatch metrics](./s3-tables-accessing-cloudwatch-metrics.md)
- [Managing CloudWatch metrics](./s3-tables-managing-cloudwatch-metrics.md)
- [Gaining visibility into your S3 Tables storage activity and usage with Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens.md)
- [Understanding Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-understanding.md)
- [Amazon S3 Storage Lens for Tables metrics glossary](./s3-tables-storage-lens-metrics-glossary.md)
- [Setting Amazon S3 Storage Lens for Tables permissions](./s3-tables-storage-lens-permissions.md)
- [Create an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-creating.md)
- [Update an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-editing.md)
- [Disable an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-disabling.md)
- [Delete an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-deleting.md)
- [List Amazon S3 Storage Lens for Tables dashboards](./s3-tables-storage-lens-listing.md)
- [View an Amazon S3 Storage Lens for Tables dashboard configuration details](./s3-tables-storage-lens-viewing.md)
- [Managing AWS resource tags with Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-manage-tags.md)
- [Add AWS resource tags to a configuration](./s3-tables-storage-lens-add-tags.md)
- [Retrieve AWS resource tags for a configuration](./s3-tables-storage-lens-get-tags.md)
- [Update AWS resource tags for a configuration](./s3-tables-storage-lens-update-tags.md)
- [Delete AWS resource tags from a configuration](./s3-tables-storage-lens-delete-tags.md)
- [Helper files for using Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-helper-files.md)
- [Viewing S3 Storage Lens for Tables metrics on the dashboards](./s3-tables-storage-lens-view-metrics-dashboard.md)
- [Using an AWS KMS key to encrypt your metrics exports](./s3-tables-storage-lens-encrypt-permissions.md)
- [Destination bucket policy for your metrics exports](./s3-tables-storage-lens-export-bucket-policy.md)
- [What is an Amazon S3 Storage Lens for Tables export manifest?](./s3-tables-storage-lens-whatis-metrics-export-manifest.md)
- [Understanding the Amazon S3 Storage Lens for Tables export schemas](./s3-tables-storage-lens-understanding-metrics-export-schema.md)
