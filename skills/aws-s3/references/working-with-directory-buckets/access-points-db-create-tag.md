---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-db-create-tag.html
---

# Creating access points for directory buckets with tags

## Signature / Usage

You can tag Amazon S3 Access Points for directory buckets when you create them. For additional information, see [Using tags with S3 Access Points for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-db-tagging.html).

### Permissions

To create an access point for directory buckets with tags, you must have the following permissions:
- `s3express:CreateAccessPoint`
- `s3express:TagResource`

### Troubleshooting errors

If you encounter an error when attempting to create an access point for directory buckets with tags, you can do the following:
- Verify that you have the required [Permissions](#access-points-db-create-tag-permissions) to create the access point for directory buckets and add a tag to it.
- Check your IAM user policy for any attribute-based access control (ABAC) conditions. You may be required to label your access points for directory buckets only with specific tag keys and values. For more information, see [Using tags for attribute-based access control (ABAC)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#using-tags-for-abac).

### Steps

You can create an access point for directory buckets with tags applied by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and AWS SDKs.

### Using the S3 console

To create an access point for directory buckets with tags using the Amazon S3 console:

1. Sign in to Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Access Points (Directory Buckets)**.

1. Choose **create access point** to create a new access point.

1. Enter a name for the access point. For more information, see [Access points for directory buckets naming rules, restrictions, and limitations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-restrictions-limitations-naming-rules.html).

1. On the **Create access point** page, **Tags** is an option when creating a new access point.

1. Choose **Add new Tag** to open the Tags editor and enter a tag key-value pair. The tag key is required, but the value is optional.

1. To add another tag, select **Add new Tag** again. You can enter up to 50 tag key-value pairs.

1. After you complete specifying the options for your new access point, choose **Create access point**.

### Using the REST API

For information about the Amazon S3 REST API support for creating a directory bucket with tags, see the following section in the *Amazon Simple Storage Service API Reference*:
- [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html)

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

The following CLI example shows you how to create an access point for directory buckets with tags by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

When you create an access point for directory buckets you must provide configuration details and use the following naming convention: `{{my-access-point}}--{{zone-id}}--xa-s3`

**Request:**

Adapted (not in the official docs): the space after the backslash that ends the `--account-id` line is removed, and the `--name` value ends in `--{{zone-id}}--xa-s3`.

```bash
aws s3control create-access-point \
--account-id {{111122223333}} \
--name {{{{my-access-point}}}}--{{zone-id}}--xa-s3 \
--bucket {{{{amzn-s3-demo-bucket}}--{{zone-id}}--x-s3}} \
--profile personal \
--tags Key={{key1}},Value={{value1}} Key={{MyKey2}},Value={{value2}} \
--region {{region}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-db-create-tag.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-db-create-tag.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: SDK for Java 2.x (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Corrected from the official docs: the source says "{{my-access-point}}"; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30; `references/api/s3-control/operations-1.md`) states for the `CreateAccessPoint` `Name` that "For directory buckets, the access point name must consist of a base name that you provide and suffix that includes the `ZoneID` (Amazon Web Services Availability Zone or Local Zone) of your bucket location, followed by `--xa-s3`.", so the naming convention and the `--name` value end in `--{{zone-id}}--xa-s3`.
- Adapted (not in the official docs): the source has a space after the backslash that ends the `--account-id` line, so the shell does not continue the command; the space is removed.
- Caution: the "Using the REST API" section points to `CreateBucket`, which creates a directory bucket, while this page creates an access point (the CLI example uses `create-access-point`); the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30; `references/api/s3-control/operations-1.md`) gives `CreateAccessPoint` a `Tags` member: "An array of tags that you can apply to an access point."
- In-page links of the form `#anchor` are kept as in the source; they point to section anchors of the original HTML page, which this skill does not reproduce, so they may not resolve here.
<!-- markdownlint-disable-file MD051 -->

## Related

- [working-with-directory-buckets](./README.md)
- [Using tags with S3 Access Points for directory buckets](./access-points-db-tagging.md)
- [Adding a tag to an access point for directory buckets](./access-points-db-tag-add.md)
- [Viewing the tags of an access point for directory buckets](./access-points-db-tag-view.md)
- [Deleting a tag from an access point for directory buckets](./access-points-db-tag-delete.md)
- [Managing access to shared datasets in directory buckets with access points](./access-points-directory-buckets.md)
- [Creating access points for directory buckets](./creating-access-points-directory-buckets.md)
