---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-bucket-policy.html
---

# Managing table bucket policies

## Signature / Usage

You can add, delete, update, and view bucket policies for Amazon S3 table buckets by using the Amazon S3 REST API, AWS SDKs, and the AWS Command Line Interface (AWS CLI). For more information, see the following topics.

For more information, see the following topics. For more information about supported AWS Identity and Access Management (IAM) actions and condition keys for Amazon S3 Tables, see [Access management for S3 Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-setting-up.html). For example bucket policies for table buckets, see [Resource-based policies for S3 Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-resource-based-policies.html).

> [!NOTE]
> The table bucket policy provides access to the tables stored in the bucket. Table bucket policies don't apply to tables owned by other accounts.

### Adding a table bucket policy

To add a bucket policy to a table bucket, use the following AWS CLI example.

#### Using the AWS CLI

This example shows how to create a table bucket policy by using the AWS CLI. To use the command, replace the `{{user input placeholders}}` with your own information.

```bash
aws s3tables put-table-bucket-policy \
    --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-bucket1}}  \
    --resource-policy {{your-policy-JSON}}
```

#### Using the S3 console

1. Open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Amazon S3**.

1. Choose **Table buckets** and select the table bucket name that you want to add a policy to.

1. Choose the **Permissions** tab.

1. Under **Table bucket policy**, Choose **Edit**.

1. In the policy editor, enter your policy JSON.

1. (Optional) Choose **Policy examples** to see sample policies that you can adapt to your needs.

1. After entering your policy, choose **Save changes**.

### Viewing a table bucket policy

To view the bucket policy that's attached to a table bucket, use the following AWS CLI example.

#### Using the AWS CLI

This example shows how to view the policy that's attached to a table bucket by using the AWS CLI. To use the command, replace the `{{user input placeholders}}` with your own information.

```bash
aws s3tables get-table-bucket-policy --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-bucket1}}
```

#### Using the S3 console

1. Open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Amazon S3**.

1. Choose **Table buckets** and select the table bucket name that you want to view the policy for.

1. Choose the **Permissions** tab.

### Deleting a table bucket policy

To delete a bucket policy that's attached to a table bucket, use the following AWS CLI example.

#### Using the AWS CLI

This example shows how to delete a table bucket policy by using the AWS CLI. To use the command, replace the `{{user input placeholders}}` with your own information.

```bash
aws s3tables delete-table-bucket-policy --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-bucket1}}
```

#### Using the S3 console

1. Open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Amazon S3**.

1. Choose **Table buckets** and select the table bucket name that you want to delete a policy for.

1. Choose the **Permissions** tab.

1. Under **Table bucket policy**, choose **Delete**.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-bucket-policy.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-bucket-policy.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The `delete-table-bucket-policy` command removes the policy of the table bucket given in `--table-bucket-arn`; keep that target when adapting the examples.

## Related

- [table-buckets](./README.md)
- [Tutorial: Getting started with S3 Tables](./s3-tables-getting-started.md)
- [Table buckets](./s3-tables-buckets.md)
- [Amazon S3 table bucket, table, and namespace naming rules](./s3-tables-buckets-naming.md)
- [Creating a table bucket](./s3-tables-buckets-create.md)
- [Deleting a table bucket](./s3-tables-buckets-delete.md)
- [Viewing details about an Amazon S3 table bucket](./s3-tables-buckets-details.md)
- [Working with AWS managed table buckets](./s3-tables-aws-managed-buckets.md)
- [Working with system tables](./working-with-system-tables.md)
- [Use Amazon S3 system tables](./use-amazon-s3-system-tables.md)
- [Amazon S3 system tables schema and example queries](./s3-system-tables-schema.md)
- [Using tags with S3 table buckets](./table-bucket-tagging.md)
- [Creating table buckets with tags](./table-bucket-create-tag.md)
- [Adding a tag to a table bucket](./table-bucket-tag-add.md)
- [Viewing table bucket tags](./table-bucket-tag-view.md)
- [Deleting a tag from a table bucket](./table-bucket-tag-delete.md)
