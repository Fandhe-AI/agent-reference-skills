---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory-athena-query.html
---

# Querying Amazon S3 Inventory with Amazon Athena

## Signature / Usage

You can query Amazon S3 Inventory files with standard SQL queries by using Amazon Athena in all Regions where Athena is available. To check for AWS Region availability, see the [AWS Region Table](https://aws.amazon.com/about-aws/global-infrastructure/regional-product-services/).

Athena can query Amazon S3 Inventory files in [Apache optimized row columnar (ORC)](https://orc.apache.org/), [Apache Parquet](https://parquet.apache.org/), or comma-separated values (CSV) format. For best query speed and lower costs, use ORC-formatted or Parquet-formatted inventory files. ORC and Parquet are columnar file formats designed for [Apache Hadoop](http://hadoop.apache.org/). The columnar format lets the reader read, decompress, and process only the columns that are required for the current query. The ORC and Parquet formats for Amazon S3 Inventory are available in all AWS Regions.

**To use Athena to query Amazon S3 Inventory files**

1. Create an Athena table. For information about creating a table, see [Creating Tables in Amazon Athena](https://docs.aws.amazon.com/athena/latest/ug/creating-tables.html) in the *Amazon Athena User Guide*.

For more information about using Athena, see the [Amazon Athena User Guide](https://docs.aws.amazon.com/athena/latest/ug/).

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/inventory-configure-bops.html

```
CREATE EXTERNAL TABLE {{table_name}}(bucket string, key string, version_id string) PARTITIONED BY (dt string)ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'STORED AS INPUTFORMAT 'org.apache.hadoop.hive.ql.io.SymlinkTextInputFormat' OUTPUTFORMAT 'org.apache.hadoop.hive.ql.io.IgnoreKeyTextOutputFormat' LOCATION '{{Copied S3 URI}}';
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory-athena-query.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory-athena-query.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the sample `CREATE EXTERNAL TABLE` templates for ORC-formatted, Parquet-formatted, and CSV-formatted inventory reports, with the step that introduces them. They are described as including all the optional fields but have no `intelligent_tiering_reference_date` column, and its column position is not stated in the source (CSV columns, and ORC columns by default in Athena, are read by position).
- Omitted: the example queries for report dates and encryption status, and the Object ACL query examples, with the step and paragraph that introduce them. They use `#` comments, which no Athena documentation lists as SQL comment syntax; the query for grantees in addition to the object owner also selects an undefined column (`objectowner`) and skips Group grants, which have no `canonicalId`.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/inventory-configure-bops.html (retrieved 2026-12-02): with the sample queries omitted, the page has no code, so the verbatim Athena `CREATE EXTERNAL TABLE` for an S3 Inventory report from that page is borrowed.
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.

## Related

- [README](./README.md)
- [Cataloging and analyzing your data with S3 Inventory](./storage-inventory.md)
- [Configuring Amazon S3 Inventory](./configure-inventory.md)
- [Locating your inventory list](./storage-inventory-location.md)
- [Setting up Amazon S3 Event Notifications for inventory completion](./storage-inventory-notification.md)
- [Converting empty version ID strings in Amazon S3 Inventory reports to null strings](./inventory-configure-bops.md)
- [Working with the Object ACL field](./objectacl.md)
