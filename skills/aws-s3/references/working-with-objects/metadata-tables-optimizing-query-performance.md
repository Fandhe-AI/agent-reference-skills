---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-optimizing-query-performance.html
---

# Optimizing metadata table query performance

## Signature / Usage

Because S3 Metadata is based on the Apache Iceberg table format, you can optimize the performance and [cost](https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-optimizing-query-performance.html) of your journal table queries by using specific time ranges.

For example, the following SQL query provides the sensitivity level of new objects in an S3 general purpose bucket:

Adapted (not in the official docs): `GROUP BY key` was added because a column that is neither grouped nor aggregated fails on Athena; the official `key` projection is kept.

```sql
SELECT key, object_tags['SensitivityLevel']
FROM "b_{{general-purpose-bucket-name}}"."journal"
WHERE record_type = 'CREATE'
GROUP BY key, object_tags['SensitivityLevel']
```

This query scans the entire journal table, which might take a long time to run. To improve performance, you can include the `record_timestamp` column to focus on a specific time range. We also recommend using the fully qualified table name, which you can find in the Amazon S3 console on the metadata configuration details page on the general purpose bucket's **Metadata** tab. Here's an updated version of the previous query that looks at new objects from the past month:

Adapted (not in the official docs): `GROUP BY key` was added as above, replaced the en dash with a hyphen-minus and fixed the unbalanced quotes of the table name to the fully qualified form used by the example queries page.

```sql
SELECT key, object_tags['SensitivityLevel']
FROM "s3tablescatalog/aws-s3"."b_{{general-purpose-bucket-name}}"."journal"
WHERE record_type = 'CREATE'
AND record_timestamp > (CURRENT_TIMESTAMP - interval '1' month)
GROUP BY key, object_tags['SensitivityLevel']
```

To improve the performance of queries on inventory tables, make sure that you query only on the minimum columns that you need.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-optimizing-query-performance.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-optimizing-query-performance.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted from the official docs: in the second query the en dash in `CURRENT_TIMESTAMP – interval` was replaced with a hyphen-minus, and the unbalanced quotes of the table name (`b_{{...}}"."aws-s3.b_{{...}}.journal"`) were replaced with the fully qualified form `"s3tablescatalog/aws-s3"."b_{{general-purpose-bucket-name}}"."journal"` that the example queries page uses (https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-example-queries.html).
- Adapted from the official docs: both queries select `key` while grouping only by `object_tags['SensitivityLevel']`, which fails on Athena (a non-aggregated, non-grouped column); `GROUP BY key` was added (the official `key` projection is kept), so the result lists each new object with its sensitivity level.

## Related

- [working-with-objects](./README.md)
- [metadata-tables-bucket-integration](./metadata-tables-bucket-integration.md)
- [metadata-tables-example-queries](./metadata-tables-example-queries.md)
- [metadata-tables-bucket-query-permissions](./metadata-tables-bucket-query-permissions.md)
