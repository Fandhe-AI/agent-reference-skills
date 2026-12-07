---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/working-with-system-tables.html
---

# Working with system tables

## Signature / Usage

AWS services create and maintain system tables as Apache Iceberg tables in AWS managed table buckets in your account. They include operational data, such as logs, metrics, and query and job history, and resource data, such as the inventory and configuration of your resources. You can query system tables with SQL from AWS analytics services and any engine that is compatible with Apache Iceberg. Use them to analyze queries, troubleshoot failed jobs, track storage usage, and review configuration across AWS services. For more information about AWS managed table buckets, see [Working with AWS managed table buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-aws-managed-buckets.html).

### How system tables work

The following points apply to every system table:
- After you turn on system tables, AWS creates the table bucket, namespaces, and tables for you. Some tables appear only after the service has data to write to them.
- AWS defines the schemas and writes the data. Amazon S3 Tables handles compaction and snapshots.
- The tables are read-only. You can't insert, update, or delete rows.
- You control who can read the tables.

### AWS services that offer system tables

The following AWS services offer system tables. Each link goes to the documentation for that service or feature, including how to turn its system tables on:
- [Amazon Athena](https://docs.aws.amazon.com/athena/latest/ug/athena-system-tables.html)
- [Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/s3-tables-integration.html)
- [Amazon Data Firehose](https://docs.aws.amazon.com/firehose/latest/dev/firehose-system-tables.html)
- [Amazon EMR](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-system-tables.html)
- [AWS Glue Data Catalog](https://docs.aws.amazon.com/glue/latest/dg/catalog-system-tables.html) (catalog metadata, lineage, and data quality)
- [AWS Glue ETL](https://docs.aws.amazon.com/glue/latest/dg/glue-system-tables.html) (jobs and interactive sessions)
- [AWS Glue Schema Registry](https://docs.aws.amazon.com/glue/latest/dg/schema-registry-system-tables.html)
- [Amazon Kinesis Data Streams](https://docs.aws.amazon.com/streams/latest/dev/system-tables.html)
- [Amazon Managed Streaming for Apache Kafka (Amazon MSK)](https://docs.aws.amazon.com/msk/latest/developerguide/msk-system-tables.html)
- [Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/opensearch-system-tables.html)
- [Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/system-table-s3-tables.html)
- [Amazon Simple Storage Service (Amazon S3)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/use-amazon-s3-system-tables.html)
- [Amazon SageMaker AI](https://docs.aws.amazon.com/sagemaker/latest/dg/catalog-assets-system-tables.html)
- [Amazon SageMaker Unified Studio](https://docs.aws.amazon.com/sagemaker-unified-studio/latest/adminguide/usage-system-tables.html)

The following database services also offer resource system tables:
- Amazon Aurora
- Amazon DocumentDB (with MongoDB compatibility)
- Amazon DynamoDB
- Amazon ElastiCache
- Amazon Keyspaces (for Apache Cassandra)
- Amazon Neptune
- Amazon Relational Database Service (Amazon RDS)
- Amazon Timestream for InfluxDB

AWS Glue Data Catalog writes these tables to the `aws-catalog` table bucket. To turn them on, see [Turning on resource system tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/working-with-system-tables.html#system-tables-turning-on-resource-tables).

### Turning on resource system tables

AWS Glue Data Catalog writes resource system tables, such as inventories of your database clusters, streams, and Athena workgroups, to the `aws-catalog` table bucket. To get these tables, turn on auto-discovery and metadata export in AWS Glue Data Catalog. There's no separate setting for each service or table. For instructions, see [Use AWS Glue Data Catalog system tables](https://docs.aws.amazon.com/glue/latest/dg/catalog-system-tables.html) in the *AWS Glue User Guide*.

### Permissions for querying system tables

To query system tables with AWS analytics services, such as Amazon Athena, first integrate your table buckets with AWS analytics services. For instructions, see [Integrating Amazon S3 Tables with AWS analytics services](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-integrating-aws.html). For the permissions that you need, see [Permissions to work with AWS managed table buckets and to query tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-aws-managed-buckets.html#aws-managed-buckets-permissions). For example queries, see [Querying tables in AWS managed table buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-aws-managed-buckets.html#querying-tables-in-aws-managed-table-buckets).

### Queries across services

You can join system tables from more than one service. For example, you can join tables to answer the following questions:
- Which Data Catalog tables were not named in any Athena query in the last 90 days? Join `glue.tables` with the `tables_accessed` column of the Athena `query_executions` table, and use UNNEST to flatten `tables_accessed`.
- How many queries ran in each workgroup, and how much data did they scan? Join `athena.work_groups` with the Athena `query_executions` table on the workgroup name.
- Which buckets store data in S3 Standard but had no read requests in the last 90 days? Combine the S3 Storage Lens storage metrics with the server access logs table (`amazon_s3__server_access`).

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/use-amazon-s3-system-tables.html

```sql
SELECT * FROM "s3tablescatalog/aws-catalog"."s3"."buckets" LIMIT 10;
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/working-with-system-tables.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/working-with-system-tables.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/use-amazon-s3-system-tables.html (retrieved 2026-12-02): the source page has no code, so a query of a system table is borrowed from the system tables page of this skill.
- In-page links of the source are written as absolute URLs of this page's source (`https://docs.aws.amazon.com/AmazonS3/latest/userguide/working-with-system-tables.html#<anchor>`); the anchors are the section IDs of the original HTML page, which this page's headings do not have.

## Related

- [table-buckets](./README.md)
- [Tutorial: Getting started with S3 Tables](./s3-tables-getting-started.md)
- [Table buckets](./s3-tables-buckets.md)
- [Amazon S3 table bucket, table, and namespace naming rules](./s3-tables-buckets-naming.md)
- [Creating a table bucket](./s3-tables-buckets-create.md)
- [Deleting a table bucket](./s3-tables-buckets-delete.md)
- [Viewing details about an Amazon S3 table bucket](./s3-tables-buckets-details.md)
- [Managing table bucket policies](./s3-tables-bucket-policy.md)
- [Working with AWS managed table buckets](./s3-tables-aws-managed-buckets.md)
- [Use Amazon S3 system tables](./use-amazon-s3-system-tables.md)
- [Amazon S3 system tables schema and example queries](./s3-system-tables-schema.md)
- [Using tags with S3 table buckets](./table-bucket-tagging.md)
- [Creating table buckets with tags](./table-bucket-create-tag.md)
- [Adding a tag to a table bucket](./table-bucket-tag-add.md)
- [Viewing table bucket tags](./table-bucket-tag-view.md)
- [Deleting a tag from a table bucket](./table-bucket-tag-delete.md)
