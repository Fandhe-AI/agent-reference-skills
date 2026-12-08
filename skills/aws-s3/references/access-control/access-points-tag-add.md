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

Adapted (not in the official docs): the access point ARN has the partition before `s3` and no trailing `/*`.

```bash
aws s3control tag-resource \
--account-id {{111122223333}} \
--resource-arn arn:aws:s3:{{region}}:{{111122223333}}:accesspoint/{{{{my-access-point}}}} \
--tags "Key={{key1}},Value={{value1}}"
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tag-add.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tag-add.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source writes `--resource-arn arn:aws::s3:{{region}}:{{111122223333}}:accesspoint/{{my-access-point}}/*` (also on the rendered page retrieved 2026-12-08); the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html, retrieved 2026-12-01; this skill's `references/iam-actions/s3-1.md` and `s3-2.md`) gives the `accesspoint` ARN as `arn:${Partition}:s3:${Region}:${Account}:accesspoint/${AccessPointName}`, and the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a` of 2026-11-30; this skill's `references/api/s3-control/`) requires `TagResource` `ResourceArn` to match `^arn:[^:]+:s3(express)?:[^:]`, so the partition is placed before `s3` and the trailing `/*` is removed.
- Omitted: the response example, because it shows SDK `ResponseMetadata` with `HTTPStatusCode` 200; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a` of 2026-11-30; this skill's `references/api/s3-control/`) defines `TagResource` with HTTP success code 204 and a `TagResourceResult` with no members.
- Dropped languages: SDK for Java 2.x (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- In-page links of the form `#anchor` are kept as in the source; they point to section anchors of the original HTML page, which this skill does not reproduce, so they may not resolve here.
<!-- markdownlint-disable-file MD051 -->

## Related

- [access-control](./README.md)
- [Using tags with S3 Access Points for general purpose buckets](./access-points-tagging.md)
- [Creating access points with tags](./access-points-create-tag.md)
- [Viewing access point tags](./access-points-tag-view.md)
- [Deleting a tag from an access point](./access-points-tag-delete.md)
