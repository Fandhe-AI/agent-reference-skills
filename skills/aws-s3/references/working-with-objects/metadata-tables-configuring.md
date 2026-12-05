---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-configuring.html
---

# Configuring metadata tables

## Signature / Usage

Amazon S3 Metadata accelerates data discovery by automatically capturing metadata for the objects in your general purpose buckets and storing it in read-only, fully managed Apache Iceberg tables that you can query. These read-only tables are called *metadata tables*. As objects are added to, updated, and removed from your general purpose buckets, S3 Metadata automatically refreshes the corresponding metadata tables to reflect the latest changes.

With S3 Metadata, you can easily find, store, and query metadata for your S3 objects, so that you can quickly prepare data for use in business analytics, artificial intelligence and machine learning (AI/ML) model training, and more.

To generate and store object metadata in AWS managed metadata tables, you create a metadata table configuration for your general purpose bucket. Amazon S3 is designed to continuously update the metadata tables to reflect the latest changes to your data as long as the configuration is active on the bucket. Additionally, Amazon S3 continuously optimizes your metadata tables to help reduce storage costs and improve analytics query performance.

To create a metadata table configuration, make sure that you have the necessary AWS Identity and Access Management (IAM) permissions to create and manage metadata tables.

To monitor updates to your metadata table configuration, you can use AWS CloudTrail. For more information, see [Amazon S3 bucket-level actions that are tracked by CloudTrail logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cloudtrail-logging-s3-info.html#cloudtrail-bucket-level-tracking).

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-create-configuration.html

```bash
aws s3api create-bucket-metadata-configuration \
--bucket {{amzn-s3-demo-bucket}} \
--metadata-configuration file://./{{metadata-config}}.json \
--region {{us-east-2}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-configuring.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-configuring.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-create-configuration.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page is the entry point for configuring metadata tables and the borrowed command applies a configuration.

## Related

- [working-with-objects](./README.md)
- [metadata-tables-annotation-schema](./metadata-tables-annotation-schema.md)
- [metadata-tables-permissions](./metadata-tables-permissions.md)
- [metadata-tables-inventory-schema](./metadata-tables-inventory-schema.md)
