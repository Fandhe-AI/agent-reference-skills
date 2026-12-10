---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-tag-add.html
---

# Adding a tag to a bucket

## Signature / Usage

You can add tags to Amazon S3 buckets and modify these tags. There is no additional charge for using tags on buckets beyond the standard S3 API request rates. For more information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/). For more information about tagging buckets, see [Using tags with S3 general purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/buckets-tagging.html).

### Permissions

To add a tag to a bucket, you must have the following permission:
- `s3:TagResource`

### Troubleshooting errors

If you encounter an error when attempting to add a tag to a bucket, you can do the following:
- Verify that you have the required [Permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-tag-add.html#bucket-tag-add-permissions) to add a tag to a bucket.
- If you attempted to add a tag key that starts with the AWS reserved prefix `aws:`, change the tag key and try again.

### Steps

You can add tags to buckets by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and AWS SDKs.

### Using the S3 console

To add tags to a bucket using the Amazon S3 console:

1. Sign in to Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **buckets**.

1. Choose the bucket name.

1. Choose the **Properties** tab.

1. Scroll to the **Tags** section and choose **Add new Tag**.

1. This opens the **Add Tags** page. You can enter up to 50 tag key value pairs.

1. If you add a new tag with the same key name as an existing tag, the value of the new tag overrides the value of the existing tag.

1. You can also edit the values of existing tags on this page.

1. After you have added the tag(s), choose **Save changes**.

### Using the REST API

For information about the Amazon S3 REST API support for adding tags to a general purpose bucket, see the following section in the *Amazon Simple Storage Service API Reference*:
- [TagResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_TagResource.html)

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

The following CLI example shows you how to add tags to a general purpose bucket by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

**Request:**

```bash
aws s3control tag-resource --resource-arn arn:aws:s3:::amzn-s3-demo-bucket --region us-east-2 --account-id 444455556666 --tags '[{"Key":"mykey","Value":"myvalue"}]'
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-tag-add.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-tag-add.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: SDK for Java 2.x (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Omitted: the "SDK for Java 2.x" example under "Using the AWS SDKs", which is Java code.

## Related

- [tagging-buckets](./README.md)
- [Enabling ABAC in general purpose buckets](./buckets-tagging-enable-abac.md)
- [Creating general purpose buckets with tags](./bucket-create-tag.md)
- [Viewing bucket tags](./bucket-tag-view.md)
- [Deleting a tag from a bucket](./bucket-tag-delete.md)
