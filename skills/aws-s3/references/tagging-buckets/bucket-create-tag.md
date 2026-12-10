---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-create-tag.html
---

# Creating general purpose buckets with tags

## Signature / Usage

You can tag Amazon S3 general purpose buckets when you create them. There is no additional charge for using tags on buckets beyond the standard S3 API request rates. For more information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/). For more information about tagging buckets, see [Using tags with S3 general purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/buckets-tagging.html).

### Permissions

To create a bucket with tags, you must have the following permissions:
- `s3:CreateBucket`
- `s3:TagResource`

Amazon S3 Console and CloudFormation now use this capability to create buckets with tags.

### Troubleshooting errors

If you encounter an error when attempting to create a bucket with tags, you can do the following:
- Verify that you have the required [Permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-create-tag.html#bucket-create-tag-permissions) to create the bucket and add a tag to it.
- Check your IAM policy for `aws:TagKeys` or `aws:RequestTag/key-name` condition keys. You might be required to label your buckets only with specific tag keys and values. For more information, see [Using tags for attribute-based access control (ABAC)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#using-tags-for-abac).

> [!NOTE]
> Amazon S3 and CloudFormation now use this capability to create buckets with tags. When creating buckets with tags, note that tag-based conditions to access your bucket using `aws:ResourceTag` and `s3:BucketTag` condition keys are applicable only after you enable ABAC on the bucket. To learn more, see [Enabling ABAC in general purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/buckets-tagging-enable-abac.html).

### Steps

You can create a bucket with tags applied by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and AWS SDKs.

### Using the S3 console

To create a bucket with tags using the Amazon S3 console:

1. Sign in to Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **buckets**.

1. Choose **create bucket** to create a new bucket.

1. Create a bucket a general purpose bucket as you normally would; see [Creating a general purpose bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/create-bucket-overview.html).

1. On the **Create bucket** page, **Tags** is an option when creating a new bucket.

1. Enter a name for the bucket. For more information, see [General purpose bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html).

1. Choose **Add new Tag** to open the Tags editor and enter a tag key-value pair. The tag key is required, but the value is optional.

1. To add another tag, select **Add new Tag** again. You can enter up to 50 tag key-value pairs.

1. After you complete specifying the options for your new bucket, choose **Create bucket**.

### Using the REST API

For information about the Amazon S3 REST API support for creating a general purpose bucket with tags, see the following section in the *Amazon Simple Storage Service API Reference*:
- [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html)

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

The following CLI example shows you how to create a bucket with tags by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

When you create a bucket, you must provide configuration details and use the following naming convention: `{{amzn-s3-demo-bucket}}`

**Request:**

Adapted (not in the official docs): the stray double quote at the end of the command is removed.

```bash
aws s3api create-bucket \
--bucket {{mybucket}} \
--create-bucket-configuration 'LocationConstraint=us-west-2,Tags=[{Key={{MyTagKey}},Value={{MyTagValue}}}]' --region us-west-2
```

**Response:**

```json
{
  "Location": "http://{{mybucket}}s3.amazonaws.com/"
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-create-tag.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-create-tag.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: SDK for Java 2.x (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Omitted: the "SDK for Java 2.x" example under "Using the AWS SDKs", which is Java code.
- Adapted (not in the official docs): the source ends the `aws s3api create-bucket` command with `--region us-west-2"`, which leaves a double quote unbalanced in a shell; the quote is removed.

## Related

- [tagging-buckets](./README.md)
- [Enabling ABAC in general purpose buckets](./buckets-tagging-enable-abac.md)
- [Adding a tag to a bucket](./bucket-tag-add.md)
- [Viewing bucket tags](./bucket-tag-view.md)
- [Deleting a tag from a bucket](./bucket-tag-delete.md)
