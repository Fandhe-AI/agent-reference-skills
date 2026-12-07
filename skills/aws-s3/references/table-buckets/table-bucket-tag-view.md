---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-bucket-tag-view.html
---

# Viewing table bucket tags

## Signature / Usage

You can view or list tags applied to Amazon S3 table buckets. For more information about tagging table buckets, see [Using tags with S3 table buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-bucket-tagging.html).

### Permissions

To view tags applied to a table bucket, you must have the following permission:
- `s3tables:ListTagsForResource`

### Troubleshooting errors

If you encounter an error when attempting to list or view the tags of a table bucket, you can do the following:
- Verify that you have the required [Permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-bucket-tag-view.html#table-bucket-tag-view-permissions) to view the tags of the table bucket.

### Steps

You can view tags applied to table buckets by using the Amazon S3 Console, the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and the AWS SDKs.

### Using the S3 console

To view tags applied to a table bucket using the Amazon S3 console:

1. Sign in to the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Table buckets**.

1. Choose the table bucket name.

1. Choose the **Properties** tab.

1. Scroll to the **Tags** section to view all of the tags applied to the table bucket.

1. The **Tags** section shows the **User-defined tags** by default. You can select the **AWS-generated tags** tab to view tags applied to your table bucket by AWS services.

### Using the REST API

For information about the Amazon S3 REST API support for viewing the tags applied to a table bucket, see the following section in the *Amazon Simple Storage Service API Reference*:
- [ListTagsforResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3Buckets_ListTagsForResource.html)

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

The following CLI example shows you how to view tags applied to a table bucket. To use the command replace the {{user input placeholders}} with your own information.

**Request:**

Adapted (not in the official docs): the ARN prefix `arn:aws::s3tables:` is written `arn:aws:s3tables:`, and the table part of the ARN is removed (the page lists the tags of a table bucket).

```bash
aws --region {{us-west-2}} \
s3tables list-tags-for-resource \
--resource-arn arn:aws:s3tables:{{us-west-2}}:{{111122223333}}:bucket/{{amzn-s3-demo-table-bucket}}
```

**Response - tags present:**

```json
{
    "tags": {
        "project": "Trinity",
        "code": "123456"
    }
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-bucket-tag-view.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-bucket-tag-view.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the source writes the ARN as `arn:aws::s3tables:...` (two colons after `aws`); the Service Authorization Reference for Amazon S3 Tables (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3tables.html, as recorded in `references/iam-actions/s3tables.md`, retrieved 2026-12-01) gives the table bucket ARN as `arn:${Partition}:s3tables:${Region}:${Account}:bucket/${TableBucketName}`, so the examples use `arn:aws:s3tables:...`.
- Adapted (not in the official docs): the source `list-tags-for-resource` example uses a table ARN (`.../bucket/{{amzn-s3-demo-table-bucket}}/table/{{example_table}}`), but the page and the sentence before the example are about the tags of a table bucket; the Service Authorization Reference for Amazon S3 Tables (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3tables.html, as recorded in `references/iam-actions/s3tables.md`, retrieved 2026-12-01) gives the table bucket ARN as `arn:${Partition}:s3tables:${Region}:${Account}:bucket/${TableBucketName}`, so the example uses the table bucket ARN.
- Omitted: the source's "Response - no tags present" example (`{"Tags": []}`). The `ListTagsForResourceResponse` of the Amazon S3 Tables API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3tables/service/2018-05-10/s3tables-2018-05-10.json, as recorded in `references/api/s3tables/operations-1.md`) has a lowercase `tags` member of type `map<string, string>`, not a `Tags` list, and the exact response for a resource without tags is not documented, so the example is omitted.
- In-page links of the source are written as absolute URLs of this page's source (`https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-bucket-tag-view.html#<anchor>`); the anchors are the section IDs of the original HTML page, which this page's headings do not have.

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
- [Use Amazon S3 system tables](./use-amazon-s3-system-tables.md)
- [Amazon S3 system tables schema and example queries](./s3-system-tables-schema.md)
- [Using tags with S3 table buckets](./table-bucket-tagging.md)
- [Creating table buckets with tags](./table-bucket-create-tag.md)
- [Adding a tag to a table bucket](./table-bucket-tag-add.md)
- [Deleting a tag from a table bucket](./table-bucket-tag-delete.md)
