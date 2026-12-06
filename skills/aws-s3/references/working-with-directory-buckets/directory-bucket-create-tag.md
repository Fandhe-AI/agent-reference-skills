---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-create-tag.html
---

# Creating directory buckets with tags

## Signature / Usage

You can tag Amazon S3 directory buckets when you create them. There is no additional charge for using tags on directory buckets beyond the standard S3 API request rates. For more information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/). For more information about tagging directory buckets, see [Using tags with S3 directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-tagging.html).

### Permissions

To create a directory bucket with tags, you must have the following permissions:
- `s3express:CreateBucket`
- `s3express:TagResource`

### Troubleshooting errors

If you encounter an error when attempting to create a directory bucket with tags, you can do the following:
- Verify that you have the required [Permissions](#create-tag-permissions) to create the directory bucket and add a tag to it.
- Check your IAM user policy for any attribute-based access control (ABAC) conditions. You may be required to label your directory buckets only with specific tag keys and values. For more information, see [Using tags for attribute-based access control (ABAC)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#using-tags-for-abac).

### Steps

You can create a directory bucket with tags applied by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and AWS SDKs.

### Using the S3 console

To create a directory bucket with tags using the Amazon S3 console:

1. Sign in to Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **directory buckets**.

1. Choose **create bucket** to create a new directory bucket.

1. You can create two types of directory buckets:

   Create a directory bucket in an Availability Zone for a high performance workload. For more information, see [High performance workloads](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-high-performance.html).

   Create a directory bucket in a Local Zone for a data residency workload. For more information, see [Data residency workloads](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-data-residency.html).

1. For both types of directory buckets, on the **Create bucket** page, **Tags** is an option when creating a new directory bucket.

1. Enter a name for the bucket. For more information, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html).

1. Choose **Add new Tag** to open the Tags editor and enter a tag key-value pair. The tag key is required, but the value is optional.

1. To add another tag, select **Add new Tag** again. You can enter up to 50 tag key-value pairs.

1. After you complete specifying the options for your new directory bucket, choose **Create bucket**.

### Using the REST API

For information about the Amazon S3 REST API support for creating a directory bucket with tags, see the following section in the *Amazon Simple Storage Service API Reference*:
- [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html)

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

The following CLI example shows you how to create a directory bucket with tags by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

When you create a directory bucket you must provide configuration details and use the following naming convention: `{{bucket-base-name}}--{{zone-id}}--x-s3`

**Request:**

```bash
aws s3api create-bucket \
--bucket {{{{bucket-base-name}}--{{zone-id}}--x-s3}} \
--create-bucket-configuration "Location={Type=AvailabilityZone,Name={{zone-id}}},Bucket={DataRedundancy=SingleAvailabilityZone,Type=Directory},Tags=[{Key={{mykey1}},Value={{myvalue1}}}, {Key={{mykey2}},Value={{myvalue2}}}]"
```

**Response:**

```json
{
  "Location": "http://bucket--{{use1-az4}}--x-s3.s3express-{{use1-az4}}.{{us-east-1}}.amazonaws.com/"
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-create-tag.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-create-tag.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- In the CLI example, `{{...}}` marks a placeholder to replace and the single `}` after it closes the `{Key=...,Value=...}` tag; each tag is one balanced pair of braces.
- Dropped languages: SDK for Java 2.x (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- In-page links of the form `#anchor` are kept as in the source; they point to section anchors of the original HTML page, which this skill does not reproduce, so they may not resolve here.
<!-- markdownlint-disable-file MD051 -->

## Related

- [working-with-directory-buckets](./README.md)
- [Using tags with S3 directory buckets](./directory-buckets-tagging.md)
- [Adding a tag to a directory bucket](./directory-bucket-tag-add.md)
- [Viewing directory bucket tags](./directory-bucket-tag-view.md)
- [Deleting a tag from a directory bucket](./directory-bucket-tag-delete.md)
- [Creating directory buckets in an Availability Zone](./directory-bucket-create.md)
