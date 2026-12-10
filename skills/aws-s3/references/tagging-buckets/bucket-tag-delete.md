---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-tag-delete.html
---

# Deleting a tag from a bucket

## Signature / Usage

You can remove tags from S3 buckets. An AWS tag is a key-value pair that holds metadata about resources, in this case Amazon S3 buckets. For more information about tags, see [Using tags with S3 general purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/buckets-tagging.html).

> [!NOTE]
> If you delete a tag and later learn that it was being used to track costs or for access control, you can add the tag back to the bucket.

### Permissions

To delete a tag from a bucket, you must have the following permission:
- `s3:UntagResource`

### Troubleshooting errors

If you encounter an error when attempting to delete a tag from a bucket, you can do the following:
- Verify that you have the required [Permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-tag-delete.html#bucket-tag-delete-permissions) to delete a tag from a bucket.

### Steps

You can delete tags from buckets by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and AWS SDKs.

### Using the S3 console

To delete tags from a bucket using the Amazon S3 console:

1. Sign in to Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **buckets**.

1. Choose the bucket name.

1. Choose the **Properties** tab.

1. Scroll to the **Tags** section and select the checkbox next to the tag or tags that you would like to delete.

1. Choose **Delete**.

1. The **Delete user-defined tags** pop-up appears and asks you to confirm the deletion of the tag or tags you selected.

1. Choose **Delete** to confirm.

### Using the REST API

For information about the Amazon S3 REST API support for deleting tags from a general purpose bucket, see the following section in the *Amazon Simple Storage Service API Reference*:
- [UnTagResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_UntagResource.html)

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

The following CLI example shows you how to delete tags from a general purpose bucket by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

**Request:**

Adapted (not in the official docs): the ARN prefix `arn:aws::s3:::` is written `arn:aws:s3:::`.

```bash
aws s3control untag-resource \
--resource-arn arn:aws:s3:::{{amzn-s3-demo-bucket}} --region {{us-east-2}} --account-id {{111122223333}} \
--tag-keys "{{tagkey1}}" "{{tagkey2}}"
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-tag-delete.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-tag-delete.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: SDK for Java 2.x (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Omitted: the "SDK for Java 2.x" example under "Using the AWS SDKs", which is Java code.
- Adapted (not in the official docs): the source writes the ARN as `arn:aws::s3:::{{amzn-s3-demo-bucket}}` (two colons after `aws`); the bucket ARN form `arn:aws:s3:::amzn-s3-demo-bucket` of the page "Adding a tag to a bucket" of this skill is used.
- Destructive: `aws s3control untag-resource` removes the listed tag keys from the bucket; the source notes that a deleted tag can be added back if it was used to track costs or for access control.

## Related

- [tagging-buckets](./README.md)
- [Enabling ABAC in general purpose buckets](./buckets-tagging-enable-abac.md)
- [Creating general purpose buckets with tags](./bucket-create-tag.md)
- [Adding a tag to a bucket](./bucket-tag-add.md)
- [Viewing bucket tags](./bucket-tag-view.md)
