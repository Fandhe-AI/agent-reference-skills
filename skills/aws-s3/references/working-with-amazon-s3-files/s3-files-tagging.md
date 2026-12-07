---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-tagging.html
---

# Tagging S3 Files resources

## Signature / Usage

To help you manage your S3 Files resources, you can assign your own metadata to each resource in the form of tags. With tags, you can categorize your AWS resources in different ways, for example, by purpose, owner, or environment. This categorization is useful when you have many resources of the same type as you can quickly identify a specific resource based on the tags that you've assigned to it. You can tag S3 file system and access point resources that already exist in your account. This topic describes tags and shows you how to create them.

### Tag restrictions

The following basic restrictions apply to tags:
- Maximum number of tags per resource – 50
- For each resource, each tag key must be unique, and each tag key can have only one value.
- Maximum key length – 128 Unicode characters in UTF-8
- Maximum value length – 256 Unicode characters in UTF-8
- The allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: `+ - = . _ : / @`.
- Tag keys and values are case-sensitive.
- The `aws:` prefix is reserved for AWS use. If a tag has a tag key with this prefix, then you can't edit or delete the tag's key or value. Tags with the `aws:` prefix do not count against your tags per resource limit.

You can't update or delete a resource based solely on its tags; you must specify the resource identifier. For example, to delete file systems that you tagged with a tag key called `DeleteMe`, you must use the `DeleteFileSystem` action with the resource identifiers of the file system, such as the file system ID.

When you tag public or shared resources, the tags that you assign are available only to your AWS account. No other AWS account will have access to those tags. For tag-based access control to shared resources, each AWS account must assign its own set of tags to control access to the resource.

### Using the S3 console

You can use the S3 Files console to manage tags on your resources.
- Open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).
- In the navigation bar, verify you are in your desired AWS Region.
- In the left navigation pane, choose **File systems**.
- You can specify tags for a resource when you create the resource, such as an S3 file system or an access point. Or, you can add, modify, or delete tags after creation by going to the properties of the resource.

### Using the AWS CLI

If you're using the S3 Files API, the AWS CLI, or an AWS SDK, you can use the `TagResource` S3 Files API action to apply tags to existing resources. Additionally, some resource-creating actions enable you to specify tags for a resource when the resource is created, such as when you create a file system.

The AWS CLI commands for managing tags, and the equivalent S3 Files API actions, are listed in the following table.

| CLI command | Description | Equivalent API operation |
| --- | --- | --- |
| tag-resource | Add new tags or update existing tags | TagResource |
| list-tags-for-resource | Retrieve existing tags | ListTagsForResource |
| untag-resource | Delete existing tags | UntagResource |

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-access-points-creating.html

Adapted (not in the official docs): structure member names are lowercase-initial as in the S3 Files API (`path`, `creationPermissions`, `ownerUid`, `ownerGid`, `permissions`, `uid`, `gid`; tags use `key` / `value`).

```bash
aws s3files create-access-point --file-system-id fs-abcdef0123456789a --client-token 010102020-3 \
  --root-directory "path=/s3files/mobileapp/east,creationPermissions={ownerUid=0,ownerGid=11,permissions=775}" \
  --posix-user "uid=22,gid=4" \
  --tags key=Name,value=east-users
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-tagging.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-tagging.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted from the official docs: the source example uses capitalized member names (`Path`, `CreationPermissions`, `OwnerUid`, `Key`, `Value`, ...); the S3 Files API defines them with lowercase initials, so the example uses those.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-access-points-creating.html (retrieved 2026-12-02): an example that attaches tags to an S3 Files resource when it is created.

## Related

- [working-with-amazon-s3-files](./README.md)
- [Deleting file system policies](./s3-files-file-system-policies-deleting.md)
- [Creating access points for an S3 file system](./s3-files-access-points-creating.md)
- [Deleting access points for an S3 file system](./s3-files-access-points-deleting.md)
- [Understanding how synchronization works](./s3-files-synchronization.md)
- [Customizing synchronization for S3 Files](./s3-files-synchronization-customizing.md)
- [Monitoring S3 Files with Amazon CloudWatch](./s3-files-monitoring-cloudwatch.md)
