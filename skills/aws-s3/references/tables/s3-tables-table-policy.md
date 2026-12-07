---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-table-policy.html
---

# Managing table policies

## Signature / Usage

You can add, delete, update, and view table policies for tables by using the Amazon S3 console, Amazon S3 REST API, AWS SDK and the AWS CLI. For more information, see the following topics. For more information about supported AWS Identity and Access Management (IAM) actions and condition keys for Amazon S3 Tables, see [Access management for S3 Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-setting-up.html). For example table policies, see [Resource-based policies for S3 Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-resource-based-policies.html).

### Adding a table policy

To add a table policy to a table, you can use the Amazon S3 REST API, AWS SDK and the AWS CLI. 

#### Using the AWS CLI

This example shows how to add a policy to a table by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

Adapted (not in the official docs): the command is `put-table-policy` with `--resource-policy` (the source shows `get-table-policy`), and `--table-bucket-arn` is the table bucket ARN without the `/table/{{tableID}}` suffix; the table is selected by `--namespace` and `--name`.

```bash
aws s3tables put-table-policy \
    --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-bucket1}} \
    --namespace {{my-namespace}} \
    --name {{my-table}} \
    --resource-policy file://{{table-policy.json}}
```

#### Using the S3 console

1. Open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Amazon S3**.

1. Choose **Table buckets** and select the table bucket name that contains your table, then select your table from that bucket.

1. Choose the **Permissions** tab.

1. Under **Table policy**, Choose **Edit**.

1. In the policy editor, enter your policy JSON. 

1. (Optional) Choose **Policy examples** to see sample policies that you can adapt to your needs.

1. After entering your policy, choose **Save changes**.

### Viewing a table policy

To view the bucket policy attached to a table, you can use the Amazon S3 REST API, AWS SDK and the AWS CLI. 

#### Using the AWS CLI

This example shows how to view the policy attached to a table by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

```bash
aws s3tables get-table-policy \
    --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/amzn-s3-demo-table-bucket  \
    --namespace {{my-namespace}} \
    --name {{my-table}}
```

#### Using the S3 console

1. Open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Amazon S3**.

1. Choose **Table buckets** and select the table bucket name that contains your table, then select your table from that bucket.

1. Choose the **Permissions** tab.

### Deleting a table policy

To delete a policy attached to a table, you can use the Amazon S3 REST API, AWS SDK and the AWS CLI. 

#### Using the AWS CLI

This example shows how to delete a table policy by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

Adapted (not in the official docs): the flag `--table-ARN` is written `--table-bucket-arn`.

```bash
aws s3tables delete-table-policy \
    --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/amzn-s3-demo-table-bucket \
    --namespace {{your-namespace}} \
    --name {{your-table}}
```

#### Using the S3 console

1. Open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Amazon S3**.

1. Choose **Table buckets** and select the table bucket name that contains your table, then select your table from that bucket.

1. Choose the **Permissions** tab.

1. Under **Table bucket policy**, choose **Delete**.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-table-policy.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-table-policy.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source says "--table-ARN"; the AWS CLI v2.34.38 help for `aws s3tables delete-table-policy` (`aws s3tables delete-table-policy help`, run locally, retrieved 2026-12-07) and the `tableBucketARN` member of `DeleteTablePolicy` in `references/api/s3tables/operations-1.md` show `--table-bucket-arn`.
- The `delete-table-policy` example deletes the policy attached to the table; keep `--table-bucket-arn`, `--namespace` and `--name` when adapting the command.
- Corrected from the official docs: the "Adding a table policy" example in the source runs `aws s3tables get-table-policy` with a `--table-bucket-arn` that ends in `/table/{{tableID}}`; `aws s3tables put-table-policy` takes `--resource-policy` and `--table-bucket-arn` is the table bucket ARN (AWS CLI v2.34.38 help, run locally, retrieved 2026-12-07).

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
- [Deleting an Amazon S3 table](./s3-tables-delete.md)
- [Viewing details about an Amazon S3 table](./s3-tables-table-details.md)
- [Using tags with S3 tables](./table-tagging.md)
- [Creating tables with tags](./table-create-tag.md)
- [Adding a tag to a table](./table-tag-add.md)
- [Viewing table tags](./table-tag-view.md)
- [Deleting a tag from a table](./table-tag-delete.md)
