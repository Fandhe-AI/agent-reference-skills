---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-db-tag-add.html
---

# Adding a tag to an access point for directory buckets

## Signature / Usage

You can add tags to Amazon S3 Access Points for directory buckets and modify these tags. For additional information, see [Using tags with S3 Access Points for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-db-tagging.html).

### Permissions

To add a tag to an access point for directory buckets, you must have the following permission:
- `s3express:TagResource`

### Troubleshooting errors

If you encounter an error when attempting to add a tag to an access point for directory buckets, you can do the following:
- Verify that you have the required [Permissions](#access-points-db-tag-add-permissions) to add a tag to an access point for directory buckets.
- If you attempted to add a tag key that starts with the AWS reserved prefix `aws:`, change the tag key and try again.

### Steps

You can add tags to access points for directory buckets by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and AWS SDKs.

### Using the S3 console

To add tags to an access point for directory buckets using the Amazon S3 console:

1. Sign in to Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Access Points (Directory Buckets)**.

1. Choose the access point name.

1. Choose the **Properties** tab.

1. Scroll to the **Tags** section and choose **Add new Tag**.

1. This opens the **Add Tags** page. You can enter up to 50 tag key value pairs.

1. If you add a new tag with the same key name as an existing tag, the value of the new tag overrides the value of the existing tag.

1. You can also edit the values of existing tags on this page.

1. After you have added the tag(s), choose **Save changes**.

### Using the REST API

For information about the Amazon S3 REST API support for adding tags to an access point for directory buckets, see the following section in the *Amazon Simple Storage Service API Reference*:
- [TagResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_TagResource.html)

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

The following CLI example shows you how to add tags to a directory bucket by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

**Request:**

Adapted (not in the official docs): the ARN prefix `arn:aws::s3express:` is written `arn:aws:s3express:`.

```bash
aws s3control tag-resource \
--account-id {{111122223333}} \
--resource-arn arn:aws:s3express:{{region}}:{{444455556666}}:bucket/prefix--{{use1-az4}}--x-s3 \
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

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-db-tag-add.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-db-tag-add.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: SDK for Java 2.x (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The CLI example's `--account-id` (`{{111122223333}}`) differs from the account in `--resource-arn` (`{{444455556666}}`) as in the source; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30; `references/api/s3-control/operations-2.md`) describes the `TagResource` `AccountId` as "The Amazon Web Services account ID that created the S3 resource that you're trying to add tags to or the requester's account ID."
- Adapted (not in the official docs): the source writes the ARN as `arn:aws::s3express:...` (two colons after `aws`); the Service Authorization Reference for Amazon S3 Express (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3express.html, as recorded in `references/iam-actions/s3express.md`, retrieved 2026-12-01) gives the resource ARN formats `arn:${Partition}:s3express:${Region}:${Account}:accesspoint/${AccessPointName}` and `arn:${Partition}:s3express:${Region}:${Account}:bucket/${BucketName}`, so the examples use `arn:aws:s3express:...`.
- Caution: the CLI example passes a directory bucket ARN (`bucket/prefix--{{use1-az4}}--x-s3`) as `--resource-arn` although this page is about tagging an access point; the access point ARN format in the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3express.html, retrieved 2026-12-01) is `arn:${Partition}:s3express:${Region}:${Account}:accesspoint/${AccessPointName}`.
- In-page links of the form `#anchor` are kept as in the source; they point to section anchors of the original HTML page, which this skill does not reproduce, so they may not resolve here.
<!-- markdownlint-disable-file MD051 -->

## Related

- [working-with-directory-buckets](./README.md)
- [Using tags with S3 Access Points for directory buckets](./access-points-db-tagging.md)
- [Creating access points for directory buckets with tags](./access-points-db-create-tag.md)
- [Viewing the tags of an access point for directory buckets](./access-points-db-tag-view.md)
- [Deleting a tag from an access point for directory buckets](./access-points-db-tag-delete.md)
- [Managing access to shared datasets in directory buckets with access points](./access-points-directory-buckets.md)
- [Creating access points for directory buckets](./creating-access-points-directory-buckets.md)
