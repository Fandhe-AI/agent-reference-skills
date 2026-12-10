---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-add-tags.html
---

# Add AWS resource tags to a Storage Lens dashboard

## Signature / Usage

The following examples demonstrate how to add AWS resource tags to an S3 Storage Lens dashboard. You can add resource tags by using the Amazon S3 console, AWS Command Line Interface (AWS CLI), and AWS SDK for Java.

### Using the S3 console

**To add AWS resource tags to a Storage Lens dashboard**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, navigate to **Storage Lens** on the left navigation panel.

1. Choose **Dashboards**.

1. Choose the radio button for the Storage Lens dashboard that you want to update. Then, choose **Edit**.

1. Under **General**, choose **Add tag**.

1. On the **Add tag** page, add the new key-value pair.
> [!NOTE]
> Adding a new tag with the same key as an existing tag overwrites the previous tag value.

1. (Optional) To add more than one new tag, choose **Add tag** again to continue adding new entries. You can add up to 50 AWS resource tags to your Storage Lens dashboard.

1. (Optional) If you want to remove a newly added entry, choose **Remove** next to the tag that you want to remove.

1. Choose **Save changes**.
Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-get-tags.html

Adapted (not in the official docs): removed `--tags`; `get-storage-lens-configuration-tagging` has no such option (tags are returned in the response).

```
aws s3control get-storage-lens-configuration-tagging --account-id={{222222222222}} --region={{us-east-1}} --config-id={{your-configuration-id}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-add-tags.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-add-tags.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Omitted: the "Using the AWS CLI" section (the `put-storage-lens-configuration-tagging` example and its introductory text), because it writes the tags of the dashboard configuration with `PutStorageLensConfigurationTagging`, which the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json) describes as "Put or replace tags on an existing Amazon S3 Storage Lens configuration.", and the source gives no step that keeps the existing tags.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-get-tags.html (retrieved 2026-12-02): the AWS CLI example of the source is omitted, so the read-only command that retrieves the tags of an S3 Storage Lens dashboard configuration is borrowed from the page "Retrieve AWS resource tags for a Storage Lens dashboard" of this skill.
- Adapted from the official docs: the source example of the borrowed command passes `--tags` to `get-storage-lens-configuration-tagging`, which has no such parameter (`Tags` is a response field); the option was removed, as on the page it is borrowed from.

## Related

- [README](./README.md)
- [Managing AWS resource tags with S3 Storage Lens](./storage-lens-groups-manage-tags-dashboard.md)
- [Retrieve AWS resource tags for a Storage Lens dashboard](./storage-lens-get-tags.md)
- [Updating Storage Lens dashboard tags](./storage-lens-update-tags.md)
- [Deleting AWS resource tags from a S3 Storage Lens dashboard](./storage-lens-dashboard-delete-tags.md)
