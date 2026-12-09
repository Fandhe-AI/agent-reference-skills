---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-update-tags.html
---

# Updating Storage Lens dashboard tags

## Signature / Usage

The following examples demonstrate how to update Storage Lens dashboard tags by using the Amazon S3 console, AWS Command Line Interface (AWS CLI), and AWS SDK for Java.

### Using the S3 console

**To update an AWS resource tag for a Storage Lens dashboard**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, navigate to **Storage Lens**.

1. Choose **Dashboards**.

1. Choose the radio button for the Storage Lens dashboard configuration that you want to view. Then, choose **View dashboard configuration**.

1. Under **Tags**, review the tags associated with the dashboard.

1. (Optional) If you want to add a new tag, choose **Edit**. Then, choose **Add tag**. On the **Add tag** page, add the new key-value pair.
> [!NOTE]
> Adding a new tag with the same key as an existing tag overwrites the previous tag value.

1. (Optional) If you want to remove a newly added entry, choose **Remove** next to the tag that you want to remove.

1. Choose **Save changes**.

### Using the AWS CLI

**Example**
The following example command adds or replaces tags on an existing Amazon S3 Storage Lens dashboard configuration. To use these examples, replace the `{{user input placeholders}}` with your own information.

Adapted (not in the official docs): removed the duplicated `--config-id` and added the required `--tags`.

```
aws s3control put-storage-lens-configuration-tagging --account-id={{111122223333}} --config-id={{example-dashboard-configuration-id}} --region={{us-east-1}} --tags={{file://./tags.json}}
```

## Notes

- Adapted from the official docs: the source example repeats `--config-id` and omits the required `--tags` for `put-storage-lens-configuration-tagging`; the duplicate was removed and `--tags` added (`put` replaces the full tag set).
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-update-tags.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-update-tags.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).

## Related

- [README](./README.md)
- [Managing AWS resource tags with S3 Storage Lens](./storage-lens-groups-manage-tags-dashboard.md)
- [Add AWS resource tags to a Storage Lens dashboard](./storage-lens-add-tags.md)
- [Retrieve AWS resource tags for a Storage Lens dashboard](./storage-lens-get-tags.md)
- [Deleting AWS resource tags from a S3 Storage Lens dashboard](./storage-lens-dashboard-delete-tags.md)
