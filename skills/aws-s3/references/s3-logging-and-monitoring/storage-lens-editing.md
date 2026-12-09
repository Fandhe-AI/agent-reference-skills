---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_editing.html
---

# Update an Amazon S3 Storage Lens dashboard

## Signature / Usage

 The Amazon S3 Storage Lens default dashboard is `default-account-dashboard`. This dashboard is preconfigured by Amazon S3 to help you visualize summarized insights and trends for your entire account's aggregated free and advanced metrics on the console. You can't modify the default dashboard's configuration scope, but you can upgrade the metrics selection from the free metrics to the paid advanced metrics and recommendations, configure the optional metrics export, or even disable the default dashboard. The default dashboard can't be deleted, and can only be disabled. For more information, see [Using the S3 console](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_console_deleting.html).

### Using the S3 console

Use the following steps to update an Amazon S3 Storage Lens dashboard on the Amazon S3 console.

**Step 1: Update your dashboard and configure your general settings**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Storage Lens, Dashboards**.

1. Choose the dashboard that you want to edit.

1. Choose **View dashboard configuration**.

1. Choose **Edit**. You can now review the dashboard configuration, step by step. To make changes to any of the steps, you can choose the step directly using the left navigation. For instructions on how to update those steps,
> [!NOTE]
> You can't change the following:
>
> The dashboard name
>
> The home Region

1. On the **Dashboard** page, in the **General** section, you can make changes to the following:
   - Choose **Enabled** or **Disabled** to update whether you're receiving daily metrics in your dashboard.
   - (Optional) You can choose to add **Tags** to your dashboard. You can use tags to manage permissions for your dashboard and track costs for S3 Storage Lens. For more information, see [Controlling access to AWS resources using tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html) in the *IAM User Guide* and [Using AWS-generated tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/aws-tags.html) in the *AWS Billing User Guide*.
> [!NOTE]
> You can add up to 50 tags to your dashboard configuration.

1. Choose **Next** to save your changes and proceed.

**Step 2: Update the dashboard scope**

1. In the **Dashboard scope** section, update the Regions and buckets that you want S3 Storage Lens to include or exclude in the dashboard.
> [!NOTE]
> You can either include or exclude Regions and buckets. This option is limited to Regions only when creating organization-level dashboards across member accounts in your organization.
>
> You can choose up to 50 buckets to include or exclude.

1. Choose the buckets in your selected Regions that you want S3 Storage Lens to include or exclude. You can either include or exclude buckets, but not both. This option isn't available when you create organization-level dashboards.
> [!NOTE]
> You can either include or exclude Regions and buckets. This option is limited to Regions only when creating organization-level dashboards across member accounts in your organization.
>
> You can choose up to 50 buckets to include or exclude.

1. Choose **Next** to save your changes and proceed.

**Step 3: Update your Storage Lens tier Configure the metrics selection**

1. In the **Storage Lens tier** **Metrics selection** section, update the tier of metrics that you want to aggregate for this dashboard.
> [!NOTE]
> If you're updating from the **Free tier** to the **Advanced tier**, you'll need to update your **Metrics aggregation** settings. To update your **Metrics aggregation settings**, see **Step 4: Update your metrics aggregation**.
>
> If you're updating your Storage Lens tier from the **Advanced tier** to the **Free tier**, you won't need to update any **Metrics aggregation** settings. The **Metrics aggregation** feature only applies to **Advanced tier** metric categories.

1. To include free metrics aggregated at the bucket level and available for queries for 14 days, choose **Free tier**.

