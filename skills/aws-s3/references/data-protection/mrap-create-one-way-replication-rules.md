---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/mrap-create-one-way-replication-rules.html
---

# Create one-way replication rules for your Multi-Region Access Point

## Signature / Usage

Replication rules enable automatic and asynchronous copying of objects across buckets. A one-way replication rule helps ensure that data is fully replicated from a source bucket in one AWS Region to a destination bucket in another Region. When one-way replication is set up, a replication rule from the source bucket ({{amzn-s3-demo-bucket}}) to the destination bucket ({{amzn-s3-demo-bucket}}) is created. Like all replication rules, you can apply the one-way replication rule to the entire Amazon S3 bucket or to a subset of objects that are filtered by a prefix or object tags.

> [!IMPORTANT]
> We recommend using one-way replication if your users will only be consuming the objects in your destination buckets. If your users will be uploading or modifying the objects in your destination buckets, use two-way replication to keep all of your buckets in sync. We also recommend two-way replication if you plan to use your Multi-Region Access Point for failover. To set up two-way replication, see [Create two-way replication rules for your Multi-Region Access Point](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mrap-create-two-way-replication-rules.html).

**To create a one-way replication rule for your Multi-Region Access Point**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Multi-Region Access Points**.

1. Choose the name of your Multi-Region Access Point.

1. Choose the **Replication and failover** tab.

1. Scroll down to the **Replication rules** section, and then choose **Create replication rules**. Make sure that you have sufficient permissions to create the replication rule.

   > [!NOTE]
   > You can create replication rules only for buckets in your own account. To create replication rules for external buckets, the bucket owners must create the replication rules for those buckets.

1. On the **Create replication rules** page, choose the **Replicate objects from one or more source buckets to one or more destination buckets** template.

   > [!IMPORTANT]
   > When you create replication rules by using this template, they replace any existing replication rules that are already assigned to the bucket.
   > To add to or modify any existing replication rules instead of replacing them, go to each bucket's **Management** tab in the console, and then edit the rules in the **Replication rules** section. You can also add to or modify existing replication rules by using the AWS CLI, SDKs, or REST API. For more information, see [Replication configuration file elements](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-add-config.html).

1. In the **Source and destination** section, under **Source buckets**, select one or more buckets that you want to replicate objects from. All buckets (source and destination) that are chosen for replication must have S3 Versioning enabled, and each bucket must reside in a different AWS Region. For more information about S3 Versioning, see [Using versioning in Amazon S3 buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html).

   Under **Destination buckets**, select one or more buckets that you want to replicate objects to.

1. In the **Replication rule configuration** section, choose whether the replication rule will be **Enabled** or **Disabled** when it's created.

   > [!NOTE]
   > You can't enter a name in the **Replication rule name** box. Replication rule names are generated based on your configuration when you create the replication rule.

1. In the **Scope** section, choose the appropriate scope for your replication.
   - To replicate the whole bucket, choose **Apply to all objects in the bucket**.
   - To replicate a subset of the objects in the bucket, choose **Limit the scope of this rule using one or more filters**.

     You can filter your objects by using a prefix, object tags, or a combination of both.
     - To limit replication to all objects that have names that begin with the same string (for example `pictures`), enter a prefix in the **Prefix** box.

       If you enter a prefix that is the name of a folder, you must use a delimiter such as a `/` (forward slash) to indicate its level of hierarchy (for example, `pictures/`). For more information about prefixes, see [Organizing objects using prefixes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-prefixes.html).
     - To replicate all objects that have one or more object tags, choose **Add tag** and enter the key-value pair in the boxes. To add another tag, repeat the procedure. For more information about object tags, see [Tagging your objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-tagging.html).

1. Scroll down to the **Additional replication options** section, and select the replication options that you want to apply.

   > [!NOTE]
   > We recommend that you apply the following options:
   > **Replication time control (RTC)** – To replicate your data across different Regions within a predictable time frame, you can use S3 Replication Time Control (S3 RTC). S3 RTC replicates 99.99 percent of new objects stored in Amazon S3 within 15 minutes; the service-level agreement (SLA) commits to 99.9 percent. For more information, see [Meeting compliance requirements with S3 Replication Time Control](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-time-control.html).
   > **Replication metrics and notifications** – Enable Amazon CloudWatch metrics to monitor replication events.
   > **Delete marker replication** – Delete markers created by S3 delete operations will be replicated. Delete markers created by lifecycle rules are not replicated. For more information, see [Replicating delete markers between buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-marker-replication.html).
   > There are additional charges for S3 RTC and CloudWatch replication metrics and notifications. For more information, see [Amazon S3 Pricing](https://aws.amazon.com/s3/pricing/) and [Amazon CloudWatch pricing](https://aws.amazon.com/cloudwatch/pricing/).

1. If you're writing a new replication rule that replaces an existing one, select **I acknowledge that by choosing Create replication rules, these existing replication rules will be overwritten**.

1. Choose **Create replication rules** to create and save your new one-way replication rule.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-add-config.html

```xml
<ReplicationConfiguration>
    <Role>{{IAM-role-ARN}}</Role>
    <Rule>
        ...
    </Rule>
    <Rule>
         ...
    </Rule>
     ...
</ReplicationConfiguration>
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/mrap-create-one-way-replication-rules.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/mrap-create-one-way-replication-rules.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-add-config.html (retrieved 2026-12-02): the source page has no code, so the replication configuration XML structure is borrowed from the page "Replication configuration file elements" of this skill.
- Caution: the source names the same placeholder `{{amzn-s3-demo-bucket}}` for both the source bucket and the destination bucket; use two different buckets in different Regions.
- Caution: creating replication rules with the console template replaces the existing replication rules of the buckets (the source says so); the acknowledgement checkbox must be selected.
- Corrected from the official docs: the source says "minutes (backed by a service-level agreement)"; the comparison table on the page "Replicating objects within and across Regions" (https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html, retrieved 2026-12-02) states "Backed by SLA to replicate 99.9 percent of objects within 15 minutes", so the sentence reads "minutes; the service-level agreement (SLA) commits to 99.9 percent".
- Corrected from the official docs: the source says that insufficient permissions cause versioning to be disabled. Insufficient permissions only block the configuration operation and do not change the Versioning state of a bucket; replication requires S3 Versioning to be enabled on the source and destination buckets (see the page "Replication requirements" of this skill), so the sentence reads "Make sure that you have sufficient permissions to create the replication rule."

## Related

- [data-protection](./README.md)
- [Create two-way replication rules for your Multi-Region Access Point](./mrap-create-two-way-replication-rules.md)
- [Configuring replication for use with Multi-Region Access Points](./multiregionaccesspointbucketreplication.md)
- [Managing or pausing live replication](./disable-replication.md)
- [Replication configuration file elements](./replication-add-config.md)
