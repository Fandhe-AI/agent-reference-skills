---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tag-view.html
---

# Viewing access point tags

## Signature / Usage

You can view or list tags applied to access points. For more information about tags, see [Using tags with S3 Access Points for general purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tagging.html).

### Permissions

To view tags applied to an access point, you must have the following permission:
- `s3:ListTagsForResource`

### Troubleshooting errors

If you encounter an error when attempting to list or view the tags of an access point, you can do the following:
- Verify that you have the required [Permissions](#access-points-tag-view-permissions) to view or list the tags of the access point.

### Steps

You can view tags applied to access points by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and AWS SDKs.

### Using the S3 console

To view tags applied to an access point using the Amazon S3 console:

1. Sign in to Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Access Points (General Purpose Buckets)**.

1. Choose the access point name.

1. Choose the **Properties** tab.

1. Scroll to the **Tags** section to view all of the tags applied to the access point.

1. The **Tags** section shows the **User-defined tags** by default. You can select the **AWS-generated tags** tab to view tags applied to your access point by AWS services.

### Using the REST API

For information about the Amazon S3 REST API support for viewing the tags applied to an access point, see the following section in the *Amazon Simple Storage Service API Reference*:
- [ListTagsforResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListTagsForResource.html)

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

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

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tag-view.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tag-view.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the `list-tags-for-resource` request and the sentence that introduces it, because its `--resource-arn` is a directory bucket ARN without the partition (`arn:aws::s3:...:bucket/prefix--use1-az4--x-s3`) in account `444455556666` while `--account-id` is `111122223333`, although the page is about access point tags (the rendered page, retrieved 2026-12-08, shows the same); the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html, retrieved 2026-12-01; this skill's `references/iam-actions/s3-1.md` and `s3-2.md`) gives the `accesspoint` ARN as `arn:${Partition}:s3:${Region}:${Account}:accesspoint/${AccessPointName}`. The two responses are kept.
- Dropped languages: SDK for Java 2.x (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- In-page links of the form `#anchor` are kept as in the source; they point to section anchors of the original HTML page, which this skill does not reproduce, so they may not resolve here.
<!-- markdownlint-disable-file MD051 -->

## Related

- [access-control](./README.md)
- [Using tags with S3 Access Points for general purpose buckets](./access-points-tagging.md)
- [Creating access points with tags](./access-points-create-tag.md)
- [Adding a tag to an access point](./access-points-tag-add.md)
- [Deleting a tag from an access point](./access-points-tag-delete.md)
