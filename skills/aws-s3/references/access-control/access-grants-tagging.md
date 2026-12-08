---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-tagging.html
---

# Managing tags for S3 Access Grants

## Signature / Usage

Tags in Amazon S3 Access Grants have similar characteristics to [object tags](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-tagging.html) in Amazon S3. Each tag is a key-value pair. The resources in S3 Access Grants that you can tag are S3 Access Grants [instances](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance.html), [locations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-location.html), and [grants](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-grant.html).

> [!NOTE]
> Tagging in S3 Access Grants uses different API operations than object tagging. S3 Access Grants uses the [TagResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_TagResource.html), [UntagResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_UntagResource.html), and [ListTagsForResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListTagsForResource.html) API operations, where a resource can be either an S3 Access Grants instance, a registered location, or an access grant.

Similar to [object tags](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-tagging.html), the following limitations apply:
- You can add tags to new S3 Access Grants resources when you create them, or you can add tags to existing resources.
- You can associate up to 50 tags with a resource. If multiple tags are associated with the same resource, they must have unique tag keys.
- A tag key can be up to 128 Unicode characters in length, and tag values can be up to 256 Unicode characters in length. Tags are internally represented in UTF-16. In UTF-16, characters consume either 1 or 2 character positions.
- The keys and values are case sensitive.

For more information about tag restrictions, see [User-defined tag restrictions](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/allocation-tag-restrictions.html) in the *AWS Billing User Guide*.

You can tag resources in S3 Access Grants by using the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, or the AWS SDKs.

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

You can tag an S3 Access Grants resource when you create it or after you have created it. The following examples show how you tag or untag an S3 Access Grants instance. You can perform similar operations for registered locations and access grants.

To use the following example commands, replace the `{{user input placeholders}}` with your own information.

**Example – Create an S3 Access Grants instance with tags**

```
aws s3control create-access-grants-instance \
 --account-id {{111122223333}} \
 --profile {{access-grants-profile}} \
 --region {{us-east-2}} \
 --tags Key={{tagKey1}},Value={{tagValue1}}
```
Response:

```
 {
    "CreatedAt": "{{2023-10-25T01:09:46.719000+00:00}}",
    "AccessGrantsInstanceId": "default",
    "AccessGrantsInstanceArn": "arn:aws:s3:{{us-east-2}}:{{111122223333}}:access-grants/default"
}
```

**Example – Tag an already created S3 Access Grants instance**

```
aws s3control tag-resource \
--account-id {{111122223333}} \
--resource-arn "arn:aws:s3:{{us-east-2}}:{{111122223333}}:access-grants/default" \
--profile {{access-grants-profile}} \
--region {{us-east-2}} \
--tags Key={{tagKey2}},Value={{tagValue2}}
```

**Example – List tags for the S3 Access Grants instance**

```
aws s3control list-tags-for-resource \
--account-id {{111122223333}} \
--resource-arn "arn:aws:s3:{{us-east-2}}:{{111122223333}}:access-grants/default" \
--profile {{access-grants-profile}} \
--region {{us-east-2}}
```
Response:

```
{
    "Tags": [
        {
            "Key": "{{tagKey1}}",
            "Value": "{{tagValue1}}"
        },
        {
            "Key": "{{tagKey2}}",
            "Value": "{{tagValue2}}"
        }
    ]
}
```

**Example – Untag the S3 Access Grants instance**

```
aws s3control untag-resource \
 --account-id {{111122223333}} \
 --resource-arn "arn:aws:s3:{{us-east-2}}:{{111122223333}}:access-grants/default" \
 --profile {{access-grants-profile}} \
 --region {{us-east-2}} \
 --tag-keys "{{tagKey2}}"
```

### Using the REST API

You can use the Amazon S3 API to tag, untag, or list tags for an S3 Access Grants instance, registered location, or access grant. For information about the REST API support for managing S3 Access Grants tags, see the following sections in the *Amazon Simple Storage Service API Reference*:
- [TagResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_TagResource.html)
- [UntagResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_UntagResource.html)
- [ListTagsForResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListTagsForResource.html)

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-tagging.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-tagging.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source says "You can associate up to 10 tags with a resource."; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a` of 2026-11-30; this skill's `references/api/s3-control/`) states for `TagResource` "You can add up to 50 Amazon Web Services resource tags for each S3 resource." and limits `Tags` to 50 entries in `TagResource`, `CreateAccessGrantsInstance`, `CreateAccessGrantsLocation` and `CreateAccessGrant`. The limit of 10 applies to object tags.

## Related

- [access-control](./README.md)
- [Managing access with S3 Access Grants](./access-grants.md)
- [Accessing S3 data using credentials vended by S3 Access Grants](./access-grants-get-data.md)
- [List the caller's access grants](./access-grants-list-grants.md)
- [S3 Access Grants cross-account access](./access-grants-cross-accounts.md)
- [S3 Access Grants limitations](./access-grants-limitations.md)
- [S3 Access Grants integrations](./access-grants-integrations.md)
