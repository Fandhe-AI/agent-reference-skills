---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-dashboard-delete-tags.html
---

# Deleting AWS resource tags from a S3 Storage Lens dashboard

## Signature / Usage

The following examples demonstrate how to delete AWS resource tags from an existing Storage Lens dashboard. You can delete tags by using the Amazon S3 console, AWS Command Line Interface (AWS CLI), and AWS SDK for Java.

### Using the S3 console

**To delete AWS resource tags from an existing Storage Lens dashboard**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, navigate to **Storage Lens**.

1. Choose **Dashboards**.

1. Choose the radio button for the Storage Lens dashboard configuration that you want to view. Then, choose **View dashboard configuration**.

1. Under **Tags**, review the tags associated with the dashboard.

1. Choose **Remove** next to the tag that you want to remove.

1. Choose **Save changes**.

### Using the AWS CLI

The following AWS CLI command deletes AWS resource tags from an existing Storage Lens dashboard. To use this example command, replace the `{{user input placeholders}}` with your own information.

**Example**

```
aws s3control delete-storage-lens-configuration-tagging --account-id={{222222222222}} --config-id={{your-configuration-id}} --region={{us-east-1}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-dashboard-delete-tags.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-dashboard-delete-tags.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Caution: the CLI example deletes the user-defined tags of the dashboard configuration identified by `--config-id`; it does not delete the dashboard itself.

## Related

- [README](./README.md)
- [Managing AWS resource tags with S3 Storage Lens](./storage-lens-groups-manage-tags-dashboard.md)
- [Add AWS resource tags to a Storage Lens dashboard](./storage-lens-add-tags.md)
- [Retrieve AWS resource tags for a Storage Lens dashboard](./storage-lens-get-tags.md)
- [Updating Storage Lens dashboard tags](./storage-lens-update-tags.md)
