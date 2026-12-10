---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-dashboard-console.html
---

# Attaching or removing S3 Storage Lens groups to or from your dashboard

## Signature / Usage

After you've upgraded to the advanced tier in Amazon S3 Storage Lens, you can attach a [Storage Lens group](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-overview.html) to your dashboard. If you have several Storage Lens groups, you can include or exclude the groups that you want.

Your Storage Lens groups must reside within the designated home Region in the dashboard account. After you attach a Storage Lens group to your dashboard, you'll receive the additional Storage Lens group aggregation data in your metrics export within 48 hours.

> [!NOTE]
> If you want to view aggregated metrics for your Storage Lens group, you must attach it to your Storage Lens dashboard. For examples of Storage Lens group JSON configuration files, see [S3 Storage Lens example configuration with Storage Lens groups in JSON](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3LensHelperFilesCLI.html#StorageLensGroupsHelperFilesCLI).

### Using the S3 console

**To attach a Storage Lens group to a Storage Lens dashboard**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, under **Storage Lens**, choose **Dashboards**.

1. Choose the option button for the Storage Lens dashboard that you want to attach a Storage Lens group to.

1. Choose **Edit**.

1. Under **Metrics selection**, choose **Advanced metrics and recommendations**.

1. Select **Storage Lens group aggregation**.
   > [!NOTE]
   > By default, **Advanced metrics** is also selected. However, you can also deselect this setting as it's not required to aggregate Storage Lens groups data.

1. Scroll down to **Storage Lens group aggregation** and specify the Storage Lens group or groups that you either want to include or exclude in the data aggregation. You can use the following filtering options:
   - If you want to include certain Storage Lens groups, choose **Include Storage Lens groups**. Under **Storage Lens groups to include**, select your Storage Lens groups.
   - If you want to include all Storage Lens groups, select **Include all Storage Lens groups in home Region in this account**.
   - If you want to exclude certain Storage Lens groups, choose **Exclude Storage Lens groups**. Under **Storage Lens groups to exclude**, select the Storage Lens groups that you want to exclude.

1. Choose **Save changes**. If you've configured your Storage Lens groups correctly, you will see the additional Storage Lens group aggregation data in your dashboard within 48 hours.

**To remove a Storage Lens group from an S3 Storage Lens dashboard**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, under **Storage Lens**, choose **Dashboards**.

1. Choose the option button for the Storage Lens dashboard that you want to remove a Storage Lens group from.

1. Choose **View dashboard configuration**.

1. Choose **Edit**.

1. Scroll down to the **Metrics selection** section.

1. Under **Storage Lens group aggregation**, choose the **X** next to the Storage Lens group that you want to remove. This removes your Storage Lens group.

   If you included all of your Storage Lens groups in your dashboard, clear the check box next to **Include all Storage Lens groups in home Region in this account**.

1. Choose **Save changes**.
   > [!NOTE]
   > It will take up to 48 hours for your dashboard to reflect the configuration updates.

### Visualizing your Storage Lens groups data

You can visualize your Storage Lens groups data by [attaching the group to your Amazon S3 Storage Lens dashboard](#using-the-s3-console). After you've included the Storage Lens group in the Storage Lens group aggregation in your dashboard configuration, it can take up to 48 hours for the Storage Lens group data to display in your dashboard.

After the dashboard configuration has been updated, any newly attached Storage Lens groups appear in the list of available resources under the **Storage Lens groups** tab. You can also further analyze storage usage in your **Overview** tab by slicing the data by another dimension. For example, you can choose one of the items listed under the **Top 3** categories and choose **Analyze by** to slice the data by another dimension. You can't apply the same dimension as the filter itself.

> [!NOTE]
> You can't apply a Storage Lens group filter along with a prefix filter, or the reverse. You also can't further analyze a Storage Lens group by using a prefix filter.

You can use the **Storage Lens groups** tab in the Amazon S3 Storage Lens dashboard to customize the data visualization for the Storage Lens groups that are attached to your dashboard. You can either visualize the data for some Storage Lens groups that are attached to your dashboard, or all of them.

When visualizing Storage Lens group data in your S3 Storage Lens dashboard, be aware of the following:
- S3 Storage Lens aggregates usage metrics for an object under all matching Storage Lens groups. Therefore, if an object matches the filter conditions for two or more Storage Lens groups, you will see repeated counts for the same object across your storage usage.
- Objects must match the filters that you include in your Storage Lens groups. If no objects match the filters that you include in your Storage Lens group, then no metrics are generated. To determine if there are any unassigned objects, check your total object count in the dashboard at the account level and bucket level.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3LensHelperFilesCLI.html

Adapted (not in the official docs): both Storage Lens group ARNs use the dashboard-owning account ID, because Storage Lens groups must be in the same account and home Region as the dashboard.

```json
{
  "Id": "{{ExampleS3StorageLensConfiguration}}",
  "AccountLevel": {
    "ActivityMetrics": {
      "IsEnabled":{{true}}
    },
    "AdvancedCostOptimizationMetrics": {
      "IsEnabled":{{true}}
    },
    "AdvancedDataProtectionMetrics": {
      "IsEnabled":{{true}}
    },
    "BucketLevel": {
      "ActivityMetrics": {
        "IsEnabled":{{true}}
      }
    },
    "StorageLensGroupLevel": {
      "SelectionCriteria": {
        "Include": [
          "arn:aws:s3:{{us-east-1}}:{{111122223333}}:storage-lens-group/{{slg-1}}",
          "arn:aws:s3:{{us-east-1}}:{{111122223333}}:storage-lens-group/{{slg-2}}"
        ]
      }
    }
  },
  "IntAccessTiers": {
    "IsEnabled": {{true}}
  },
  "IsEnabled": {{true}}
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-dashboard-console.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-dashboard-console.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-visualize.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-visualize.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Visualizing your Storage Lens groups data" (decision 2026-12-02).
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Snippet taken from the Storage Lens helper files CLI page (https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3LensHelperFilesCLI.html, retrieved 2026-12-02): the source page has no code once the Java examples are dropped, so the dashboard configuration that attaches Storage Lens groups through `StorageLensGroupLevel` is borrowed.
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Adapted (not in the official docs): the source says "https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-dashboard-console.html#storage-lens-groups-attach-dashboard-console"; changed to "#using-the-s3-console" because the absolute link points at this same page and `#using-the-s3-console` is the heading of this page that holds the attach procedure.

## Related

- [README](./README.md)
- [Monitoring your storage activity and usage with Amazon S3 Storage Lens](./storage-lens.md)
- [How S3 Storage Lens groups work](./storage-lens-groups.md)
- [Creating a Storage Lens group](./storage-lens-groups-create.md)
- [Updating a Storage Lens group](./storage-lens-groups-update.md)
- [Managing AWS resource tags with Storage Lens groups](./storage-lens-groups-manage-tags.md)
