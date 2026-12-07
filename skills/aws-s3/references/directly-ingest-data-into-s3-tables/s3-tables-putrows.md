---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows.html
---

# Directly ingest data into S3 Tables using PutRows

## Signature / Usage

You can write rows to an S3 Tables table by sending them in a PutRows request. S3 Tables validate each row against the table's schema, buffer rows from every producer that writes to the PutRows API, write them into well-sized Apache Parquet files, and commit them to your table. PutRows is designed for making rows queryable within one minute.

### Features

**Managed file layout**  
PutRows combines rows from concurrent API calls that write to a table and commits them to your table when they are close to the table's target file size (512 MB by default), or typically within a minute, whichever condition is met first. For high-throughput tables, PutRows writes files at the target file size as data arrives. For tables with low write volume, S3 Tables maintenance compacts the smaller files in the background.

**Near real-time freshness**  
Rows that you write with PutRows are queryable in your table typically within a minute, and in as little as 10 seconds for high-throughput workloads.

**Validation at write time**  
PutRows checks every row against the table's Iceberg schema before it accepts a request. If any row is invalid, PutRows rejects the request. A successful response means that all of the request's rows will be committed to your table.

**Many producers, no coordination**  
Any number of producers can call PutRows on the same table at the same time. S3 Tables combine accepted rows across PutRows requests and commit them to the table, so producers don't need to coordinate with each other or handle commit conflicts.

For more information about PutRows, see the following topics.
- [How PutRows works](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows-how-it-works.html)
- [Setting up PutRows](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows-setting-up.html)
- [Writing rows with PutRows](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows-writing.html)
- [Payload formats](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows-payload-formats.html)
  - [Writing rows in JSON](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows-json.html)
  - [Writing rows in Avro](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows-avro.html)
- [Best practices, monitoring, and troubleshooting PutRows](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows-monitoring.html)

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows-writing.html

Adapted (not in the official docs): `$TABLE_ARN` is quoted as `"${TABLE_ARN}"` (AGENTS.md: shell examples quote expanded values).

```
aws s3tables put-rows \
  --region {{us-east-1}} \
  --table-arn "${TABLE_ARN}" \
  --payload-format JSON \
  --payload fileb://rows.ndjson
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows-writing.html (retrieved 2026-12-02): the source page has no code, so the `put-rows` command is borrowed from the page "Writing rows with PutRows" of this skill, because it shows the PutRows call that this page introduces.
- Adapted (not in the official docs): the source passes `--table-arn $TABLE_ARN` unquoted; the example quotes it as `"${TABLE_ARN}"`, as the repository rules require for expanded shell values.

## Related

- [directly-ingest-data-into-s3-tables](./README.md)
- [Working with Apache Iceberg V3](./working-with-apache-iceberg-v3.md)
- [Replicating S3 tables](./s3-tables-replication-tables.md)
- [How S3 Tables replication works](./s3-tables-replication-how-replication-works.md)
- [Setting up S3 Tables replication](./s3-tables-replication-setting-up.md)
- [Managing S3 Tables replication](./s3-tables-replication-managing.md)
- [Disassociating a replica table from replication](./s3-tables-replication-disassociate.md)
- [How PutRows works](./s3-tables-putrows-how-it-works.md)
- [Setting up PutRows](./s3-tables-putrows-setting-up.md)
- [Writing rows with PutRows](./s3-tables-putrows-writing.md)
- [Payload formats](./s3-tables-putrows-payload-formats.md)
- [Writing rows in JSON](./s3-tables-putrows-json.md)
- [Writing rows in Avro](./s3-tables-putrows-avro.md)
- [Best practices, monitoring, and troubleshooting PutRows](./s3-tables-putrows-monitoring.md)
- [S3 Tables AWS Regions, endpoints, and service quotas](./s3-tables-regions-quotas.md)
- [Making requests to S3 Tables over IPv6](./s3-tables-ipv6.md)
