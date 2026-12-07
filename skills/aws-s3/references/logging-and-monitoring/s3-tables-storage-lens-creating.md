---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-creating.html
---

# Create an Amazon S3 Storage Lens for Tables dashboard

## Signature / Usage

To turn on Amazon S3 Storage Lens for Tables, you create a configuration. The configuration controls what Amazon S3 collects, which table buckets it covers, and where it delivers your metrics. You can create a configuration by using the Amazon S3 console, the AWS CLI, or the API. Before you begin, make sure that you have the permissions described in [Setting Amazon S3 Storage Lens for Tables permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-permissions.html).

### Using the S3 console

Use the following steps to create an Amazon S3 Storage Lens for Tables dashboard on the Amazon S3 console.

**Step 1: Configure general settings**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar, choose the name of the currently displayed AWS Region. Next, choose the Region that you want to switch to.

1. In the left navigation pane, choose **Storage Lens**, and then choose the **Table buckets** tab.

1. Choose **Create S3 Tables dashboard**.

1. In the **General** step, do the following:

   1. View the **Home Region** for your dashboard. The home Region is the AWS Region where the configuration and metrics for this Storage Lens dashboard are stored.

   1. For **Dashboard name**, enter a name for your dashboard.

      The dashboard name must be fewer than 65 characters and must not contain special characters or spaces.

      > [!NOTE]
      > You can't change the dashboard name after the dashboard is created.

   1. For **Status**, choose **Enabled**. When the dashboard is enabled, it displays updated daily metrics.

   1. Under **Tags - optional**, add tags to your dashboard. You can use tags to manage permissions for your dashboard and track storage costs for S3 Storage Lens. For more information, see [Controlling access to AWS resources using tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html) in the *IAM User Guide*.

      > [!NOTE]
      > You can add up to 50 tags to your dashboard configuration.

1. Choose **Next** to save your changes and proceed.

**Step 2: Define the dashboard scope**

1. In the **Dashboard scope** step, specify the accounts, Regions, and table buckets to include in the scope of the dashboard.

1. Choose the table buckets in your selected Regions that you want S3 Storage Lens to include or exclude. Choose either **Include all table buckets** or **Exclude table buckets**. You can either include or exclude table buckets, but not both.

   > [!NOTE]
   > If you choose **Include all table buckets**, the dashboard also includes AWS managed table buckets that AWS services create on your behalf.

   > [!NOTE]
   > To create an organization-level dashboard, you must first enable trusted access for S3 Storage Lens in AWS Organizations. If trusted access isn't enabled, the console prompts you to configure your AWS Organizations settings.

1. Choose **Next** to save your changes and proceed.

**Step 3: Choose your Storage Lens tier**

1. In the **Storage Lens tier** step, choose the tier of features that you want to aggregate for this dashboard:

   1. To include free tier metrics, choose **Free tier**.

   1. To add advanced metrics, choose **Advanced tier**. The advanced tier has an additional cost. For more information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/).

1. If you chose **Advanced tier**, select the advanced metric categories that you want to enable:
   - **Storage metrics**
   - **Activity metrics**
   - **Maintenance metrics**

1. Choose **Next** to save your changes and proceed.

**Step 4: Choose your metrics export and publishing settings**

1. In the **Metrics export and publishing** step, if you chose the advanced tier, choose **CloudWatch publishing** to access your Storage Lens metrics in Amazon CloudWatch.

1. To export your Storage Lens dashboard data daily, turn on the daily data export, and then choose the destination bucket type:
   - **General purpose bucket** – Update the **General purpose bucket destination settings**.
   - **Table bucket** – Update the **Table bucket destination settings**.

1. Choose **Next** to save your changes and proceed.

**Step 5: Review your dashboard configuration and create your dashboard**

1. On the **Review and create** step, review your settings. To make changes to a section, choose **Edit** for that section.

1. After you review and confirm your dashboard configuration settings, choose **Submit** to create your dashboard.

After you successfully create your dashboard, you can view it in the list of dashboards on the **Table buckets** tab.

### Using the AWS CLI

You create a configuration by using the `put-storage-lens-configuration` command, which calls the `PutStorageLensConfiguration` operation. This operation creates a configuration or replaces an existing one that has the same identifier. You provide the configuration body as a JSON file through the `--storage-lens-configuration` flag. For a sample configuration body and the fields it supports, see [Helper files for using Amazon S3 Storage Lens for Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-helper-files.html).

**Example**  
The following example command creates an Amazon S3 Storage Lens for Tables configuration. To use this example, replace the `{{user input placeholders}}` with your own information.  

```
aws s3tables put-storage-lens-configuration --storage-lens-id={{your-configuration-id}} --storage-lens-configuration={{file://./config.json}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-creating.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-creating.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The `put-storage-lens-configuration` example creates a configuration or replaces an existing one that has the same identifier (the source says so).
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
- [Update an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-editing.md)
- [Disable an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-disabling.md)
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
