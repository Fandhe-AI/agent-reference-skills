---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-cloudwatch-enable-publish-option.html
---

# Enabling CloudWatch publishing for Amazon S3 Storage Lens for Tables

## Signature / Usage

You can enable CloudWatch support for new or existing dashboard configurations by using the S3 console, AWS CLI, and AWS SDKs. The CloudWatch publishing option is available for dashboards that use the advanced tier. For advanced tier pricing, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/). No additional CloudWatch metrics publishing charges apply; however, other CloudWatch charges, such as dashboards, alarms, and API calls, do apply.

To enable the CloudWatch publishing option for Amazon S3 Storage Lens for Tables metrics, see the following topics.

### Using the S3 console

You turn on the CloudWatch publishing option when you create or edit an Amazon S3 Storage Lens for Tables dashboard in the Amazon S3 console. CloudWatch publishing is available only when you choose the advanced tier.

**To turn on CloudWatch publishing for a dashboard**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Storage Lens**, and then choose the **Table buckets** tab.

1. Create a dashboard, or choose an existing dashboard and choose **Edit**.

1. In the **Storage Lens tier** step, choose **Advanced tier**.

1. In the **Metrics export and publishing** step, choose **CloudWatch publishing**.

1. Proceed through the remaining steps, and then on the **Review and create** step, choose **Submit**.

### Using the AWS CLI

The following `config.json` file enables the CloudWatch publishing option. For the full set of configuration fields, see [Helper files for using Amazon S3 Storage Lens for Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-helper-files.html).

```json
{
  "id": "{{your-configuration-id}}",
  "isEnabled": {{true}},
  "advancedMetricsCategories": [
    "{{StorageMetrics}}",
    "{{ActivityMetrics}}",
    "{{MaintenanceMetrics}}"
  ],
  "dataExport": {
    "cloudWatchMetrics": {
      "isEnabled": {{true}}
    }
  }
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-cloudwatch-enable-publish-option.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-cloudwatch-enable-publish-option.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Omitted: the paragraph that introduces the AWS CLI example and the `put-storage-lens-configuration` command that submits the `config.json` above, because review found that the command submits this minimal configuration while `put-storage-lens-configuration` replaces the entire configuration (see the note on the export page of this skill), so running it on an existing dashboard would drop settings such as its scope and export destinations; keeping them would need steps that the source does not show.
- The source marks user input placeholders with `{{...}}` (and `{{{{...}}}}` where the value sits inside another placeholder); they are kept verbatim.

## Related

- [logging-and-monitoring](./README.md)
- [Amazon S3 Storage Lens for Tables metrics and dimensions](./s3-tables-storage-lens-cloudwatch-metrics-dimensions.md)
- [Working with Amazon S3 Storage Lens for Tables metrics in CloudWatch](./s3-tables-storage-lens-cloudwatch-monitoring-cloudwatch.md)
- [Helper files for using Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-helper-files.md)
