---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tag-delete.html
---

# Deleting a tag from an access point

## Signature / Usage

You can remove tags from Amazon S3 Access Points. An AWS tag is a key-value pair that holds metadata about resources, in this case Access Points. For more information about tags, see [Using tags with S3 Access Points for general purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tagging.html).

> [!NOTE]
> If you delete a tag and later learn that it was being used to track costs or for access control, you can add the tag back to the access point.

### Permissions

To delete a tag from an access point, you must have the following permission:
- `s3:UntagResource`

### Troubleshooting errors

If you encounter an error when attempting to delete a tag from an access point, you can do the following:
- Verify that you have the required [Permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-db-tag-delete.html#access-points-db-tag-delete-permissions) to delete a tag from an access point.

### Steps

You can delete tags from access points by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and AWS SDKs.

### Using the S3 console

To delete tags from an access point using the Amazon S3 console:

1. Sign in to Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Access Points (General Purpose Buckets)**.

1. Choose the access point name.

1. Choose the **Properties** tab.

1. Scroll to the **Tags** section and select the checkbox next to the tag or tags that you would like to delete.

1. Choose **Delete**.

1. The **Delete user-defined tags** pop-up appears and asks you to confirm the deletion of the tag or tags you selected.

1. Choose **Delete** to confirm.

### Using the REST API

For information about the Amazon S3 REST API support for deleting tags from an access point, see the following section in the *Amazon Simple Storage Service API Reference*:
- [UnTagResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_UntagResource.html)

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

The following CLI example shows you how to delete tags from an access point by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

**Request:**

```bash
aws s3control untag-resource \
--account-id {{111122223333}} \
--resource-arn arn:aws::s3:{{region}}:{{444455556666}}:access-point/{{{{my-access-point}}}} \
--tag-keys "tagkey1" "tagkey2"


  aws s3control untag-resource \
--account-id {{111122223333}} \
--resource-arn arn:aws::s3:{{region}}:{{444455556666}}:accesspoint{{{{my-access-point}}}}/* \
--tag-keys "{{key1}}" "{{key2}}"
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

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tag-delete.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tag-delete.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: SDK for Java 2.x (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Source inconsistency: the source writes the access point ARN as `arn:aws::s3:{{region}}:...` (no partition); the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html, as recorded in `references/iam-actions/s3-2.md`, retrieved 2026-12-01) states that the `accesspoint` resource type ARN is "arn:${Partition}:s3:${Region}:${Account}:accesspoint/${AccessPointName}". Use that form when adapting the examples.
- The `untag-resource` example removes the tags named in `--tag-keys` from the resource; keep the `--account-id`, `--resource-arn` and `--tag-keys` targets when adapting it.

## Related

- [access-control](./README.md)
- [Using tags with S3 Access Points for general purpose buckets](./access-points-tagging.md)
- [Creating access points with tags](./access-points-create-tag.md)
- [Adding a tag to an access point](./access-points-tag-add.md)
- [Viewing access point tags](./access-points-tag-view.md)
