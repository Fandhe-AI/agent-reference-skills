---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_list_dashboard.html
---

# List Amazon S3 Storage Lens dashboards

## Signature / Usage

### Using the AWS CLI

**Example**
The following example command lists the S3 Storage Lens dashboards in your AWS account. To use these examples, replace the `{{user input placeholders}}` with your own information.

```
aws s3control list-storage-lens-configurations --account-id={{222222222222}} --region={{us-east-1}} --next-token={{abcdefghij1234}}
```

**Example**
The following example lists S3 Storage Lens configurations without a next token. To use these examples, replace the `{{user input placeholders}}` with your own information.

```
aws s3control list-storage-lens-configurations --account-id={{222222222222}} --region={{us-east-1}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_list_dashboard.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_list_dashboard.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).

## Related

- [README](./README.md)
- [Monitoring your storage activity and usage with Amazon S3 Storage Lens](./storage-lens.md)
- [Create an Amazon S3 Storage Lens dashboard](./storage-lens-creating-dashboard.md)
- [View an Amazon S3 Storage Lens dashboard configuration details](./storage-lens-viewing.md)
