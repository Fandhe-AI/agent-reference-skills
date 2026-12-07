---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-delete-tags.html
---

# Delete AWS resource tags from a configuration

## Signature / Usage

You remove tags from a configuration with the `UntagResource` operation, passing the configuration's ARN and the tag keys to remove. You can also remove tags by setting the `tags` parameter with `PutStorageLensConfiguration` to a tag set that omits the entries you want to remove, because that parameter replaces the entire tag set. You can delete resource tags by using the Amazon S3 console, the AWS CLI, or the AWS SDKs.

### Using the S3 console

In the Amazon S3 console, you remove a configuration's tags in the **General** step of the edit wizard.

**To remove tags from a configuration**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Storage Lens**, and then choose the **Table buckets** tab.

1. Choose the dashboard, and then choose **Edit**.

1. In the **General** step, under **Tags - optional**, remove the tags that you no longer want.

1. Proceed through the remaining steps, and then on the **Review and create** step, choose **Submit**.

### Using the AWS CLI

**Example**  
The following example command removes tags by key from an Amazon S3 Storage Lens for Tables configuration. To use this example, replace the `{{user input placeholders}}` with your own information.  

```
aws s3tables untag-resource --resource-arn={{arn:aws:s3tables:us-east-1:222222222222:storage-lens/your-configuration-id}} --tag-keys {{project}} {{department}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-delete-tags.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-delete-tags.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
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
- [Disable an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-disabling.md)
- [Delete an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-deleting.md)
- [List Amazon S3 Storage Lens for Tables dashboards](./s3-tables-storage-lens-listing.md)
- [View an Amazon S3 Storage Lens for Tables dashboard configuration details](./s3-tables-storage-lens-viewing.md)
- [Managing AWS resource tags with Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-manage-tags.md)
- [Add AWS resource tags to a configuration](./s3-tables-storage-lens-add-tags.md)
- [Retrieve AWS resource tags for a configuration](./s3-tables-storage-lens-get-tags.md)
- [Update AWS resource tags for a configuration](./s3-tables-storage-lens-update-tags.md)
- [Helper files for using Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-helper-files.md)
- [Viewing S3 Storage Lens for Tables metrics on the dashboards](./s3-tables-storage-lens-view-metrics-dashboard.md)
- [Using an AWS KMS key to encrypt your metrics exports](./s3-tables-storage-lens-encrypt-permissions.md)
- [Destination bucket policy for your metrics exports](./s3-tables-storage-lens-export-bucket-policy.md)
- [What is an Amazon S3 Storage Lens for Tables export manifest?](./s3-tables-storage-lens-whatis-metrics-export-manifest.md)
- [Understanding the Amazon S3 Storage Lens for Tables export schemas](./s3-tables-storage-lens-understanding-metrics-export-schema.md)
