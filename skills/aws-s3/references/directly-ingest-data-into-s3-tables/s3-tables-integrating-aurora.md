---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-integrating-aurora.html
---

# Replicating data from Amazon Aurora PostgreSQL to S3 Tables

## Signature / Usage

Amazon Aurora PostgreSQL integration with S3 Tables replicates data from an Aurora PostgreSQL DB cluster to a table bucket as Apache Iceberg tables, without requiring you to build or maintain ETL pipelines. You choose the databases, schemas, tables, and columns to replicate. The integration copies the existing data, and then continuously replicates inserts, updates, deletes, and schema changes. If a schema change isn't supported by Apache Iceberg schema evolution, the integration resyncs the affected table to apply it. You can query the replicated tables with Amazon Athena, Amazon Redshift, Amazon EMR, and other engines that support Apache Iceberg. For more information, see [Aurora PostgreSQL integration with S3 Tables](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/s3tables-integration.html) in the *Amazon Aurora User Guide*.

You create and manage the integration in Amazon RDS. This topic describes what you set up in S3 Tables, and how the integration uses your table bucket.

### What you set up in S3 Tables

1. Create a table bucket in the same AWS Region as the source DB cluster. For more information, see [Creating a table bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-create.html).

1. Attach a table bucket policy that allows the integration to create, rename, and delete namespaces and tables, and to read and write table data. For more information, see [Resource-based policies for S3 Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-resource-based-policies.html).

1. If the table bucket uses SSE-KMS with a customer managed key, allow the integration to use the key. For more information, see [Permission requirements for S3 Tables SSE-KMS encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-permissions.html).

1. To query the replicated tables with AWS analytics services, integrate your table buckets with AWS analytics services. For more information, see [Integrating Amazon S3 Tables with AWS analytics services](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-integrating-aws.html).

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-create.html

```bash
aws s3tables create-table-bucket \
    --region {{us-east-2}} \
    --name {{{{amzn-s3-demo-bucket1}}}}
```

### How the integration organizes your table bucket
- The integration creates one namespace for each source database, named `{{prefix}}_{{database}}`, where {{prefix}} is the target prefix that you set when you create the integration.
- In each namespace, it creates one table for each source table, named `{{schema}}_{{table}}`.
- It creates an `integrations_metadata` namespace that holds a status table for each integration. The status table is named after the integration's ID. The status table records the replication state of each source table.
- Several integrations can write to the same table bucket if each one uses a different target prefix.

### How integration tables differ from other tables

**Read-only**  
Amazon RDS manages the tables. `GetTable` shows Amazon RDS in the `managedByService` field. You can query and delete an integration table, but you can't insert, update, or delete its rows.

**Maintenance**  
We recommend that you keep compaction enabled for tables that an Aurora PostgreSQL integration manages. The integration writes updates and deletes as Apache Iceberg equality deletes, and compaction applies them to the table's data files. We also recommend that you keep unreferenced file removal enabled for the table bucket, because the integration relies on it to remove files that it no longer uses. S3 Tables snapshot management doesn't run on integration tables, because the integration keeps a branch on each table and expires the table's snapshots itself. For more information, see [Maintenance for tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance.html).

**Deleting tables**  
If you delete an integration table, replication of that source table stops. To restore it, resync the table from Amazon RDS.

### Pricing

You pay S3 Tables charges for storage, requests, and compaction of the replicated tables. For more information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/). For more information on Aurora charges for the integration, see [Amazon Aurora pricing](https://aws.amazon.com/rds/aurora/pricing/).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-integrating-aurora.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-integrating-aurora.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-create.html (retrieved 2026-12-24): the source page has no code, so the `create-table-bucket` command is borrowed from the page "Creating a table bucket", because the first setup step on this page is to create a table bucket in the Region of the source DB cluster.

## Related

- [directly-ingest-data-into-s3-tables](./README.md)
- [Creating a table bucket](../table-buckets/s3-tables-buckets-create.md)
- [Resource-based policies for S3 Tables](../security-for-s3-tables/s3-tables-resource-based-policies.md)
- [S3 Tables AWS Regions, endpoints, and service quotas](./s3-tables-regions-quotas.md)
