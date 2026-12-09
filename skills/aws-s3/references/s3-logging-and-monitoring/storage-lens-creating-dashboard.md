---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_creating_dashboard.html
---

# Create an Amazon S3 Storage Lens dashboard

## Signature / Usage

You can create additional S3 Storage Lens custom dashboards that can be scoped to your organization in AWS Organizations or to specific AWS Regions or buckets within an account.

> [!NOTE]
> Any updates to your dashboard configuration can take up to 48 hours to accurately display or visualize.

### Using the S3 console

Use the following steps to create an Amazon S3 Storage Lens dashboard on the Amazon S3 console.

**Step 1: Configure general settings**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar, choose the name of the currently displayed AWS Region. Next, choose the Region that you want to switch to.

1. In the left navigation pane, under **S3 Storage Lens**, choose **Dashboards**.

1. Choose **Create dashboard**.

1. On the **Dashboard** page, in the **General** section, do the following:

   1. View the **Home Region** for your dashboard. The home Region is the AWS Region where the configuration and metrics for this Storage Lens dashboard are stored.

   1. Enter a dashboard name.

      Dashboard names must be fewer than 65 characters and must not contain special characters or spaces.
   > [!NOTE]
   > You can't change this dashboard name after the dashboard is created.

   1. Choose **Enabled** to display updated daily metrics in your dashboard.

   1. (Optional) You can choose to add **Tags** to your dashboard. You can use tags to manage permissions for your dashboard and track costs for S3 Storage Lens. For more information, see [Controlling access to AWS resources using tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html) in the *IAM User Guide* and [Using AWS-generated tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/aws-tags.html) in the *AWS Billing User Guide*.
> [!NOTE]
> You can add up to 50 tags to your dashboard configuration.

1. Choose **Next** to save your changes and proceed.

**Step 2: Define the dashboard scope**

1. In the **Dashboard scope** section, choose the Regions and buckets that you want S3 Storage Lens to include or exclude in the dashboard.

1. Choose the buckets in your selected Regions that you want S3 Storage Lens to include or exclude. You can either include or exclude buckets, but not both. This option isn't available when you create organization-level dashboards.
> [!NOTE]
> You can either include or exclude Regions and buckets. This option is limited to Regions only when creating organization-level dashboards across member accounts in your organization.
>
> You can choose up to 50 buckets to include or exclude.

1. Choose **Next** to save your changes and proceed.

**Step 3: Choose your Storage Lens tier**

