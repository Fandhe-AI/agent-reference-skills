---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-get-tags.html
---

# Retrieve AWS resource tags for a Storage Lens dashboard

## Signature / Usage

The following examples demonstrate how to retrieve AWS resource tags for a S3 Storage Lens dashboard. You can get resource tags by using the Amazon S3 console, AWS Command Line Interface (AWS CLI), and AWS SDK for Java.

### Using the AWS CLI

**Example**
The following example command retrieves tags for a S3 Storage Lens dashboard configuration. To use these examples, replace the `{{user input placeholders}}` with your own information.

Adapted (not in the official docs): removed `--tags`; `get-storage-lens-configuration-tagging` has no such option (tags are returned in the response).

```
aws s3control get-storage-lens-configuration-tagging --account-id={{222222222222}} --region={{us-east-1}} --config-id={{your-configuration-id}}
```

## Notes

- Adapted from the official docs: the source example passes `--tags` to `get-storage-lens-configuration-tagging`, which has no such parameter (`Tags` is a response field); the option was removed.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-get-tags.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-get-tags.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).

## Related

- [README](./README.md)
- [Managing AWS resource tags with S3 Storage Lens](./storage-lens-groups-manage-tags-dashboard.md)
- [Add AWS resource tags to a Storage Lens dashboard](./storage-lens-add-tags.md)
- [Updating Storage Lens dashboard tags](./storage-lens-update-tags.md)
- [Deleting AWS resource tags from a S3 Storage Lens dashboard](./storage-lens-dashboard-delete-tags.md)
