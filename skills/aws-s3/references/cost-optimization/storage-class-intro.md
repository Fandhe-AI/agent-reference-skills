---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html
---

# Understanding and managing Amazon S3 storage classes

## Signature / Usage

Each object in Amazon S3 has a storage class associated with it. By default, objects in S3 are stored in the S3 Standard storage class, however Amazon S3 offers a range of other storage classes for the objects that you store. You choose a class depending on your use case scenario and performance access requirements. Choosing a storage class designed for your use case lets you optimize storage costs, performance, and availability for your objects. All of these storage classes offer high durability.

The following sections provide details of the various storage classes and how to set the storage class for your objects.

**Topics**
- [Storage classes for frequently accessed objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html#sc-freq-data-access)
- [Storage class for automatically optimizing data with changing or unknown access patterns](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html#sc-dynamic-data-access)
- [Storage classes for infrequently accessed objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html#sc-infreq-data-access)
- [Storage classes for rarely accessed objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html#sc-glacier)
- [Storage class for Amazon S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html#s3-outposts)
- [Comparing the Amazon S3 storage classes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html#sc-compare)
- [Setting the storage class of an object](https://docs.aws.amazon.com/AmazonS3/latest/userguide/sc-howtoset.html)
- [Setting the default storage class for a bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-default-storage-class.html)
- [Amazon S3 analytics – Storage Class Analysis](https://docs.aws.amazon.com/AmazonS3/latest/userguide/analytics-storage-class.html)
- [Managing storage costs with Amazon S3 Intelligent-Tiering](https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering.html)
- [Understanding S3 Glacier storage classes for long-term data storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/glacier-storage-classes.html)
- [Working with archived objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/archived-objects.html)

### Storage classes for frequently accessed objects

For performance-sensitive use cases (those that require millisecond access time) and frequently accessed data, Amazon S3 provides the following storage classes:
- **S3 Standard** (`STANDARD`) – The default storage class. Amazon S3 assigns the S3 Standard storage class when you don't specify a storage class on upload and you haven't set a different default storage class for the bucket. For more information, see [Setting the default storage class for a bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-default-storage-class.html). To help you optimize costs between S3 Standard and S3 Standard-IA you can use [Amazon S3 analytics – Storage Class Analysis](https://docs.aws.amazon.com/AmazonS3/latest/userguide/analytics-storage-class.html).
- **S3 Express One Zone** (`EXPRESS_ONEZONE`) – Amazon S3 Express One Zone is a high-performance, single-zone Amazon S3 storage class that is purpose-built to deliver consistent, single-digit millisecond data access for your most latency-sensitive applications. S3 Express One Zone is the lowest latency cloud object storage class available today, with data access speed up to 10x faster and with request costs 50 percent lower than S3 Standard. With S3 Express One Zone, your data is redundantly stored on multiple devices within a single Availability Zone. For more information, see [S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-high-performance.html#s3-express-one-zone).
- **Reduced Redundancy Storage** (`REDUCED_REDUNDANCY`) – The Reduced Redundancy Storage (RRS) class is designed for noncritical, reproducible data that can be stored with less redundancy than the S3 Standard storage class.
  > [!IMPORTANT]
  > We recommend not using this storage class. The S3 Standard storage class is more cost-effective.

  For durability, RRS objects have an average annual expected loss of 0.01 percent of objects. If an RRS object is lost, when requests are made to that object, Amazon S3 returns a 405 error.

### Storage class for automatically optimizing data with changing or unknown access patterns

**S3 Intelligent-Tiering** (`INTELLIGENT_TIERING`) is an Amazon S3 storage class that's designed to optimize storage costs by automatically moving data to the most cost-effective access tier, without performance impact or operational overhead. S3 Intelligent-Tiering is the only cloud storage class that delivers automatic cost savings by moving data on a granular object level between access tiers when access patterns change. S3 Intelligent-Tiering is the ideal storage class when you want to optimize storage costs for data that has unknown or changing access patterns. There are no retrieval fees for S3 Intelligent-Tiering.

For a small monthly object monitoring and automation fee, S3 Intelligent-Tiering monitors access patterns and automatically moves objects that have not been accessed to lower-cost access tiers. S3 Intelligent-Tiering delivers automatic storage cost savings in three low-latency and high-throughput access tiers. For data that can be accessed asynchronously, you can choose to activate automatic archiving capabilities within the S3 Intelligent-Tiering storage class. S3 Intelligent-Tiering is designed for 99.9% availability and 99.999999999% durability.

S3 Intelligent-Tiering automatically stores objects in three access tiers:
- **Frequent Access** – Objects that are uploaded or transitioned to S3 Intelligent-Tiering are automatically stored in the Frequent Access tier.
- **Infrequent Access** – S3 Intelligent-Tiering moves objects that have not been accessed in 30 consecutive days to the Infrequent Access tier.
- **Archive Instant Access** – With S3 Intelligent-Tiering, any existing objects that have not been accessed for 90 consecutive days are automatically moved to the Archive Instant Access tier.

In addition to these three tiers, S3 Intelligent-Tiering offers two optional archive access tiers:
- **Archive Access** – S3 Intelligent-Tiering provides you with the option to activate the Archive Access tier for data that can be accessed asynchronously. After activation, the Archive Access tier automatically archives objects that have not been accessed for a minimum of 90 consecutive days.
- **Deep Archive Access** – S3 Intelligent-Tiering provides you with the option to activate the Deep Archive Access tier for data that can be accessed asynchronously. After activation, the Deep Archive Access tier automatically archives objects that have not been accessed for a minimum of 180 consecutive days.

  > [!NOTE]
  > Only activate the Archive Access tier for 90 days if you want to bypass the Archive Instant Access tier. The Archive Access tier delivers slightly lower-cost storage with minute-to-hour retrieval times. The Archive Instant Access tier delivers millisecond access and high-throughput performance.
  > Activate the Archive Access and Deep Archive Access tiers only if your objects can be accessed asynchronously by your application. If the object that you are retrieving is stored in the Archive Access or Deep Archive Access tiers, first restore the object by using `RestoreObject`.

You can [move newly created data to S3 Intelligent-Tiering](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-intelligent-tiering.html#moving-data-to-int-tiering), setting it as your default storage class. You can also choose to activate one or both of the archive access tiers by using the [`PutBucketIntelligentTieringConfiguration`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketIntelligentTieringConfiguration.html) API operation, the AWS CLI, or the Amazon S3 console. For more information about using S3 Intelligent-Tiering and activating the archive access tiers, see [Using S3 Intelligent-Tiering](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-intelligent-tiering.html).

To access objects in the Archive Access or Deep Archive Access tiers, you first need to restore them. For more information, see [Restoring objects from the S3 Intelligent-Tiering Archive Access and Deep Archive Access tiers](https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering-managing.html#restore-data-from-int-tier-archive).

> [!NOTE]
> If the size of an object is less than 128 KB, it is not monitored and not eligible for auto-tiering. Smaller objects are always stored in the Frequent Access tier. For more information about S3 Intelligent-Tiering, see [S3 Intelligent-Tiering access tiers](https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering-overview.html#intel-tiering-tier-definition).

### Storage classes for infrequently accessed objects

The **S3 Standard-IA** and **S3 One Zone-IA** storage classes are designed for long-lived and infrequently accessed data. (IA stands for *infrequent access*.) S3 Standard-IA and S3 One Zone-IA objects are available for millisecond access (similar to the S3 Standard storage class). Amazon S3 charges a retrieval fee for these objects, so they are most suitable for infrequently accessed data. For pricing information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/).

For example, you might choose the S3 Standard-IA and S3 One Zone-IA storage classes to do the following:
- For storing backups.
- For older data that is accessed infrequently, but that still requires millisecond access. For example, when you upload data, you might choose the S3 Standard storage class, and use lifecycle configuration to tell Amazon S3 to transition the objects to the S3 Standard-IA or S3 One Zone-IA class.

  For more information about lifecycle management, see [Managing the lifecycle of objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html).

> [!NOTE]
> The S3 Standard-IA and S3 One Zone-IA storage classes are suitable for objects larger than 128 KB that you plan to store for at least 30 days. If an object is less than 128 KB, Amazon S3 charges you for 128 KB. If you delete an object before the end of the 30-day minimum storage duration period, you are charged for 30 days. Objects that are deleted, overwritten, or transitioned to a different storage class before 30 days will incur the normal storage usage charge plus a pro-rated charge for the remainder of the 30-day minimum. For pricing information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/).

These storage classes differ as follows:
- **S3 Standard-IA** (`STANDARD_IA`) – Amazon S3 stores the object data redundantly across multiple geographically separated Availability Zones (similar to the S3 Standard storage class). S3 Standard-IA objects are resilient to the loss of an Availability Zone. This storage class offers greater availability and resiliency than the S3 One Zone-IA class. To help you optimize costs between S3 Standard and S3 Standard-IA you can use [Amazon S3 analytics – Storage Class Analysis](https://docs.aws.amazon.com/AmazonS3/latest/userguide/analytics-storage-class.html)
- **S3 One Zone-IA** (`ONEZONE_IA`) – Amazon S3 stores the object data in only one Availability Zone, which makes it less expensive than S3 Standard-IA. However, the data is not resilient to the physical loss of the Availability Zone resulting from disasters, such as earthquakes and floods. The S3 One Zone-IA storage class is as durable as S3 Standard-IA, but it is less available and less resilient. For a comparison of storage class durability and availability, see [Comparing the Amazon S3 storage classes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html#sc-compare) at the end of this section. For pricing information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/). For data residency and isolation use cases, you can create directory buckets in AWS Local Zones and use the S3 Express One Zone (`EXPRESS_ONEZONE`) and S3 One Zone-IA (`ONEZONE_IA`) storage classes. For more information about directory buckets in Local Zones, see [Data residency workloads](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-data-residency.html).

We recommend the following:
- **S3 Standard-IA** (`STANDARD_IA`) – Use for your primary or only copy of data that can't be re-created.
- **S3 One Zone-IA** (`ONEZONE_IA`) – Use if you can re-create the data if the Availability Zone fails, for object replicas when configuring S3 Cross-Region Replication (CRR). Also, for data residency and isolation, you can create directory buckets in AWS Local Zones and use the S3 One Zone-IA storage class.

### Storage classes for rarely accessed objects

The **S3 Glacier Instant Retrieval** (`GLACIER_IR`), **S3 Glacier Flexible Retrieval** (`GLACIER`), and **S3 Glacier Deep Archive** (`DEEP_ARCHIVE`) storage classes are designed for low-cost, long-term data storage and data archiving. These storage classes require minimum storage durations and retrieval fees making them most effective for rarely accessed data. For more information about S3 Glacier storage classes, see [Understanding S3 Glacier storage classes for long-term data storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/glacier-storage-classes.html).

Amazon S3 provides the following S3 Glacier storage classes:
- **S3 Glacier Instant Retrieval** (`GLACIER_IR`) – Use for long-term data that's rarely accessed and requires milliseconds retrieval. Data in this storage class is available for real-time access.
- **S3 Glacier Flexible Retrieval** (`GLACIER`) – Use for archives where portions of the data might need to be retrieved in minutes. Data in this storage class is archived, and not available for real-time access.
- **S3 Glacier Deep Archive** (`DEEP_ARCHIVE`) – Use for archiving data that rarely needs to be accessed. Data in this storage class is archived, and not available for real-time access.

#### Retrieving archived objects

You can set the storage class of an object to S3 Glacier Flexible Retrieval (`GLACIER`) or S3 Glacier Deep Archive (`DEEP_ARCHIVE`) in the same ways that you do for the other storage classes as described in the section [Setting the storage class of an object](https://docs.aws.amazon.com/AmazonS3/latest/userguide/sc-howtoset.html). However, S3 Glacier Flexible Retrieval and S3 Glacier Deep Archive objects are archived, and not available for real-time access. For more information, see [Understanding archival storage in S3 Glacier Flexible Retrieval and S3 Glacier Deep Archive](https://docs.aws.amazon.com/AmazonS3/latest/userguide/archival-storage.html).

> [!NOTE]
> When you use S3 Glacier storage classes, your objects remain in Amazon S3. You can't access them directly through the separate Amazon Glacier service. For information about the Amazon Glacier service, see the [Amazon Glacier Developer Guide](https://docs.aws.amazon.com/amazonglacier/latest/dev/).

### Storage class for Amazon S3 on Outposts

With Amazon S3 on Outposts, you can create S3 buckets on your AWS Outposts resources and store and retrieve objects on-premises for applications that require local data access, local data processing, and data residency. You can use the same API operations and features on AWS Outposts as you do on Amazon S3, including access policies, encryption, and tagging. You can use S3 on Outposts through the AWS Management Console, AWS CLI, AWS SDKs, or REST API.

S3 on Outposts provides a new storage class, S3 Outposts (`OUTPOSTS`). The S3 Outposts storage class is available only for objects stored in buckets on Outposts. If you try to use this storage class with an S3 bucket in an AWS Region, an `InvalidStorageClass` error occurs. In addition, if you try to use other S3 storage classes with objects stored in S3 on Outposts buckets, the same error occurs.

Objects stored in the S3 Outposts (`OUTPOSTS`) storage class are always encrypted by using server-side encryption with Amazon S3 managed encryption keys (SSE-S3). For more information, see [Using server-side encryption with Amazon S3 managed keys (SSE-S3)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingServerSideEncryption.html).

You can also explicitly choose to encrypt objects stored in the S3 Outposts storage class by using server-side encryption with customer-provided encryption keys (SSE-C). For more information, see [Using server-side encryption with customer-provided keys (SSE-C)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerSideEncryptionCustomerKeys.html).

> [!NOTE]
> S3 on Outposts doesn't support server-side encryption with AWS Key Management Service (AWS KMS) keys (SSE-KMS).

For more information about S3 on Outposts, see [What is S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/s3-outposts/S3onOutposts.html) in the *Amazon S3 on Outposts User Guide*.

### Comparing the Amazon S3 storage classes

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/sc-howtoset.html

```bash
aws s3api put-object --bucket {{{{amzn-s3-demo-bucket1}}}} --key {{dir-1/my_images.tar.bz2}} --storage-class {{GLACIER}} --body {{my_images.tar.bz2}}
```

## Options / Props

The following table compares the storage classes, including their availability, durability, minimum storage duration, and other considerations.

| Storage class | Designed for | Durability (designed for) | Availability (designed for) | Availability Zones | Min storage duration | Min billable object size | Other considerations  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S3 Standard (`STANDARD`) | Frequently accessed data (more than once a month) with millisecond access | 99.999999999%  | 99.99% | >= 3 | None | None | None |
| S3 Standard-IA (`STANDARD_IA`) | Long-lived, infrequently accessed data (once a month) with millisecond access | 99.999999999%  | 99.9% | >= 3 | 30 days | 128 KB | Per-GB retrieval fees apply.  |
| S3 Intelligent-Tiering (`INTELLIGENT_TIERING`) | Data with unknown, changing, or unpredictable access patterns | 99.999999999% | 99.9% | >= 3 | None | None | Monitoring and automation fees per object apply. No retrieval fees. Objects less than 128KB are not monitored and always stored in the Frequent Access tier. For more information, see [How S3 Intelligent-Tiering works](https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering-overview.html). |
| S3 One Zone-IA (`ONEZONE_IA`) | Recreatable, infrequently accessed data (once a month) with millisecond access | 99.999999999%  | 99.5% | 1 | 30 days | 128 KB | Per-GB retrieval fees apply. Not resilient to the loss of the Availability Zone. |
| S3 Express One Zone (`EXPRESS_ONEZONE`) | Single-digit millisecond data access for latency-sensitive applications within a single AWS Availability Zone | 99.999999999%  | 99.95% | 1 | None | None | S3 Express One Zone (`EXPRESS_ONEZONE`) objects are stored in a single AWS Availability Zone that you choose.  |
| S3 Glacier Instant Retrieval (`GLACIER_IR`) | Long-lived, archive data accessed once a quarter with millisecond access | 99.999999999%  | 99.9% | >= 3 | 90 days | 128 KB | Per-GB retrieval fees apply. |
| S3 Glacier Flexible Retrieval (`GLACIER`) | Long-lived archive data accessed once a year with retrieval times of minutes to hours | 99.999999999%  | 99.99% (after you restore objects) | >= 3 | 90 days | NA\* | Per-GB retrieval fees apply. You must first restore archived objects before you can access them. For information, see [Restoring an archived object](https://docs.aws.amazon.com/AmazonS3/latest/userguide/restoring-objects.html). |
| S3 Glacier Deep Archive (`DEEP_ARCHIVE`) | Long-lived archive data accessed less than once a year with retrieval times of hours | 99.999999999%  | 99.99% (after you restore objects) | >= 3 | 180 days | NA\*\* | Per-GB retrieval fees apply. You must first restore archived objects before you can access them. For information, see [Restoring an archived object](https://docs.aws.amazon.com/AmazonS3/latest/userguide/restoring-objects.html). |
| Reduced Redundancy Storage (`REDUCED_REDUNDANCY`) Not recommended | Noncritical, frequently accessed data with millisecond access | 99.99%  | 99.99% | >= 3 | None | None | None |

\* S3 Glacier Flexible Retrieval requires 40 KB of additional metadata for each archived object. This includes 32 KB of metadata charged at the S3 Glacier Flexible Retrieval rate (required to identify and retrieve your data), and an additional 8 KB data charged at the S3 Standard rate. The S3 Standard rate is required to maintain the user-defined name and metadata for objects archived to S3 Glacier Flexible Retrieval. For more information about storage classes, see [Amazon S3 storage classes](https://aws.amazon.com/s3/storage-classes/).

\*\* S3 Glacier Deep Archive requires 40 KB of additional metadata for each archived object. This includes 32 KB of metadata charged at the S3 Glacier Deep Archive rate (required to identify and retrieve your data), and an additional 8 KB data charged at the S3 Standard rate. The S3 Standard rate is required to maintain the user-defined name and metadata for objects archived to Amazon S3 Glacier Deep Archive. For more information about storage classes, see [Amazon S3 storage classes](https://aws.amazon.com/s3/storage-classes/).

Be aware that all of the storage classes except for S3 One Zone-IA (`ONEZONE_IA`) and S3 Express One Zone (`EXPRESS_ONEZONE`) are designed to be resilient to the physical loss of an Availability Zone resulting from disasters. Also, consider costs, in addition to the performance requirements of your application scenario. For storage class pricing, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Cloudflare R2 is covered by the cloudflare-storage skill, Google Cloud Storage by gcp-storage, and Supabase Storage by supabase; this page covers Amazon S3 only.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/sc-howtoset.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page describes S3 storage classes, and the borrowed command uploads an object with an explicit storage class.
- Corrected from the official docs: the source says "Storage ** ("; the space inside the closing or opening emphasis markers is removed so that the bold text renders (markdownlint MD037).

## Related

- [README](./README.md)
