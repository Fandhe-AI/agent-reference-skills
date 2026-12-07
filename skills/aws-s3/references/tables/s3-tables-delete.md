---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-delete.html
---

# Deleting an Amazon S3 table

## Signature / Usage

You can delete a table by using the Amazon S3 REST API, AWS SDKs, AWS Command Line Interface (AWS CLI), or by using integrated query engines.

> [!NOTE]
> S3 Tables doesn't support the `DROP TABLE` operation with `purge=false`. Some versions of Apache Spark always set this flag to `false` even when running `DROP TABLE PURGE` commands. To delete a table, you can retry `DROP TABLE` with `purge=true`, or use the S3 Tables [DeleteTable](https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3TableBuckets_DeleteTable.html) REST API operation.

> [!IMPORTANT]
> When you delete a table, you need to know the following:
> Deleting a table is permanent and cannot be undone. Before deleting a table, make sure that you have backed up or replicated any important data.
> All data and configurations associated with the table are permanently removed.

### Using the AWS CLI

This example shows how to delete a table by using the AWS CLI. To use this command, replace the `{{user input placeholders}}` with your own information.

```bash
aws s3tables delete-table \
    --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/amzn-s3-demo-table-bucket \
    --namespace {{example_namespace}} --name {{example_table}}
```

### Using a query engine

You can delete a table in an Apache Spark session connected to your Amazon S3 table buckets.

This example shows how to delete a table by using the `DROP TABLE PURGE` command. To use the command, replace the `{{user input placeholders}}` with your own information.

Adapted (not in the official docs): the syntax-notation brackets around `IF EXISTS` are removed because Spark SQL rejects literal `[` `]`; `IF EXISTS` is optional.

```
spark.sql( 
" DROP TABLE IF EXISTS s3tablesbucket.{{example_namespace}}.{{example_table}} PURGE")
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-delete.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-delete.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The `delete-table` example and the Spark `DROP TABLE PURGE` example delete the table and its data permanently (the source says that deleting a table is permanent and cannot be undone); keep `--table-bucket-arn`, `--namespace` and `--name` when adapting the command.
- Adapted from the official docs: the source writes `DROP TABLE [IF EXISTS]`, where the brackets mark `IF EXISTS` as optional syntax. The example uses `DROP TABLE IF EXISTS`; omit `IF EXISTS` if the table must exist.

## Related

- [tables](./README.md)
- [Tables in S3 table buckets](./s3-tables-tables.md)
- [Creating an Amazon S3 table](./s3-tables-create.md)
- [Migrating tables to S3 Tables](./s3-tables-migrate.md)
- [How to migrate a table to S3 Tables](./s3-tables-migrate-how-it-works.md)
- [Data type mappings for table migration](./s3-tables-migrate-data-type-mappings.md)
- [Migration reports and statistics](./s3-tables-migrate-reports.md)
- [Setting up table migration](./s3-tables-migrate-setting-up.md)
- [Running a table migration](./s3-tables-migrate-running.md)
- [Viewing details about an Amazon S3 table](./s3-tables-table-details.md)
- [Managing table policies](./s3-tables-table-policy.md)
- [Using tags with S3 tables](./table-tagging.md)
- [Creating tables with tags](./table-create-tag.md)
- [Adding a tag to a table](./table-tag-add.md)
- [Viewing table tags](./table-tag-view.md)
- [Deleting a tag from a table](./table-tag-delete.md)
