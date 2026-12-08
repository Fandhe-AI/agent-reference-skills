---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-create-tag.html
---

# Creating access points with tags

## Signature / Usage

You can tag access points when you create them. There is no additional charge for using tags on access points beyond the standard S3 API request rates. For more information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/). For more information about tagging access points, see [Using tags with S3 Access Points for general purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tagging.html).

### Permissions

To create an access point with tags, you must have the following permissions:
- `s3:CreateAccessPoint`
- `s3:TagResource`

### Troubleshooting errors

If you encounter an error when attempting to create an access point with tags, you can do the following:
- Verify that you have the required [Permissions](#access-points-create-tag-permissions) to create the access point and add a tag to it.
- Check your IAM user policy for any attribute-based access control (ABAC) conditions. You may be required to label your access points only with specific tag keys and values. For more information, see [Using tags for attribute-based access control (ABAC)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#using-tags-for-abac).

### Steps

You can create an access point with tags applied by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and AWS SDKs.

### Using the S3 console

To create an access point with tags using the Amazon S3 console:

1. Sign in to Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Access Points (General Purpose Buckets)**.

1. Choose **create access point** to create a new access point.

1. On the **Create access point** page, **Tags** is an option when creating a new access point.

1. Enter a name for the access point. For more information, see [Access points naming rules, restrictions, and limitations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-restrictions-limitations-naming-rules.html).

1. Choose **Add new Tag** to open the **Tags** editor and enter a tag key-value pair. The tag key is required, but the value is optional.

1. To add another tag, select **Add new Tag** again. You can enter up to 50 tag key-value pairs.

1. After you complete specifying the options for your new access point, choose **Create access point**.

### Using the REST API

For information about the Amazon S3 REST API support for creating an access point with tags, see the following section in the *Amazon Simple Storage Service API Reference*:
- [CreateAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateAccessPoint.html)

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/creating-access-points.html.

```
aws s3control create-access-point --name {{example-ap}} --account-id {{111122223333}} --bucket {{amzn-s3-demo-bucket}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-create-tag.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-create-tag.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source says "`s3:CreateBucket`"; the same guide's page https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tagging.html (retrieved 2026-12-02) states "To allow tagging during the `CreateAccessPoint` API operation, you must create a policy that includes both the `s3:TagResource` and `s3:CreateAccessPoint` actions.", and the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html, retrieved 2026-12-01; this skill's `references/iam-actions/s3-1.md` and `s3-2.md`) maps `CreateAccessPoint` to `s3:CreateAccessPoint`.
- Omitted: the AWS CLI example that creates an access point with tags and the sentence that introduces it, because it does not run as written: `\ --profile` escapes the space instead of continuing the line, and Bash brace-expands the unquoted `--tags [{Key=...},{Key=...}]` value (the rendered page, retrieved 2026-12-08, shows the same).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/creating-access-points.html (retrieved 2026-12-02): the `create-access-point` command from the S3 User Guide page on creating access points; it creates an access point without tags.
- Dropped languages: SDK for Java 2.x (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- In-page links of the form `#anchor` are kept as in the source; they point to section anchors of the original HTML page, which this skill does not reproduce, so they may not resolve here.
<!-- markdownlint-disable-file MD051 -->

## Related

- [access-control](./README.md)
- [Using tags with S3 Access Points for general purpose buckets](./access-points-tagging.md)
- [Adding a tag to an access point](./access-points-tag-add.md)
- [Viewing access point tags](./access-points-tag-view.md)
- [Deleting a tag from an access point](./access-points-tag-delete.md)