1. To enable advanced metrics, choose **Advanced tier**. These options include prefix aggregation, Amazon CloudWatch publishing, and contextual recommendations. Data is available for queries for 15 months. Advanced metrics and recommendations have an additional cost. For more information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/).

   For more information about advanced metrics and free metrics, see [Metrics selection](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_basics_metrics_recommendations.html#storage_lens_basics_metrics_selection).

1. Under **Advanced metric categories**, choose the category of metrics that you want to enable:
   - **Activity metrics**
   - **Detailed status code metrics**
   - **Cost optimization metrics**
   - **Data protection metrics**
   - **Performance metrics**
   - **Intelligent-Tiering access tier metrics**

   To preview which metrics are included in each category, use the drop-down arrow button below the metrics category checkbox list. For more information about metrics categories, see [Metrics categories](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_basics_metrics_recommendations.html#storage_lens_basics_metrics_types). For a complete list of metrics, see [Amazon S3 Storage Lens metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_metrics_glossary.html).

1. Choose or specify a **Prefix delimiter** to distinguish levels within each prefix. This value is used to identify each prefix level. The default value in Amazon S3 is the "`/`" character, but your storage structure might use other delimiter characters.

1. Choose **Next** to save your changes and proceed.

**Step 4: (Optional) Update your metrics aggregation**

1. Under **Additional metrics aggregation**, update which metrics you want to aggregate by choosing one of the following:
   - Prefix aggregation
   - Storage Lens group aggregation

1. If you've enabled **Prefix aggregation**, specify the minimum **Prefix threshold** for your dashboard and **Prefix depth**. Then, choose **Next** to save and proceed.

1. If you've enabled **Storage Lens group aggregation**, choose one of the following:
   - **Include Storage Lens groups**
   - **Exclude Storage Lens groups**

1. When you include Storage Lens groups in your aggregation, you can either **Include all Storage Lens groups in your home Region** or specify Storage Lens groups to include.

1. Choose **Next** to save your changes and proceed.

**Step 5: (Optional) Update your metrics export and publishing settings**

1. Under **Metrics publishing**, choose **CloudWatch publishing** if you want to access your Storage Lens metrics in your CloudWatch dashboard.
> [!NOTE]
> Prefix-level metrics aren't available in CloudWatch.

1. Under **Metrics publishing**, select **Billing and Cost Management publishing** if you want to publish prefix-level storage and request metrics to AWS Billing and Cost Management for split cost allocation data. This option is available only for advanced tier dashboards that use the default **Prefix delimiter**, `/`. For more information, see [Estimating Amazon S3 costs by prefix with S3 Storage Lens and AWS Cost and Usage Reports](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-cost-and-usage-reports.html).

1. If you selected **Billing and Cost Management publishing**, in the **Publish to AWS Cost and Usage Reports (CUR)** panel, enter the **Minimum prefix level** and **Maximum prefix level**.

1. Under **Metrics export**, choose which Storage Lens dashboard data you want exported daily:
   - **Default metrics report**
   - **Expanded prefixes metrics report**

1. (Optional) If you chose **Default metrics report**, in the **Default metrics report** settings, choose the bucket type. You can export the report to either a general purpose S3 bucket or a read-only S3 table bucket. Based on the selected bucket type, update the **General purpose bucket destination settings** or **Table bucket destination settings** options.
> [!NOTE]
> The **default metrics report** only includes prefixes within the set threshold and depth set in prefix aggregation settings. If your prefix aggregation isn't already configured, the threshold includes up to the 100 largest prefixes by size.
>
> If you choose to specify an encryption key, you must choose an AWS KMS key (SSE-KMS) or Amazon S3 managed key (SSE-S3). If your destination bucket policy requires encryption, you must provide an encryption key for your metrics export. Without the encryption key, the export to S3 fails. For more information, see [Using an AWS KMS key to encrypt your metrics exports](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_encrypt_permissions.html).

1. Choose **Next** to save your changes and proceed.

1. (Optional) If you chose **Expanded prefixes metrics report**, in the **Expanded prefixes metrics report** settings, choose the bucket type. You can export the report to either a general purpose S3 bucket or a read-only S3 table bucket. Based on the selected bucket type, update the **General purpose bucket destination settings** or **Table bucket destination settings**.
> [!NOTE]
> The **Expanded prefixes metrics report** includes prefixes in all buckets that are specified in your dashboard scope.
>
> If you choose to specify an encryption key, you must choose an AWS KMS key (SSE-KMS) or Amazon S3 managed key (SSE-S3). If your destination bucket policy requires encryption, you must provide an encryption key for your metrics export. Without the encryption key, the export to S3 fails. For more information, see [Using an AWS KMS key to encrypt your metrics exports](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_encrypt_permissions.html).

1. Choose **Next** to save your changes and proceed.

**Step 6: Review and update your dashboard configuration**

1. In the **General** section, review your settings. Choose **Edit** to make any changes.

1. In the **Dashboard scope** section, review your settings. Choose **Edit** to make any changes.

1. In the **Storage Lens tier** section, review your settings. Choose **Edit** to make any changes.

1. In the **Metrics aggregation** section, review your settings. Choose **Edit** to make any changes.

1. In the **Metrics export** section, review your settings. Choose **Edit** to make any changes.

1. After reviewing and confirming all your dashboard configuration settings, choose **Submit** to update your dashboard.

After you've successfully updated your new Storage Lens dashboard, you can view your updated dashboard configuration listed under your Storage Lens **Dashboard** page.

### Using the AWS CLI

**Example**
The following example command updates a Amazon S3 Storage Lens dashboard configuration. To use these examples, replace the `{{user input placeholders}}` with your own information.

```
aws s3control put-storage-lens-configuration --account-id={{111122223333}} --config-id={{example-dashboard-configuration-id}} --region={{us-east-1}} --storage-lens-configuration={{file://./config.json}} --tags={{file://./tags.json}}
```

### Disable an Amazon S3 Storage Lens dashboard

You can disable an Amazon S3 Storage Lens dashboard from the Amazon S3 console. Disabling a dashboard prevents it from generating metrics in the future. A disabled dashboard still retains its configuration information, so that it can be easily resumed when re-enabled. A disabled dashboard retains its historical data until it's no longer available for queries.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_editing.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_editing.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_disabling.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_disabling.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Disable an Amazon S3 Storage Lens dashboard" (decision 2026-12-02).
- Dropped languages: java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).

## Related

- [README](./README.md)
- [Monitoring your storage activity and usage with Amazon S3 Storage Lens](./storage-lens.md)
- [Create an Amazon S3 Storage Lens dashboard](./storage-lens-creating-dashboard.md)
- [Delete an Amazon S3 Storage Lens dashboard](./storage-lens-deleting.md)
- [View an Amazon S3 Storage Lens dashboard configuration details](./storage-lens-viewing.md)