1. In the **Storage Lens tier** section, choose the tier of features that you want to aggregate for this dashboard.

   1. To include free metrics aggregated at the bucket level and available for queries for 14 days, choose **Free tier**.

   1. To enable advanced metrics, choose **Advanced tier**. These options include prefix or Storage Lens groups aggregation, Amazon CloudWatch publishing, the expanded prefixes report, and contextual recommendations. Data is available for queries for 15 months. Advanced metrics and recommendations have an additional cost. For more information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/).

      For more information about advanced metrics and free metrics, see [Metrics selection](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_basics_metrics_recommendations.html#storage_lens_basics_metrics_selection).

1. Under **Advanced metric categories**, select the category of metrics that you want to enable:
   - **Activity metrics**
   - **Detailed status code metrics**
   - **Cost optimization metrics**
   - **Data protection metrics**
   - **Performance metrics**
   - **Intelligent-Tiering access tier metrics**

   To preview which metrics are included in each category, use the drop-down arrow button below the metrics category checkbox list. For more information about metrics categories, see [Metrics categories](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_basics_metrics_recommendations.html#storage_lens_basics_metrics_types). For a complete list of metrics, see [Amazon S3 Storage Lens metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_metrics_glossary.html).

1. Choose or specify a **Prefix delimiter** to distinguish levels within each prefix. This value is used to identify each prefix level. The default value in Amazon S3 is the "`/`" character, but your storage structure might use other delimiter characters.

1. Choose **Next** to save your changes and proceed.

**Step 4: (Optional) Choose your metrics aggregation**

1. Under **Additional metrics aggregation**, choose which metrics you want to aggregate:
   - Prefix aggregation
   - Storage Lens group aggregation

1. If you've enabled **Prefix aggregation**, specify the minimum **Prefix threshold** for your dashboard and **Prefix depth**. Then, choose **Next** to save and proceed.
> [!NOTE]
> The **Prefix depth** setting determines how many hierarchical levels deep S3 Storage Lens will analyze your object prefixes, with a maximum limit of 10 levels. The **Prefix threshold** specifies the minimum percentage of total storage that a prefix must represent before it's included in Storage Lens metrics.

1. If you've enabled **Storage Lens group aggregation**, choose one of the following:
   - **Include Storage Lens groups**
   - **Exclude Storage Lens groups**

1. When you include Storage Lens groups in your aggregation, you can either **Include all Storage Lens groups in your home Region** or specify Storage Lens groups to include.

1. Choose **Next** to save your changes and proceed.

**Step 5: (Optional) Choose your metrics export and publishing settings**

1. Under **Metrics publishing**, choose **CloudWatch publishing** if you want to access your Storage Lens metrics in your CloudWatch dashboard.
> [!NOTE]
> Prefix-level metrics aren't available in CloudWatch.

1. Under **Metrics publishing**, select **Billing and Cost Management publishing** if you want to publish prefix-level storage and request metrics to AWS Billing and Cost Management for split cost allocation data. This option is available only for advanced tier dashboards that use the default **Prefix delimiter**, `/`. For more information, see [Estimating Amazon S3 costs by prefix with S3 Storage Lens and AWS Cost and Usage Reports](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-cost-and-usage-reports.html).

1. If you selected **Billing and Cost Management publishing**, in the **Publish to AWS Cost and Usage Reports (CUR)** panel, enter the **Minimum prefix level** and **Maximum prefix level**.

1. Under **Metrics export**, choose which Storage Lens dashboard data you want exported daily:
   - **Default metrics report**
   - **Expanded prefixes metrics report**

1. (Optional) If you chose **Default metrics report**, in the **Default metrics report** settings, choose the bucket type. You can export the report to either a general purpose Amazon S3 bucket or AWS-managed S3 table bucket. Based on the selected bucket type, update the **General purpose bucket destination settings** or **Table bucket destination settings** options.
> [!NOTE]
> The **default metrics report** only includes prefixes within the set threshold and depth set in prefix aggregation settings.
>
> If you choose to specify an encryption key, you must choose an AWS KMS key (SSE-KMS) or Amazon S3 managed key (SSE-S3). If your destination bucket policy requires encryption, you must provide an encryption key for your metrics export. Without the encryption key, the export to S3 fails. For more information, see [Using an AWS KMS key to encrypt your metrics exports](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_encrypt_permissions.html).

1. (Optional) If you chose **Expanded prefixes metrics report**, in the **Expanded prefixes metrics report** settings, choose the bucket type. You can export the report to either a general purpose Amazon S3 bucket or a read-only S3 table bucket. Based on the selected bucket type, update the **General purpose bucket destination settings** or **Table bucket destination settings**.
> [!NOTE]
> The **Expanded prefixes metrics report** includes all prefixes up to prefix depth 50 in all selected buckets that are specified in your dashboard scope.
>
> If you choose to specify an encryption key, you must choose an AWS KMS key (SSE-KMS) or Amazon S3 managed key (SSE-S3). If your destination bucket policy requires encryption, you must provide an encryption key for your metrics export. Without the encryption key, the export to S3 fails. For more information, see [Using an AWS KMS key to encrypt your metrics exports](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_encrypt_permissions.html).

1. Choose **Next** to save your changes and proceed.

1. Review everything on the **Review and Create** page. If there are no additional changes, choose **Next** to save your changes and to create your dashboard.

**Step 6: Review your dashboard configuration and create your dashboard**

1. In the **General** section, review your settings. Choose **Edit** to make any changes.

1. In the **Dashboard scope** section, review your settings. Choose **Edit** to make any changes.

1. In the **Storage Lens tier** section, review your settings. Choose **Edit** to make any changes.

1. In the **Metrics aggregation** section, review your settings. Choose **Edit** to make any changes.

1. In the **Metrics export** section, review your settings. Choose **Edit** to make any changes.

1. After reviewing and confirming all your dashboard configuration settings, choose **Submit** to create your dashboard.

After you've successfully created your new Storage Lens dashboard, you can view your new dashboard listed under your Storage Lens **Dashboard** page.

### Using the AWS CLI

**Example**
The following example command creates a Amazon S3 Storage Lens configuration with tags. To use these examples, replace the `{{user input placeholders}}` with your own information.

```
aws s3control put-storage-lens-configuration --account-id={{111122223333}} --config-id={{example-dashboard-configuration-id}} --region={{us-east-1}} --storage-lens-configuration={{file://./config.json}} --tags={{file://./tags.json}}
```

**Example**
The following example command creates a Amazon S3 Storage Lens configuration without tags. To use these examples, replace the `{{user input placeholders}}` with your own information.

```
aws s3control put-storage-lens-configuration --account-id={{222222222222}} --config-id={{your-configuration-id}} --region={{us-east-1}} --storage-lens-configuration={{file://./config.json}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_creating_dashboard.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_creating_dashboard.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).

## Related

- [README](./README.md)
- [Monitoring your storage activity and usage with Amazon S3 Storage Lens](./storage-lens.md)
- [Update an Amazon S3 Storage Lens dashboard](./storage-lens-editing.md)
- [List Amazon S3 Storage Lens dashboards](./storage-lens-list-dashboard.md)
- [View an Amazon S3 Storage Lens dashboard configuration details](./storage-lens-viewing.md)
