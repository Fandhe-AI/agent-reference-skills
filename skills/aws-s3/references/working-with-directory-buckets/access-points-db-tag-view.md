---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-db-tag-view.html
---

# Viewing the tags of an access point for directory buckets

## Signature / Usage

You can view or list tags applied to Amazon S3 Access Points for directory buckets. For additional information, see [Using tags with S3 directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-tagging.html).

### Permissions

To view tags applied to an access point, you must have the following permission:
- `s3express:ListTagsForResource`

### Troubleshooting errors

If you encounter an error when attempting to list or view the tags of an access point for directory buckets, you can do the following:
- Verify that you have the required [Permissions](#access-points-db-tag-view-permissions) to view or list the tags of the access point for directory buckets.

### Steps

You can view tags applied to access points for directory buckets by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and AWS SDKs.

### Using the S3 console

To view tags applied to an access point for directory buckets using the Amazon S3 console:

1. Sign in to Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Access Points (Directory Buckets)**.

1. Choose the access point name.

1. Choose the **Properties** tab.

1. Scroll to the **Tags** section to view all of the tags applied to the access point for directory buckets.

1. The **Tags** section shows the **User-defined tags** by default. You can select the **AWS-generated tags** tab to view tags applied to your access point by AWS services.

### Using the AWS SDKs

This section provides an example of how to view tags applied to an access point for directory buckets by using the AWS SDKs.

### Using the REST API

For information about the Amazon S3 REST API support for viewing the tags applied to a directory bucket, see the following section in the *Amazon Simple Storage Service API Reference*:
- [ListTagsForResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListTagsForResource.html)

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

The following CLI example shows you how to view tags applied to an access point for directory buckets. To use the command replace the {{user input placeholders}} with your own information.

**Request:**

Adapted (not in the official docs): the ARN prefix `arn:aws::s3express:` is written `arn:aws:s3express:`, `--account-id` is written `{{444455556666}}` (the account in the resource ARN), and the backslash after the last line is removed.

```bash
aws s3control list-tags-for-resource \
--account-id {{444455556666}} \
--resource-arn arn:aws:s3express:{{region}}:{{444455556666}}:bucket/prefix--{{use1-az4}}--x-s3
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

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-db-tag-view.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-db-tag-view.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: SDK for Java 2.x (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Corrected from the official docs: the source's CLI example passes `--account-id {{111122223333}}` for a resource ARN in account `{{444455556666}}`; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30; `references/api/s3-control/operations-2.md`) describes the `ListTagsForResource` `AccountId` as "The Amazon Web Services account ID of the resource owner.", so the example uses `{{444455556666}}`.
- Adapted (not in the official docs): the source ends the command with a line-continuation backslash after `--resource-arn`, so the shell waits for more input; the backslash is removed.
- Corrected from the official docs: the source says "ListTagsforResource"; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30; `references/api/s3-control/operations-2.md`) names the operation `ListTagsForResource`, the operation of the linked API page.
- Adapted (not in the official docs): the source writes the ARN as `arn:aws::s3express:...` (two colons after `aws`); the Service Authorization Reference for Amazon S3 Express (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3express.html, as recorded in `references/iam-actions/s3express.md`, retrieved 2026-12-01) gives the resource ARN formats `arn:${Partition}:s3express:${Region}:${Account}:accesspoint/${AccessPointName}` and `arn:${Partition}:s3express:${Region}:${Account}:bucket/${BucketName}`, so the examples use `arn:aws:s3express:...`.
- Caution: the CLI example passes a directory bucket ARN (`bucket/prefix--{{use1-az4}}--x-s3`) as `--resource-arn` although this page is about tagging an access point; the access point ARN format in the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3express.html, retrieved 2026-12-01) is `arn:${Partition}:s3express:${Region}:${Account}:accesspoint/${AccessPointName}`.
- In-page links of the form `#anchor` are kept as in the source; they point to section anchors of the original HTML page, which this skill does not reproduce, so they may not resolve here.
<!-- markdownlint-disable-file MD051 -->

## Related

- [working-with-directory-buckets](./README.md)
- [Using tags with S3 Access Points for directory buckets](./access-points-db-tagging.md)
- [Creating access points for directory buckets with tags](./access-points-db-create-tag.md)
- [Adding a tag to an access point for directory buckets](./access-points-db-tag-add.md)
- [Deleting a tag from an access point for directory buckets](./access-points-db-tag-delete.md)
- [Managing access to shared datasets in directory buckets with access points](./access-points-directory-buckets.md)
- [Creating access points for directory buckets](./creating-access-points-directory-buckets.md)
