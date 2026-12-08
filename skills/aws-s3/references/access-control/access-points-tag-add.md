---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tag-add.html
---

# Adding a tag to an access point

## Signature / Usage

You can add tags to Amazon S3 Access Points and modify these tags. There is no additional charge for using tags on access points beyond the standard S3 API request rates. For more information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/). For more information about tagging access points, see [Using tags with S3 Access Points for general purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tagging.html).

### Permissions

To add a tag to an access point, you must have the following permission:
- `s3:TagResource`

### Troubleshooting errors

If you encounter an error when attempting to add a tag to an access point, you can do the following:
- Verify that you have the required [Permissions](#access-points-tag-add-permissions) to add a tag to an access point.
- If you attempted to add a tag key that starts with the AWS reserved prefix `aws:`, change the tag key and try again.

### Steps

You can add tags to access points by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and AWS SDKs.

### Using the S3 console

To add tags to an access point using the Amazon S3 console:

1. Sign in to Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Access Points (General Purpose Buckets)**.

1. Choose the access point name.

1. Choose the **Properties** tab.

1. Scroll to the **Tags** section and choose **Add new Tag**.

1. This opens the **Add Tags** page. You can enter up to 50 tag key value pairs.

1. If you add a new tag with the same key name as an existing tag, the value of the new tag overrides the value of the existing tag.

1. You can also edit the values of existing tags on this page.

1. After you have added the tag(s), choose **Save changes**.

### Using the REST API

For information about the Amazon S3 REST API support for adding tags to an access point, see the following section in the *Amazon Simple Storage Service API Reference*:
- [TagResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_TagResource.html)

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

The following CLI example shows you how to add tags to an access point by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

**Request:**

Adapted (not in the official docs): the ARN uses the valid `arn:aws:s3:<Region>:<Account>:accesspoint/<name>` form from the Service Authorization Reference (`references/iam-actions/s3-2.md`).

```bash
aws s3control tag-resource \
--account-id {{111122223333}} \
--resource-arn arn:aws:s3:{{region}}:{{111122223333}}:accesspoint/{{{{my-access-point}}}} \
--tags "Key={{key1}},Value={{value1}}"
```

**Response:**

```json
{
  "ResponseMetadata": {
      "RequestId": "EXAMPLE123456789",
      "HTTPStatusCode": 200,
      "HTTPHeaders": {
          "date": "Wed, 19 Jun 2025 10:30:00 GMT",
          "content-length": "0"
      },
      "RetryAttempts": 0
  }
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tag-add.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tag-add.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: SDK for Java 2.x (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Source inconsistency: the source writes the access point ARN as `arn:aws::s3:{{region}}:...` (no partition); the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html, as recorded in `references/iam-actions/s3-2.md`, retrieved 2026-12-01) states that the `accesspoint` resource type ARN is "arn:${Partition}:s3:${Region}:${Account}:accesspoint/${AccessPointName}". The examples on this page use that form.
- In-page links of the form `#anchor` are kept as in the source; they point to section anchors of the original HTML page, which this skill does not reproduce, so they may not resolve here.
<!-- markdownlint-disable-file MD051 -->

## Related

- [access-control](./README.md)
- [Using tags with S3 Access Points for general purpose buckets](./access-points-tagging.md)
- [Creating access points with tags](./access-points-create-tag.md)
- [Viewing access point tags](./access-points-tag-view.md)
- [Deleting a tag from an access point](./access-points-tag-delete.md)
