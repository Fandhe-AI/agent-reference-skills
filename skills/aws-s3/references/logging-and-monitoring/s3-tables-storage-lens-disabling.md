---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-disabling.html
---

# Disable an Amazon S3 Storage Lens for Tables dashboard

## Signature / Usage

You can stop Amazon S3 Storage Lens for Tables from collecting metrics without deleting the configuration by disabling it. A disabled dashboard stops receiving new daily metrics. You can still view its existing metrics until they age out: 14 days for free tier metrics and 15 months for advanced tier metrics. A disabled configuration is preserved, so you can turn it back on later. To stop collecting metrics permanently and remove the configuration, see [Delete an Amazon S3 Storage Lens for Tables dashboard](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-deleting.html) instead.

> [!NOTE]
> The default dashboard (`default-account-dashboard-table`) can be disabled but not deleted.

### Using the S3 console

Use the following steps to disable an Amazon S3 Storage Lens for Tables dashboard on the Amazon S3 console. A disabled configuration is preserved and stops being updated. You can still view its existing metrics until they age out: 14 days for free tier metrics and 15 months for advanced tier metrics.

**To disable an Amazon S3 Storage Lens for Tables dashboard**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Storage Lens**, and then choose the **Table buckets** tab.

1. In the list of dashboards, choose the dashboard that you want to disable.

1. On the dashboard, choose **Disable**.

1. In the **Disable** dialog box, to confirm, type the name of the S3 Tables dashboard, and then choose **Disable**.

### Using the AWS CLI

You disable a configuration by calling `put-storage-lens-configuration` with `isEnabled` set to `false`.

> [!NOTE]
> The `put-storage-lens-configuration` operation replaces the entire configuration. Include the dashboard's existing settings, such as its scope, advanced tier categories, CloudWatch publishing, and export destination, so that disabling the dashboard doesn't also remove them. To get the current configuration, use `get-storage-lens-configuration`.

**Example**  
The following example command disables an Amazon S3 Storage Lens for Tables configuration. To use this example, replace the `{{user input placeholders}}` with your own information.  

```
aws s3tables put-storage-lens-configuration --storage-lens-id={{your-configuration-id}} --storage-lens-configuration={{file://./config.json}}
```
In `config.json`, set `isEnabled` to `false`, keeping the rest of your existing configuration.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-disabling.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-disabling.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The `put-storage-lens-configuration` example replaces the entire configuration; the source says to include the dashboard's existing settings so that disabling it doesn't remove them.
- The source marks user input placeholders with `{{...}}` (and `{{{{...}}}}` where the value sits inside another placeholder); they are kept verbatim.

## Related

- [logging-and-monitoring](./README.md)
- [Logging with AWS CloudTrail for S3 Tables](./s3-tables-logging.md)
- [AWS CloudTrail data event log file examples for S3 Tables](./s3-tables-log-files.md)
- [Logging requests for S3 Tables using server access logging](./s3-tables-server-logs.md)
- [Monitoring metrics with Amazon CloudWatch](./s3-tables-cloudwatch-metrics.md)
- [Metrics and dimensions](./s3-tables-metrics-dimensions.md)
- [Accessing CloudWatch metrics](./s3-tables-accessing-cloudwatch-metrics.md)
- [Managing CloudWatch metrics](./s3-tables-managing-cloudwatch-metrics.md)
- [Gaining visibility into your S3 Tables storage activity and usage with Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens.md)
- [Understanding Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-understanding.md)
- [Amazon S3 Storage Lens for Tables metrics glossary](./s3-tables-storage-lens-metrics-glossary.md)
- [Setting Amazon S3 Storage Lens for Tables permissions](./s3-tables-storage-lens-permissions.md)
- [Create an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-creating.md)
- [Update an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-editing.md)
- [Delete an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-deleting.md)
- [List Amazon S3 Storage Lens for Tables dashboards](./s3-tables-storage-lens-listing.md)
- [View an Amazon S3 Storage Lens for Tables dashboard configuration details](./s3-tables-storage-lens-viewing.md)
- [Managing AWS resource tags with Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-manage-tags.md)
- [Add AWS resource tags to a configuration](./s3-tables-storage-lens-add-tags.md)
- [Retrieve AWS resource tags for a configuration](./s3-tables-storage-lens-get-tags.md)
- [Update AWS resource tags for a configuration](./s3-tables-storage-lens-update-tags.md)
- [Delete AWS resource tags from a configuration](./s3-tables-storage-lens-delete-tags.md)
- [Helper files for using Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-helper-files.md)
- [Viewing S3 Storage Lens for Tables metrics on the dashboards](./s3-tables-storage-lens-view-metrics-dashboard.md)
- [Using an AWS KMS key to encrypt your metrics exports](./s3-tables-storage-lens-encrypt-permissions.md)
- [Destination bucket policy for your metrics exports](./s3-tables-storage-lens-export-bucket-policy.md)
- [What is an Amazon S3 Storage Lens for Tables export manifest?](./s3-tables-storage-lens-whatis-metrics-export-manifest.md)
- [Understanding the Amazon S3 Storage Lens for Tables export schemas](./s3-tables-storage-lens-understanding-metrics-export-schema.md)
