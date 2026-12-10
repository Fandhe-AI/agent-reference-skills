---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-tag-view.html
---

# Viewing bucket tags

## Signature / Usage

You can view or list tags applied to S3 buckets. For more information about tags, see [Using tags with S3 general purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/buckets-tagging.html).

### Permissions

To view tags applied to a bucket, you must have the following permission:
- `s3:ListTagsForResource`

### Troubleshooting errors

If you encounter an error when attempting to list or view the tags of a bucket, you can do the following:
- Verify that you have the required [Permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-tag-view.html#bucket-tag-view-permissions) to view or list the tags of the bucket.

### Steps

You can view tags applied to buckets by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and AWS SDKs.

### Using the S3 console

To view tags applied to a bucket using the Amazon S3 console:

1. Sign in to Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **buckets**.

1. Choose the bucket name.

1. Choose the **Properties** tab.

1. Scroll to the **Tags** section to view all of the tags applied to the general purpose bucket.

1. The **Tags** section shows the **User-defined tags** by default. You can select the **AWS-generated tags** tab to view tags applied to your bucket by AWS services.

### Using the REST API

For information about the Amazon S3 REST API support for viewing the tags applied to a general purpose bucket, see the following section in the *Amazon Simple Storage Service API Reference*:
- [ListTagsforResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListTagsForResource.html)

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

The following CLI example shows you how to view tags applied to a bucket. To use the command replace the {{user input placeholders}} with your own information.

**Request:**

Adapted (not in the official docs): the `--resource-arn` is written as the general purpose bucket ARN `arn:aws:s3:::{{amzn-s3-demo-bucket}}` and the trailing backslash is removed.

```bash
aws s3control list-tags-for-resource \
--account-id {{111122223333}} \
--resource-arn arn:aws:s3:::{{amzn-s3-demo-bucket}}
```

**Response - tags present:**

```json
{
  "Tags": [
      {
          "Key": "{{MyKey1}}",
          "Value": "{{MyValue1}}"
      },
      {
          "Key": "{{MyKey2}}",
          "Value": "{{MyValue2}}"
      },
      {
          "Key": "{{MyKey3}}",
          "Value": "{{MyValue3}}"
      }
  ]
}
```

**Response - no tags present:**

```json
{
  "Tags": []
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-tag-view.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-tag-view.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: SDK for Java 2.x (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Omitted: the "SDK for Java 2.x" example under "Using the AWS SDKs" and the sentence that introduces it, which is Java code.
- Adapted (not in the official docs): the source writes `--resource-arn arn:aws::s3:{{us-east-1}}:{{444455556666}}:bucket/prefix--{{use1-az4}}--x-s3 \` (two colons after `aws`, a directory-bucket-style name, and a trailing backslash with no following line); this page is about general purpose buckets, whose ARN form `arn:aws:s3:::amzn-s3-demo-bucket` is the one used by the command on the page "Adding a tag to a bucket" of this skill, so that form is used.

## Related

- [tagging-buckets](./README.md)
- [Enabling ABAC in general purpose buckets](./buckets-tagging-enable-abac.md)
- [Creating general purpose buckets with tags](./bucket-create-tag.md)
- [Adding a tag to a bucket](./bucket-tag-add.md)
- [Deleting a tag from a bucket](./bucket-tag-delete.md)
