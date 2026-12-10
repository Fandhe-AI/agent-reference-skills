---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-s3-tables-naming.html
---

# Table naming for S3 Storage Lens export to S3 Tables

## Signature / Usage

When you export S3 Storage Lens metrics to S3 Tables, the tables are organized using Apache Iceberg catalog conventions with specific naming patterns to ensure compatibility and organization.

### Table location structure

The complete table location follows this pattern:

```
s3tablescatalog/aws-s3/<namespace>/<table-name>
```

#### Table bucket name

 **Table Bucket:** `aws-s3`

The S3 Storage Lens export uses the `aws-s3` table bucket, which is the designated bucket for AWS S3-related system tables.

#### Catalog name

 **Catalog:** `s3tablescatalog/aws-s3`

S3 Storage Lens tables are stored in the S3 catalog because Storage Lens provides insights about three types of S3 resources:
- Storage metrics
- Bucket properties
- API usage metrics

### Namespace naming convention

Namespaces organize tables within the catalog. For S3 Storage Lens, the namespace is derived from your Storage Lens configuration ID.

#### Standard namespace format

For Storage Lens configuration IDs without uppercase letters:

```
lens_<configuration-id>_exp
```

 **Example:** If your configuration ID is `my-lens-config`, the namespace will be:

```
lens_my-lens-config_exp
```

#### Namespace format for uppercase letters

Storage Lens configuration IDs can contain uppercase letters (`A-Z`), but S3 Tables namespaces only support lowercase letters, numbers, hyphens (`-`), and underscores (`_`). When your configuration ID contains uppercase letters, they are converted to lowercase letters, and a hash suffix is added for uniqueness:

```
lens_<lowercase-configuration-id>_exp_<7-char-hash>
```

 **Example:** If your configuration ID is `my-LENS-config`, the namespace will be:

```
lens_my-lens-config_exp_6525c97
```

Where `6525c97` is the first 7 characters of the SHA-1 hash of the original configuration ID.

### Complete examples

For a Storage Lens configuration with ID `production-metrics`:
- **Table Bucket:** `aws-s3`
- **Catalog:** `s3tablescatalog/aws-s3`
- **Namespace:** `lens_production-metrics_exp`
- **Full Path:** `s3tablescatalog/aws-s3/lens_production-metrics_exp/<table-name>`

For a Storage Lens configuration with ID `prod-US-east-metrics`:
- **Table Bucket:** `aws-s3`
- **Catalog:** `s3tablescatalog/aws-s3`
- **Namespace:** `lens_prod-us-east-metrics_exp_870e72d` (with hash)
- **Full Path:** `s3tablescatalog/aws-s3/lens_prod-us-east-metrics_exp_870e72d/<table-name>`

## Options / Props

### Table types

The following table shows the different types of tables created for S3 Storage Lens exports:

| Catalog | Namespace | S3 table name | Description |
| --- | --- | --- | --- |
| s3tablescatalog/aws-s3 | lens\_<conf\_name>\_exp[\_<hash>] | default\_storage\_metrics | This table contains the storage metrics for your Storage Lens configuration. |
| s3tablescatalog/aws-s3 | lens\_<conf\_name>\_exp[\_<hash>] | default\_activity\_metrics | This table contains the activity metrics for your Storage Lens configuration. |
| s3tablescatalog/aws-s3 | lens\_<conf\_name>\_exp[\_<hash>] | expanded\_prefixes\_storage\_metrics | This table contains the storage metrics for all the prefixes in your Storage Lens configuration. |
| s3tablescatalog/aws-s3 | lens\_<conf\_name>\_exp[\_<hash>] | expanded\_prefixes\_activity\_metrics | This table contains the activity metrics for all the prefixes in your Storage Lens configuration. |
| s3tablescatalog/aws-s3 | lens\_<conf\_name>\_exp[\_<hash>] | bucket\_property\_metrics | This table contains the bucket property metrics for all the buckets in your Storage Lens configuration. |

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-s3-tables-naming.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-s3-tables-naming.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The source's "Next steps" link list is omitted.

## Related

- [README](./README.md)
- [Monitoring your storage activity and usage with Amazon S3 Storage Lens](./storage-lens.md)
- [Exporting S3 Storage Lens metrics to S3 Tables](./storage-lens-s3-tables-export.md)
- [Understanding S3 Storage Lens table schemas](./storage-lens-s3-tables-schemas.md)
- [Permissions for S3 Storage Lens tables](./storage-lens-s3-tables-permissions.md)
- [Querying S3 Storage Lens data with analytics tools](./storage-lens-s3-tables-querying.md)
- [Using AI assistants with S3 Storage Lens tables](./storage-lens-s3-tables-ai-tools.md)
