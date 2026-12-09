---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPointBucketReplication.html
---

# Configuring replication for use with Multi-Region Access Points

## Signature / Usage

When you make a request to a Multi-Region Access Point endpoint, Amazon S3 automatically routes the request to the bucket that is closest to you. Amazon S3 doesn't consider the contents of the request when making this decision. If you make a request to `GET` an object, your request might be routed to a bucket that doesn't have a copy of this object. If that happens, you receive an HTTP status code 404 (Not Found) error. For more information about Multi-Region Access Point request routing, see [Multi-Region Access Point request routing](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPointRequestRouting.html).

If you want the Multi-Region Access Point to be able to retrieve the object regardless of which bucket receives the request, you must configure Amazon S3 Cross-Region Replication (CRR).

For example, consider a Multi-Region Access Point with three buckets:
- A bucket named `{{amzn-s3-demo-bucket1}}` in the Region `US West (Oregon)` that contains the object `my-image.jpg`
- A bucket named `{{amzn-s3-demo-bucket2}}` in the Region `Asia Pacific (Mumbai)` that contains the object `my-image.jpg`
- A bucket named `{{amzn-s3-demo-bucket}}` in the Region `Europe (Frankfurt)` that doesn't contain the object `my-image.jpg`

In this situation, if you make a `GetObject` request for the object `my-image.jpg`, the success of that request depends upon which bucket receives your request. Because Amazon S3 doesn't consider the contents of the request, it might route your `GetObject` request to the `{{amzn-s3-demo-bucket}}` bucket if that bucket is the closest one to respond. Even though your object is in a bucket in the Multi-Region Access Point, you will get an HTTP 404 Not Found error because the individual bucket that received your request didn't have the object.

Enabling Cross-Region Replication (CRR) helps avoid this result. With appropriate replication rules, the `my-image.jpg` object is copied over to the `{{amzn-s3-demo-bucket}}` bucket. Therefore, if Amazon S3 routes your request to that bucket, you can now retrieve the object.

Replication works as normal with buckets that are assigned to a Multi-Region Access Point. Amazon S3 doesn't perform any special replication handling with buckets that are in Multi-Region Access Points. For more information about configuring replication in your buckets, see [Setting up live replication overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-how-setup.html).

**Recommendations for using replication with Multi-Region Access Points**
For the best replication performance when working with Multi-Region Access Points, we recommend the following:
- Configure S3 Replication Time Control (S3 RTC). To replicate your data across different Regions within a predictable time frame, you can use S3 RTC. S3 RTC replicates 99.99 percent of new objects stored in Amazon S3 within 15 minutes; the service-level agreement (SLA) commits to 99.9 percent. For more information, see [Meeting compliance requirements with S3 Replication Time Control](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-time-control.html). There are additional charges for S3 RTC. For information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/).
- Use two-way (bidirectional) replication to support keeping buckets synchronized when buckets are updated through the Multi-Region Access Point. For more information, see [Create two-way replication rules for your Multi-Region Access Point](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mrap-create-two-way-replication-rules.html).
- Create cross-account Multi-Region Access Points to replicate data to buckets in separate AWS accounts. This approach provides account-level separation, so that data can be accessed from and replicated across different accounts in different Regions other than the source bucket. Setting up cross-account Multi-Region Access Points comes at no additional cost. If you're a bucket owner but don't own the Multi-Region Access Point, you pay only for data transfer and request costs. Multi-Region Access Point owners pay for data routing and internet-acceleration costs. For more information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/).
- Enable replica modification sync for each replication rule to also keep metadata changes to your objects in sync. For more information, see [Enabling replica modification sync](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-for-metadata-changes.html#enabling-replication-for-metadata-changes).
- Enable Amazon CloudWatch metrics to [monitor replication events](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-metrics.html). CloudWatch metrics fees apply. For more information, see [Amazon CloudWatch pricing](https://aws.amazon.com/cloudwatch/pricing/).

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

### View the replication rules for your Multi-Region Access Point

With Multi-Region Access Points, you can either set up one-way replication rules or two-way (bidirectional) replication rules. For information about how to manage your replication rules, see [Managing replication rules by using the Amazon S3 console](https://docs.aws.amazon.com/AmazonS3/latest/userguide/disable-replication.html).

**To view the replication rules for your Multi-Region Access Point**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Multi-Region Access Points**.

1. Choose the name of your Multi-Region Access Point.

1. Choose the **Replication and failover** tab.

1. Scroll down to the **Replication rules** section. This section lists all of the replication rules that have been created for your Multi-Region Access Point.

   > [!NOTE]
   > If you’ve added a bucket from another account to this Multi-Region Access Point, you must have the `s3:GetBucketReplication` permission from the bucket owner to view the replication rules for that bucket.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPointBucketReplication.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPointBucketReplication.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/mrap-view-replication-rules.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/mrap-view-replication-rules.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "View the replication rules for your Multi-Region Access Point" (decision 2026-12-02).
- Omitted: the source's **Topics** list, which only links to other pages of the guide and to headings of this page.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-add-config.html (retrieved 2026-12-02): the source page has no code, so the replication configuration XML structure is borrowed from the page "Replication configuration file elements" of this skill.
- Corrected from the official docs: the source says "minutes (backed by a service-level agreement)"; the comparison table on the page "Replicating objects within and across Regions" (https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html, retrieved 2026-12-02) states "Backed by SLA to replicate 99.9 percent of objects within 15 minutes", so the sentence reads "minutes; the service-level agreement (SLA) commits to 99.9 percent".

## Related

- [data-protection](./README.md)
- [Create one-way replication rules for your Multi-Region Access Point](./mrap-create-one-way-replication-rules.md)
- [Create two-way replication rules for your Multi-Region Access Point](./mrap-create-two-way-replication-rules.md)
- [Replicating metadata changes with replica modification sync](./replication-for-metadata-changes.md)
- [Meeting compliance requirements with S3 Replication Time Control](./replication-time-control.md)
- [Using S3 Replication metrics](./repl-metrics.md)
- [Making requests through a Multi-Region Access Point](./multiregionaccesspointrequests.md)
