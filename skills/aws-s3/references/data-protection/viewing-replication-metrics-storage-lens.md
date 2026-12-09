---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/viewing-replication-metrics-storage-lens.html
---

# Viewing replication metrics in S3 Storage Lens dashboards

## Signature / Usage

In addition to [S3 Replication metrics](https://docs.aws.amazon.com/AmazonS3/latest/userguide/repl-metrics.html), you can use the replication-related Data Protection metrics provided by S3 Storage Lens. S3 Storage Lens is a cloud-storage analytics feature that you can use to gain organization-wide visibility into object-storage usage and activity. For more information, see [Using S3 Storage Lens to protect your data](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-data-protection.html#storage-lens-data-protection-replication-rule).

S3 Storage Lens has two tiers of metrics: free metrics, and advanced metrics and recommendations, which you can upgrade to for an additional charge. With advanced metrics and recommendations, you can access additional metrics and features for gaining insight into your storage. For information about S3 Storage Lens pricing, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing).

If you use the free metrics in S3 Storage Lens, you can see metrics such as the total number of bytes that are replicated from the source bucket or the count of replicated objects from the source bucket.

To audit your overall replication stance, you can enable advanced metrics in S3 Storage Lens. With advanced metrics in S3 Storage Lens, you can see how many replication rules you have of various types, including the count of replication rules with a replication destination that's not valid.

For a complete list of S3 Storage Lens metrics, including which replication metrics are in each tier, see the [S3 Storage Lens metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_metrics_glossary.html?icmpid=docs_s3_user_guide_replication.html).

**Prerequisites**
Create a [live replication configuration](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-how-setup.html) or an [S3 Batch Replication job](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-batch-replication-batch.html).

**To view replication metrics in Amazon S3 Storage Lens**

1. Create an S3 Storage Lens dashboard. For step-by-step instructions, see [Using the S3 console](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_creating_dashboard.html#storage_lens_console_creating).

1. (Optional) During your dashboard setup, if you want to see all S3 Storage Lens replication metrics, select **Advanced metrics and recommendations** and then select **Advanced data protection metrics**. For a complete list of metrics, see the [S3 Storage Lens metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_metrics_glossary.html?icmpid=docs_s3_user_guide_replication.html).

   If you enable advanced metrics and recommendations, you can gain further insights into your replication configurations. For example, you can use S3 Storage Lens replication rule count metrics to get detailed information about your buckets that are configured for replication. This information includes replication rules within and across buckets and Regions. For more information, see [Count the total number of replication rules for each bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-data-protection.html#storage-lens-data-protection-replication-rule).

1. After you've created your dashboard, open the dashboard, and choose the **Buckets** tab.

1. Scroll down to the **Buckets** section. Under **Metrics categories**, choose **Data protection**. Then clear **Summary**.

1. To filter the **Buckets** list to display only replication metrics, choose the **Preferences** icon (![The Preferences icon in the S3 Storage Lens dashboard.](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/preferences.png)).

1. Clear the toggles for all data-protection metrics until only the replication metrics remain selected.

1. (Optional) Under **Page size**, choose the number of buckets to display in the list.

1. Choose **Continue**.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/repl-metrics.html

Adapted (not in the official docs): added `DeleteMarkerReplication` (`Status` is `Enabled` or `Disabled`), which the replication configuration requires when a rule uses `Filter`.

```json
{
    "Rules": [
        {
            "Status": "Enabled",
            "Filter": {
                "Prefix": "{{Tax}}"
            },
            "DeleteMarkerReplication": {
                "Status": "Disabled"
            },
            "Destination": {
                "Bucket": "arn:aws:s3:::{{amzn-s3-demo-bucket}}",
                "Metrics": {
                    "Status": "Enabled"
                }
            },
            "Priority": 1
        }
    ],
    "Role": "{{IAM-Role-ARN}}"
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/viewing-replication-metrics-storage-lens.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/viewing-replication-metrics-storage-lens.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/repl-metrics.html (retrieved 2026-12-02): the page describes viewing replication metrics in S3 Storage Lens, and the replication rule with `Metrics` enabled is borrowed from the page "Using S3 Replication metrics" of this skill.
- Adapted from the official docs: the example rule adds `DeleteMarkerReplication` with `Status` `Disabled`, because a rule that specifies `Filter` must also specify it (`Enabled` or `Disabled`).
- The borrowed rule enables replication metrics (`Metrics`) for CloudWatch and the S3 console; it does not configure S3 Storage Lens. Storage Lens replication metrics are selected in the dashboard configuration as described above, so the example is context for replication rules with `Metrics` enabled only.

## Related

- [data-protection](./README.md)
- [Using S3 Replication metrics](./repl-metrics.md)
- [Setting up live replication overview](./replication-how-setup.md)
- [Replicating existing objects with Batch Replication](./s3-batch-replication-batch.md)
