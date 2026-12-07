---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/use-amazon-s3-system-tables.html
---

# Use Amazon S3 system tables

## Signature / Usage

AWS services offer system tables: read-only Apache Iceberg tables in your account that hold data about your resources and activity, which you can query with SQL. For an overview, see [Working with system tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/working-with-system-tables.html).

Amazon S3 system tables include an inventory of your general purpose buckets, table buckets, and vector buckets. They also include metadata for the objects in your buckets, your storage metrics, and the requests made to your buckets.

With these tables, you can do the following:
- List your general purpose buckets, table buckets, and vector buckets.
- Find objects by storage class, encryption type, or tags.
- Track storage usage and activity over time.
- See who is accessing your buckets and which requests fail.

### How Amazon S3 system tables work

Amazon S3 system tables are stored in three AWS managed table buckets in your account and Region.

| Table bucket | Contains |
| --- | --- |
| aws-catalog | Inventories of your general purpose buckets, table buckets, and vector buckets |
| aws-s3 | Object metadata and storage metrics |
| aws-cloudwatch | Server access logs |

For how AWS creates and maintains system tables, see [How system tables work](https://docs.aws.amazon.com/AmazonS3/latest/userguide/working-with-system-tables.html#system-tables-how-they-work).

#### Storage location

Each group of tables has its own namespace. Amazon S3 Metadata uses one namespace for each source bucket, and Amazon S3 Storage Lens uses one namespace for each Storage Lens configuration.

```
aws-catalog/
  +-- s3/                             # General purpose buckets
  |   +-- buckets/
  +-- s3tables/                       # S3 Tables
  |   +-- buckets/
  |   +-- namespaces/
  |   +-- tables/
  |   +-- table_columns/
  +-- s3vectors/                      # S3 Vectors
      +-- buckets/
      +-- indexes/
aws-s3/
  +-- b_<bucket-name>/                # S3 Metadata, one per source bucket
  |   +-- journal/
  |   +-- inventory/
  |   +-- annotation/
  +-- lens_<config-id>_exp[_<hash>]/  # S3 Storage Lens, one per configuration
      +-- default_storage_metrics/
      +-- default_activity_metrics/
      +-- expanded_prefixes_storage_metrics/
      +-- expanded_prefixes_activity_metrics/
      +-- bucket_property_metrics/
aws-cloudwatch/
  +-- logs/
      +-- amazon_s3__server_access/
```

The following query returns 10 rows from the general purpose buckets table.

```sql
SELECT * FROM "s3tablescatalog/aws-catalog"."s3"."buckets" LIMIT 10;
```

### Supported system tables

Amazon S3 has the following system tables, from an inventory of your buckets to the requests made to them:

| What you can query | Tables | Table bucket and namespace | More information |
| --- | --- | --- | --- |
| General purpose buckets: an inventory of your general purpose buckets | buckets | aws-catalog / s3 | [Amazon S3 system tables schema and example queries](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-system-tables-schema.html) |
| Amazon S3 Tables: an inventory of your table buckets, namespaces, tables, and columns | buckets, namespaces, tables, table\_columns | aws-catalog / s3tables | [Amazon S3 system tables schema and example queries](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-system-tables-schema.html) |
| Amazon S3 Vectors: an inventory of your vector buckets and vector indexes | buckets, indexes | aws-catalog / s3vectors | [Amazon S3 system tables schema and example queries](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-system-tables-schema.html) |
| Amazon S3 Metadata: change events, current state, and annotations for the objects in a general purpose bucket | journal, inventory, annotation | aws-s3 / b\_<bucket-name> | [Discovering your data with S3 Metadata tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-overview.html) |
| Amazon S3 Storage Lens: storage, activity, prefix, and bucket property metrics | default\_storage\_metrics, default\_activity\_metrics, expanded\_prefixes\_storage\_metrics, expanded\_prefixes\_activity\_metrics, bucket\_property\_metrics | aws-s3 / lens\_<config-id>\_exp[\_<hash>] | [Viewing metrics in AWS managed S3 Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-s3-tables.html) |
| Server access logs: the requests made to your buckets | amazon\_s3\_\_server\_access | aws-cloudwatch / logs | [Querying access logs in S3 Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/sal-cw-querying-s3tables.html) |

### Enabling system tables

You turn on each group of tables separately:
- **General purpose buckets, S3 Tables, and S3 Vectors:** turn on auto-discovery and metadata export in AWS Glue Data Catalog. For steps, see [Turning on resource system tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/working-with-system-tables.html#system-tables-turning-on-resource-tables).
- **S3 Metadata:** create a metadata table configuration for each general purpose bucket. For steps, see [Discovering your data with S3 Metadata tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-overview.html).
- **S3 Storage Lens:** turn on export to S3 Tables in your Storage Lens configuration. For steps, see [Viewing metrics in AWS managed S3 Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-s3-tables.html).
- **Server access logs:** deliver your server access logs to Amazon CloudWatch Logs and turn on the S3 Tables integration. For steps, see [Querying access logs in S3 Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/sal-cw-querying-s3tables.html).

For the permissions to query the tables, see [Permissions for querying system tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/working-with-system-tables.html#system-tables-query-permissions).

### Schema and example queries

For the columns and example queries of the general purpose bucket, S3 Tables, and S3 Vectors tables, see [Amazon S3 system tables schema and example queries](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-system-tables-schema.html). For the S3 Metadata, S3 Storage Lens, and server access log tables, see the page for each feature listed in [Supported system tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/use-amazon-s3-system-tables.html#s3-system-tables-supported).

### Querying Amazon S3 system tables with AI agents

AI agents that are compatible with the Model Context Protocol (MCP) can query Amazon S3 system tables. The [Agent Toolkit for AWS](https://github.com/aws/agent-toolkit-for-aws) includes the following system table skills for Amazon S3:
- [`querying-aws-s3`](https://github.com/aws/agent-toolkit-for-aws/tree/main/skills/specialized-skills/system-table-skills/querying-aws-s3): S3 Metadata and S3 Storage Lens tables
- [`querying-aws-cloudwatch`](https://github.com/aws/agent-toolkit-for-aws/tree/main/skills/specialized-skills/system-table-skills/querying-aws-cloudwatch): server access logs, through the Amazon CloudWatch Logs tables

To use a skill, download it from GitHub and add it to your agent's skills directory.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/use-amazon-s3-system-tables.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/use-amazon-s3-system-tables.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- In-page links of the source are written as absolute URLs of this page's source (`https://docs.aws.amazon.com/AmazonS3/latest/userguide/use-amazon-s3-system-tables.html#<anchor>`); the anchors are the section IDs of the original HTML page, which this page's headings do not have.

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
- [Working with system tables](./working-with-system-tables.md)
- [Amazon S3 system tables schema and example queries](./s3-system-tables-schema.md)
- [Using tags with S3 table buckets](./table-bucket-tagging.md)
- [Creating table buckets with tags](./table-bucket-create-tag.md)
- [Adding a tag to a table bucket](./table-bucket-tag-add.md)
- [Viewing table bucket tags](./table-bucket-tag-view.md)
- [Deleting a tag from a table bucket](./table-bucket-tag-delete.md)
