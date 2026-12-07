---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-tag-delete.html
---

# Deleting a tag from a directory bucket

## Signature / Usage

You can remove tags from S3 directory buckets. An AWS tag is a key-value pair that holds metadata about resources, in this case Amazon S3 directory buckets. For more information about tags, see [Using tags with S3 directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-tagging.html).

> [!NOTE]
> If you delete a tag and later learn that it was being used to track costs or for access control, you can add the tag back to the directory bucket.

### Permissions

To delete a tag from a directory bucket, you must have the following permission:
- `s3express:UntagResource`

### Troubleshooting errors

If you encounter an error when attempting to delete a tag from a directory bucket, you can do the following:
- Verify that you have the required [Permissions](#tag-delete-permissions) to delete a tag from a directory bucket.

### Steps

You can delete tags from directory buckets by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and AWS SDKs.

### Using the S3 console

To delete tags from a directory bucket using the Amazon S3 console:

1. Sign in to Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **directory buckets**.

1. Choose the bucket name.

1. Choose the **Properties** tab.

1. Scroll to the **Tags** section and select the checkbox next to the tag or tags that you would like to delete.

1. Choose **Delete**.

1. The **Delete user-defined tags** pop-up appears and asks you to confirm the deletion of the tag or tags you selected.

1. Choose **Delete** to confirm.

### Using the REST API

For information about the Amazon S3 REST API support for deleting tags from a directory bucket, see the following section in the *Amazon Simple Storage Service API Reference*:
- [UntagResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_UntagResource.html)

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

The following CLI example shows you how to delete tags from a directory bucket by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

**Request:**

Adapted (not in the official docs): the ARN prefix `arn:aws::s3express:` is written `arn:aws:s3express:`, and `--account-id` is written `{{444455556666}}` (the account in the resource ARN).

```bash
aws s3control untag-resource \
--account-id {{444455556666}} \
--resource-arn arn:aws:s3express:{{us-east-1}}:{{444455556666}}:bucket/prefix--{{use1-az4}}--x-s3 \
--tag-keys "{{tagkey1}}" "{{tagkey2}}"
```

**Response:**

```json
{
  "ResponseMetadata": {
    "RequestId": "EXAMPLE123456789",
    "HTTPStatusCode": 204,
    "HTTPHeaders": {
        "date": "Wed, 19 Jun 2025 10:30:00 GMT",
        "content-length": "0"
    },
    "RetryAttempts": 0
  }
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-tag-delete.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-tag-delete.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: SDK for Java 2.x (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Corrected from the official docs: the source's CLI example passes `--account-id {{111122223333}}` for a resource ARN in account `{{444455556666}}`; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30; `references/api/s3-control/operations-2.md`) describes the `UntagResource` `AccountId` as "The Amazon Web Services account ID that owns the resource that you're trying to remove the tags from.", so the example uses `{{444455556666}}`.
- Corrected from the official docs: the source says "UnTagResource"; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30; `references/api/s3-control/operations-2.md`) names the operation `UntagResource`, the operation of the linked API page.
- Adapted (not in the official docs): the source writes the ARN as `arn:aws::s3express:...` (two colons after `aws`); the Service Authorization Reference for Amazon S3 Express (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3express.html, as recorded in `references/iam-actions/s3express.md`, retrieved 2026-12-01) gives the resource ARN formats `arn:${Partition}:s3express:${Region}:${Account}:accesspoint/${AccessPointName}` and `arn:${Partition}:s3express:${Region}:${Account}:bucket/${BucketName}`, so the examples use `arn:aws:s3express:...`.
- The `untag-resource` example removes the tags named in `--tag-keys` from the resource; keep the `--account-id`, `--resource-arn` and `--tag-keys` targets when adapting it.
- In-page links of the form `#anchor` are kept as in the source; they point to section anchors of the original HTML page, which this skill does not reproduce, so they may not resolve here.
<!-- markdownlint-disable-file MD051 -->

## Related

- [working-with-directory-buckets](./README.md)
- [Using tags with S3 directory buckets](./directory-buckets-tagging.md)
- [Creating directory buckets with tags](./directory-bucket-create-tag.md)
- [Adding a tag to a directory bucket](./directory-bucket-tag-add.md)
- [Viewing directory bucket tags](./directory-bucket-tag-view.md)
- [Creating directory buckets in an Availability Zone](./directory-bucket-create.md)
