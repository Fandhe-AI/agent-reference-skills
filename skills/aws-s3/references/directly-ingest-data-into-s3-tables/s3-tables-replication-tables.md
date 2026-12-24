---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-replication-tables.html
---

# Replicating S3 tables

## Signature / Usage

Amazon S3 Tables support automatic replication of Apache Iceberg tables stored in Amazon S3 table buckets. Replication destinations can be within the same AWS Region, across multiple AWS Regions, the same account, or to other AWS accounts. By configuring replication for your tables, you can maintain read-only replicas of your data across multiple locations. You can use replicas to enhance data availability, meet compliance requirements and increase access performance for distributed applications.

S3 Tables replication maintains data consistency by committing all table updates, including snapshots, metadata, and data files, to the destination table in the same order as the source table.

### When to use S3 Tables replication

You can use S3 Tables replication for the following purposes:
- **Minimize latency** – If your customers are in two geographic locations, you can minimize latency when accessing tables by maintaining read replicas in AWS Regions that are geographically closer to your users.
- **Regulatory compliance** – You can maintain read replicas in specific geographic locations or AWS accounts, which might help you meet certain regulatory or compliance requirements. You can configure the replication destination table bucket to encrypt tables with different AWS KMS keys than the source.
- **Centralized analytics** – If you have data distributed across multiple AWS Regions, you can replicate Region-specific datasets to a centralized Region for unified reporting, cross-Region analysis, and machine learning model training. This eliminates the need to query across Regions or build custom data aggregation pipelines.
- **Testing and development environments** – You can create read replicas of production tables in separate AWS accounts or table buckets to provide realistic test data for development and QA teams. This isolates testing workloads from production systems while ensuring test environments have current, production-like data without manual exports or data synchronization processes.

### Features

S3 Tables replication offers the following features.

**Read-only replicas for S3 Tables**  
S3 Tables replication creates read-only replicas of your Apache Iceberg tables across table buckets. You can query replicas independently using any Iceberg-compatible engine.

**Writable tables from replicas**  
To write to a replica table, you can disassociate it from replication. The table becomes a standalone, writable table in place and keeps the data that was already replicated to it. For more information, see [Disassociating a replica table from replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-replication-disassociate.html).

**Automatically maintained replicas**  
The S3 Tables replication service automatically maintains replica tables. Replication typically updates replicas within minutes of updates to the source. S3 Tables commits all updates in the same order as the source table to maintain consistency.

**Replication to multiple destinations**  
You can replicate the same table to multiple destination table buckets. Replication destinations can be within the same AWS Region, across multiple AWS Regions, in the same AWS account, or in other AWS accounts.

**Replication metrics**  
You can monitor replication for each replicated table and destination with Amazon CloudWatch metrics. For more information, see [Using S3 Tables replication metrics](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-replication-metrics.html).

**Independent snapshot retention**  
Snapshot expiration for replica tables is independent of the source table, allowing you to set different retention periods on replica tables if needed. For example, you can configure your source table to retain snapshots for 30 days while setting a 90-day retention period for replica tables. If you configure a longer retention period on replicas, snapshots that expire at the source remain available and queryable in replicas. This configuration provides extended time-travel capabilities for historical analysis.

**Maintain replica tables in lower-cost storage tiers**  
You can configure destination table buckets to use the S3 Intelligent-Tiering storage class, which automatically optimizes storage costs based on access patterns without performance impact or operational overhead. S3 Intelligent-Tiering is well-suited for replica tables that may be accessed less frequently.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-replication-setting-up.html

```bash
aws s3tables put-table-bucket-replication \
    --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-table-bucket}} \
    --configuration file://bucket-replication-config.json
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-replication-tables.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-replication-tables.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-replication-setting-up.html (retrieved 2026-12-24): the source page has no code, so the `put-table-bucket-replication` command is borrowed from the page "Setting up S3 Tables replication" of this skill, because it configures the S3 Tables replication that this page describes.

## Related

- [directly-ingest-data-into-s3-tables](./README.md)
- [Working with Apache Iceberg V3](./working-with-apache-iceberg-v3.md)
- [How S3 Tables replication works](./s3-tables-replication-how-replication-works.md)
- [Setting up S3 Tables replication](./s3-tables-replication-setting-up.md)
- [Managing S3 Tables replication](./s3-tables-replication-managing.md)
- [Using S3 Tables replication metrics](./s3-tables-replication-metrics.md)
- [Disassociating a replica table from replication](./s3-tables-replication-disassociate.md)
- [Directly ingest data into S3 Tables using PutRows](./s3-tables-putrows.md)
- [How PutRows works](./s3-tables-putrows-how-it-works.md)
- [Setting up PutRows](./s3-tables-putrows-setting-up.md)
- [Writing rows with PutRows](./s3-tables-putrows-writing.md)
- [Payload formats](./s3-tables-putrows-payload-formats.md)
- [Writing rows in JSON](./s3-tables-putrows-json.md)
- [Writing rows in Avro](./s3-tables-putrows-avro.md)
- [Best practices, monitoring, and troubleshooting PutRows](./s3-tables-putrows-monitoring.md)
- [S3 Tables AWS Regions, endpoints, and service quotas](./s3-tables-regions-quotas.md)
- [Making requests to S3 Tables over IPv6](./s3-tables-ipv6.md)
