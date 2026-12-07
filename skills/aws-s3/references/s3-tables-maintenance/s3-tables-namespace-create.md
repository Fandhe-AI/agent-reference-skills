---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-namespace-create.html
---

# Creating a namespace

## Signature / Usage

A table namespace is a logical construct that you group tables under within an Amazon S3 table bucket. Each table belongs to a single namespace. Before creating a table in a table bucket, you must create a namespace to group tables under. You can create a namespace by using the Amazon S3 console, AWS Command Line Interface (AWS CLI), Amazon S3 REST API, AWS SDKs, or integrated query engines.

**Namespace names**

The following naming rules apply to namespaces:
- Names must be between 1 and 255 characters long.
- Names can consist only of lowercase letters, numbers, and underscores (`_`). Underscores aren't allowed at the start or end of namespace names.
- Names must begin and end with a letter or number.
- Names must not contain hyphens (`-`) or periods (`.`).
- A namespace must be unique within a table bucket.
- Namespace names must not start with the reserved prefix `aws`.

For more information about valid namespace names, see [Naming rules for tables and namespaces](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-naming.html#naming-rules-table).

### Using the S3 console and Amazon Athena

The following procedure uses the **Create table with Athena** workflow to create a namespace in the Amazon S3 console. If you don't want to also use Amazon Athena to create a table in your namespace, you can cancel the workflow after creating your namespace.

**To create a namespace**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Table buckets**.

1. On the **Table buckets** page, choose the bucket that you want to create a namespace in.

1. On the bucket details page, choose **Create table with Athena**.

1. In the **Create table with Athena** dialog box, choose **Create a namespace**, and then choose **Create namespace**.

1. Enter a name in the **Namespace name** field. Namespace names must be 1 to 255 characters and unique within the table bucket. Valid characters are a–z, 0–9, and underscores (`_`). Underscores aren't allowed at the start or end of namespace names.

1. Choose **Create namespace**.

1. If you also want to create a table, choose **Create table with Athena**. For more information about creating a table with Athena, see [Using the S3 console and Amazon Athena](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-create.html#create-table-console). If you don't want to create a table right now, choose **Cancel**.

### Using the AWS CLI

This example shows how to create a table namespace by using the AWS CLI. To use this example, replace the `{{user input placeholders}}` with your own information.

```bash
aws s3tables create-namespace \
    --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-bucket1}} \
    --namespace {{example_namespace}}
```

### Using a query engine

You can create a namespace in an Apache Spark session connected to your Amazon S3 table buckets.

This example shows you how to create a namespace by using `CREATE` statements in a query engine integrated with S3 Tables. To use this example, replace the {{user input placeholders}} with your own information.

```
spark.sql("CREATE NAMESPACE IF NOT EXISTS s3tablesbucket.{{my_namespace}}")
```

## Notes

- Corrected from the official docs: the source says "create a table"; the example that follows on the same page (https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-namespace-create.html, retrieved 2026-12-02) runs `CREATE NAMESPACE`, and the page is about creating a namespace, so the body says "create a namespace".
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-namespace-create.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-namespace-create.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [s3-tables-maintenance](./README.md)
- [S3 Tables maintenance](./s3-tables-maintenance-overview.md)
- [S3 Tables maintenance job status](./s3-tables-maintenance-status.md)
- [Maintenance for table buckets](./s3-table-buckets-maintenance.md)
- [Maintenance for tables](./s3-tables-maintenance.md)
- [Record expiration for tables](./s3-tables-record-expiration.md)
- [Considerations and limitations for maintenance jobs](./s3-tables-considerations.md)
- [Cost optimization for tables with Intelligent-Tiering](./tables-intelligent-tiering.md)
- [Table namespaces](./s3-tables-namespace.md)
- [Delete a namespace](./s3-tables-namespace-delete.md)
