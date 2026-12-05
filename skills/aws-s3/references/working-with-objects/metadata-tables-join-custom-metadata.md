---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-join-custom-metadata.html
---

# Joining custom metadata with S3 metadata tables

## Signature / Usage

You can analyze data across your AWS managed metadata tables and customer (self-managed) metadata tables. By using a standard SQL `JOIN` operator, you can query data from these multiple sources.

The following example SQL query finds matching records between an AWS managed journal table (`"journal"`) and a self-managed metadata table (`{{my_self_managed_metadata_table}}`). The query also filters information based on `CREATE` events, which indicate that a new object (or a new version of the object) was written to the bucket. (For more information, see the [S3 Metadata journal tables schema](https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-schema.html).)

```sql
SELECT *
FROM "s3tablescatalog/aws-s3"."b_{{general-purpose-bucket-name}}"."journal" a
JOIN "{{my_namespace}}"."{{my_self_managed_metadata_table}}" b
ON a.bucket = b.bucket AND a.key = b.key AND a.version_id = b.version_id
WHERE a.record_type = 'CREATE';
```

The following example SQL query finds matching records between an AWS managed inventory table (`"inventory"`) and a self-managed metadata table (`{{my_self_managed_metadata_table}}`):

```sql
SELECT *
FROM "s3tablescatalog/aws-s3"."b_{{general-purpose-bucket-name}}"."inventory" a
JOIN "{{my_namespace}}"."{{my_self_managed_metadata_table}}" b
ON a.bucket = b.bucket AND a.key = b.key AND a.version_id = b.version_id;
```

### Visualizing metadata table data with AWS Quick

With AWS Quick, you can create interactive dashboards to analyze and visualize SQL query results about your S3 managed metadata tables. Quick dashboards can help you monitor statistics, track changes, and get operational insights about your metadata tables.

A dashboard about your journal table might show you:
- What's the percentage of object uploads compared to deletions?
- Which objects were deleted by S3 Lifecycle in the past 24 hours?
- Which IP addresses did the most recent `PUT` requests come from?

A dashboard about your inventory table might show you:
- How many objects are in different storage classes?
- What percentage of your storage data is small objects compared to large objects?
- What types of objects are in my bucket?

After you [integrate your S3 table buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-integrating-aws.html) with AWS analytics services, you can create datasets from your metadata tables and work with them in Amazon Quick using SPICE or direct SQL queries from your query engine. Quick supports Amazon Athena and Amazon Redshift as data sources.

For more information, see [Visualizing table data with AWS Quick](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-integrating-quicksight.html).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-join-custom-metadata.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-join-custom-metadata.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-quicksight-dashboards.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-quicksight-dashboards.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Visualizing metadata table data with AWS Quick" (decision 2026-12-02).

## Related

- [Querying metadata tables](./metadata-tables-querying.md)
- [Example metadata table queries](./metadata-tables-example-queries.md)
- [Journal tables schema](./metadata-tables-schema.md)
- [README](./README.md)
