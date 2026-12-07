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

To enable the CloudWatch publishing option, use the `put-storage-lens-configuration` command with a configuration that sets `cloudWatchMetrics` to `isEnabled: true` under `dataExport`. CloudWatch publishing requires the advanced tier, so your configuration must also include `advancedMetricsCategories`. The following example enables the CloudWatch publishing option for an Amazon S3 Storage Lens for Tables configuration. To use this example, replace the `{{user input placeholders}}` with your own information.

Adapted (not in the official docs): `put-storage-lens-configuration` replaces the entire configuration, so first fetch the current configuration, keep every existing setting (scope, export destinations, and so on), and change only `cloudWatchMetrics`.

```
aws s3tables get-storage-lens-configuration --storage-lens-id={{your-configuration-id}}
```

Copy the returned configuration into `config.json` (leave out the read-only `storageLensArn`), add `"cloudWatchMetrics": {"isEnabled": true}` under `dataExport` alongside any existing destinations, and then run the put command.

```
aws s3tables put-storage-lens-configuration --storage-lens-id={{your-configuration-id}} --storage-lens-configuration={{file://./config.json}}
```

The following `config.json` file shows only the fields that enable the CloudWatch publishing option; merge them into the configuration you fetched above. For the full set of configuration fields, see [Helper files for using Amazon S3 Storage Lens for Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-helper-files.html).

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
- Caution: `put-storage-lens-configuration` replaces the entire configuration (see the export page of this skill). The `config.json` in the example is minimal: the CLI procedure above adds a `get-storage-lens-configuration` step so that existing settings such as scope and export destinations are kept and only `cloudWatchMetrics` changes. That step is not in the official docs.
- The source marks user input placeholders with `{{...}}` (and `{{{{...}}}}` where the value sits inside another placeholder); they are kept verbatim.

## Related

- [logging-and-monitoring](./README.md)
- [Amazon S3 Storage Lens for Tables metrics and dimensions](./s3-tables-storage-lens-cloudwatch-metrics-dimensions.md)
- [Working with Amazon S3 Storage Lens for Tables metrics in CloudWatch](./s3-tables-storage-lens-cloudwatch-monitoring-cloudwatch.md)
- [Helper files for using Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-helper-files.md)
