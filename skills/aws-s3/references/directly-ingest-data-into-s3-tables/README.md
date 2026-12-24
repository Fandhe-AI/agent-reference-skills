# directly-ingest-data-into-s3-tables

| Name | Description | Path |
| --- | --- | --- |
| Replicating data from Amazon Aurora PostgreSQL to S3 Tables | Learn how the Amazon Aurora PostgreSQL integration with S3 Tables replicates data from an Aurora PostgreSQL DB cluster to a table bucket. | [s3-tables-integrating-aurora.md](./s3-tables-integrating-aurora.md) |
| Working with Apache Iceberg V3 | Learn about working with Apache Iceberg V3 | [working-with-apache-iceberg-v3.md](./working-with-apache-iceberg-v3.md) |
| Replicating S3 tables | Amazon S3 Tables support automatic replication of Apache Iceberg tables stored in Amazon S3 table buckets. | [s3-tables-replication-tables.md](./s3-tables-replication-tables.md) |
| How S3 Tables replication works | Learn how S3 Tables replication creates and maintains queryable copies of your Apache Iceberg tables across Regions and accounts. | [s3-tables-replication-how-replication-works.md](./s3-tables-replication-how-replication-works.md) |
| Setting up S3 Tables replication | Learn how to configure and set up S3 Tables replication for your S3 Tables. | [s3-tables-replication-setting-up.md](./s3-tables-replication-setting-up.md) |
| Managing S3 Tables replication | Learn how to monitor and manage S3 Tables replication for your S3 Tables. | [s3-tables-replication-managing.md](./s3-tables-replication-managing.md) |
| Disassociating a replica table from replication | Learn how to disassociate a read-only S3 Tables replica table from replication so that it becomes a standalone table that you can write to. | [s3-tables-replication-disassociate.md](./s3-tables-replication-disassociate.md) |
| Using S3 Tables replication metrics | Learn how to turn on S3 Tables replication metrics and use them in Amazon CloudWatch to monitor how up to date your replica tables are. | [s3-tables-replication-metrics.md](./s3-tables-replication-metrics.md) |
| Directly ingest data into S3 Tables using PutRows | You can write rows to an S3 Tables table by sending them in a PutRows request. | [s3-tables-putrows.md](./s3-tables-putrows.md) |
| How PutRows works | Learn how PutRows validates, buffers, and commits rows to S3 Tables tables. | [s3-tables-putrows-how-it-works.md](./s3-tables-putrows-how-it-works.md) |
| Setting up PutRows | Learn about the resources and permissions that you need to write rows with PutRows. | [s3-tables-putrows-setting-up.md](./s3-tables-putrows-setting-up.md) |
| Writing rows with PutRows | Learn how to write rows to S3 Tables tables with the AWS CLI and the AWS SDK for Python. | [s3-tables-putrows-writing.md](./s3-tables-putrows-writing.md) |
| Payload formats | PutRows accepts rows in JSON or Avro. | [s3-tables-putrows-payload-formats.md](./s3-tables-putrows-payload-formats.md) |
| Writing rows in JSON | Learn how to format JSON payloads for PutRows. | [s3-tables-putrows-json.md](./s3-tables-putrows-json.md) |
| Writing rows in Avro | Learn how to format Avro payloads for PutRows. | [s3-tables-putrows-avro.md](./s3-tables-putrows-avro.md) |
| Best practices, monitoring, and troubleshooting PutRows | Learn best practices for writing rows with PutRows, and how to monitor ingestion and handle errors. | [s3-tables-putrows-monitoring.md](./s3-tables-putrows-monitoring.md) |
| S3 Tables AWS Regions, endpoints, and service quotas | Learn about the supported AWS Regions and service quotas for S3 Tables | [s3-tables-regions-quotas.md](./s3-tables-regions-quotas.md) |
| Making requests to S3 Tables over IPv6 | Learn how to access Amazon S3 Tables using IPv6 dual-stack endpoints. | [s3-tables-ipv6.md](./s3-tables-ipv6.md) |
