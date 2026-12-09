---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_viewing.html
---

# View an Amazon S3 Storage Lens dashboard configuration details

## Signature / Usage

You can view a Amazon S3 Storage Lens dashboard from the Amazon S3 console, AWS CLI, and SDK for Java.

### Using the AWS CLI

**Example**
The following example retrieves an S3 Storage Lens configuration so that you can view the configuration details. To use these examples, replace the `{{user input placeholders}}` with your own information.

```
aws s3control get-storage-lens-configuration --account-id={{222222222222}} --config-id={{your-configuration-id}} --region={{us-east-1}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_viewing.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_viewing.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).

## Related

- [README](./README.md)
- [Monitoring your storage activity and usage with Amazon S3 Storage Lens](./storage-lens.md)
- [Create an Amazon S3 Storage Lens dashboard](./storage-lens-creating-dashboard.md)
- [List Amazon S3 Storage Lens dashboards](./storage-lens-list-dashboard.md)
