---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_deleting.html
---

# Delete an Amazon S3 Storage Lens dashboard

## Signature / Usage

You can't delete the default dashboard. However, you can disable it. Before deleting a dashboard that you've created, consider the following:
- As an alternative to deleting a dashboard, you can *disable* the dashboard so that it is available to be re-enabled in the future. For more information, see [Using the S3 console](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_console_disabling.html).
- Deleting the dashboard deletes all the configuration settings that are associated with it.
- Deleting a dashboard makes all the historic metrics data unavailable. This historical data is still retained for 15 months. If you want to access this data again, create a dashboard with the same name in the same home Region as the one that was deleted.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_viewing.html

```
aws s3control get-storage-lens-configuration --account-id={{222222222222}} --config-id={{your-configuration-id}} --region={{us-east-1}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_deleting.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_deleting.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_viewing.html (retrieved 2026-12-02): the source page has no code once the Java example is dropped, so the command that retrieves an S3 Storage Lens configuration by its configuration ID is borrowed from the page "View an Amazon S3 Storage Lens dashboard configuration details" of this skill.
- Caution: deleting a dashboard deletes all of its configuration settings and makes its historical metrics data unavailable (the source says the data is still retained for 15 months); the default dashboard cannot be deleted but can be disabled.

## Related

- [README](./README.md)
- [Monitoring your storage activity and usage with Amazon S3 Storage Lens](./storage-lens.md)
- [Update an Amazon S3 Storage Lens dashboard](./storage-lens-editing.md)
- [List Amazon S3 Storage Lens dashboards](./storage-lens-list-dashboard.md)
- [View an Amazon S3 Storage Lens dashboard configuration details](./storage-lens-viewing.md)
