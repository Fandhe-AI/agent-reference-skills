---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-manage-tags-dashboard.html
---

# Managing AWS resource tags with S3 Storage Lens

## Signature / Usage

Each Amazon S3 Storage Lens dashboard is counted as an AWS resource with its own Amazon Resource Name (ARN). Therefore, when you configure your Storage Lens dashboard, you can optionally add AWS resource tags to the dashboard. You can add up to 50 tags for each Storage Lens dashboard. To create a Storage Lens dashboard with tags, you must have the following [S3 Storage Lens permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_iam_permissions.html):
- `s3:ListStorageLensConfigurations`
- `s3:GetStorageLensConfiguration`
- `s3:GetStorageLensConfigurationTagging`
- `s3:PutStorageLensConfiguration`
- ` s3:PutStorageLensConfigurationTagging`

You can use AWS resource tags to categorize resources according to department, line of business, or project. This is useful when you have many resources of the same type. By applying tags, you can quickly identify a specific S3 Storage Lens dashboard based on the tags that you've assigned to it. You can also use tags to track and allocate costs.

In addition, when you add an AWS resource tag to your Storage Lens dashboard, you activate [attribute-based access control (ABAC)](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_attribute-based-access-control.html). ABAC is an authorization strategy that defines permissions based on attributes such as tags. You can also use conditions that specify resource tags in your IAM policies to [control access to AWS resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html#access_tags_control-resources).

You can edit tag keys and values, and you can remove tags from a resource at any time. Also, be aware of the following limitations:
- Tag keys and tag values are case sensitive.
- If you add a tag that has the same key as an existing tag on that resource, the new value overwrites the old value.
- If you delete a resource, any tags for the resource are also deleted.
- Don't include private or sensitive data in your AWS resource tags.
- System tags (with tag keys that begin with `aws:`) aren't supported.
- The length of each tag key can't exceed 128 characters. The length of each tag value can't exceed 256 characters.

The following examples demonstrate how to use AWS resource tags with Storage Lens dashboard.
Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-get-tags.html

Adapted (not in the official docs): removed `--tags`; `get-storage-lens-configuration-tagging` has no such option (tags are returned in the response).

```
aws s3control get-storage-lens-configuration-tagging --account-id={{222222222222}} --region={{us-east-1}} --config-id={{your-configuration-id}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-manage-tags-dashboard.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-manage-tags-dashboard.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the `put-storage-lens-configuration-tagging` command previously borrowed from https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-add-tags.html, because it writes the tags of the dashboard configuration with `PutStorageLensConfigurationTagging`, which the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json) describes as "Put or replace tags on an existing Amazon S3 Storage Lens configuration.", and the source gives no step that keeps the existing tags.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-get-tags.html (retrieved 2026-12-02): the source page has no code, so the read-only command that retrieves the tags of an S3 Storage Lens dashboard configuration is borrowed from the page "Retrieve AWS resource tags for a Storage Lens dashboard" of this skill.
- Adapted from the official docs: the source example of the borrowed command passes `--tags` to `get-storage-lens-configuration-tagging`, which has no such parameter (`Tags` is a response field); the option was removed, as on the page it is borrowed from.

## Related

- [README](./README.md)
- [Add AWS resource tags to a Storage Lens dashboard](./storage-lens-add-tags.md)
- [Retrieve AWS resource tags for a Storage Lens dashboard](./storage-lens-get-tags.md)
- [Updating Storage Lens dashboard tags](./storage-lens-update-tags.md)
- [Deleting AWS resource tags from a S3 Storage Lens dashboard](./storage-lens-dashboard-delete-tags.md)
