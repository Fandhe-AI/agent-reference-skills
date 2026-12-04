---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html
---

# Working with directory buckets

## Signature / Usage

Amazon S3 directory buckets provide S3 storage that's optimized for high-performance and data residency workloads. Depending on the location, directory buckets support the S3 Express One Zone storage class for workloads that require consistent single-digit millisecond data access, or the S3 One Zone-Infrequent Access (S3 One Zone-IA) storage class for workloads that require data to remain in a specific location.

Each directory bucket stores data in a single Zone that you select when you create the bucket, either an Availability Zone or an AWS Local Zone. Directory buckets use a hierarchical namespace that organizes objects into directories and lets individual directories scale horizontally as your workload grows.

For more information about directory buckets, see the following topics.
- [Choose a directory bucket location for your workload](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html#directory-buckets-use-cases)
- [Inactive directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html#directory-buckets-inactive)
- [Directory bucket naming format](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html#directory-buckets-name)
- [Directory bucket structure](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html#directory-buckets-index)
- [Object key names](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html#directory-buckets-key-names)
- [Access management](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html#directory-buckets-access-management)
- [Directory bucket quotas](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html#directory-buckets-quotas)
- [Creating and using directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html#directory-buckets-working)

### Choose a directory bucket location for your workload

Choose a bucket location based on the performance and data residency requirements of your workload. The location determines which storage classes are supported.
- For high-performance use cases, create a directory bucket in an Availability Zone that supports the S3 Express One Zone storage class. You can co-locate storage with your compute resources in the same Availability Zone for the best performance. For more information, see [High performance workloads](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-high-performance.html).
- For data residency use cases, create a directory bucket in an AWS Local Zone or an AWS Dedicated Local Zone. Directory buckets in Local Zones support the S3 One Zone-Infrequent Access (S3 One Zone-IA) storage class. Directory buckets in Dedicated Local Zones can support S3 Express One Zone or S3 One Zone-IA based on your configuration. For more information, see [Data residency workloads](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-data-residency.html).

### Inactive directory buckets in Availability Zones

Directory buckets in Availability Zones that receive no requests for at least 90 days transition to an inactive state. While inactive, a directory bucket is temporarily unavailable for reads and writes but retains all storage, object metadata, and bucket metadata. Storage charges continue to apply. When you make a request to an inactive bucket, it typically returns to an active state within a few minutes. During this transition, reads and writes return an HTTP `503 (Service Unavailable)` error code. This behavior doesn't apply to directory buckets in Local Zones.

### Directory bucket naming format

A directory bucket name consists of a base name that you provide and a suffix that contains the ID of the Zone (Availability Zone or Local Zone) where your bucket is located. Directory bucket names must use the following format and follow the naming rules for directory buckets:

```
{bucket-base-name}--{zone-id}--x-s3
```

The following directory bucket name contains the Availability Zone ID `usw2-az1`:

```
bucket-base-name--usw2-az1--x-s3
```

For more information, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html).

### Directory bucket structure

In a directory bucket, the forward slash (`/`) is the only supported delimiter and defines directory boundaries within an object key. For example, uploading an object with the key `dir1/dir2/file1.txt` creates the directories `dir1/` and `dir1/dir2/` if they don't already exist, then stores `file1.txt` in `dir1/dir2/`.

The directory bucket indexing model returns unsorted results for the `ListObjectsV2` API operation. If you need to limit your results to a subsection of your bucket, you can specify a subdirectory path in the `prefix` parameter, for example, `prefix=dir1/`.

### Object key names

Object keys that share a directory path reuse the same subdirectories. For guidance about designing directory hierarchies for performance, see [Optimizing S3 Express One Zone performance](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-optimizing-performance.html).

### Access management

Access to directory buckets is controlled by IAM and uses the s3express namespace prefix. By default, users don't have permissions to S3 directory buckets. To grant permissions, use IAM to create users, groups, or roles and attach permissions to those identities. For more information, see [Authorizing Regional endpoint API operations with IAM](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html).

Directory buckets have all S3 Block Public Access settings enabled by default. S3 Object Ownership is set to bucket owner enforced and access control lists (ACLs) are disabled. You can't modify these settings.

You can also control access to directory buckets through access points. Access points simplify managing data access at scale for shared datasets in Amazon S3. Access points are unique hostnames you create to enforce distinct permissions and network controls for all requests made through an access point. For more information, see [Managing access to shared datasets in directory buckets with access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets.html).

### Directory bucket quotas

Quotas, also referred to as limits, are the maximum number of service resources or operations for your AWS account. For more information about quotas in Amazon S3, see [Amazon S3 quotas](https://docs.aws.amazon.com/general/latest/gr/s3.html#limits_s3).

| Name | Default | Adjustable | Description |
| --- | --- | --- | --- |
| Directory buckets | Each Account: 100 | [Yes](https://console.aws.amazon.com/servicequotas/home/services/s3/quotas/L-775A314D) | The number of Amazon S3 directory buckets that you can create in an account. |
| Read TPS per directory bucket | Each directory bucket: up to 200,000 read TPS | To request a quota increase, contact [Support](https://support.console.aws.amazon.com/support/home#/case/create?issueType=service-limit-increase). | The number of GET/HEAD requests per second per directory bucket. |
| Write TPS per directory bucket | Each directory bucket: up to 100,000 write TPS | To request a quota increase, contact [Support](https://support.console.aws.amazon.com/support/home#/case/create?issueType=service-limit-increase). | The number of PUT/DELETE requests per second per directory bucket. |

### Creating and using directory buckets

For more information about working with directory buckets, see the following topics.

#### Understand and develop with directory buckets
- To compare directory buckets with general purpose buckets, see [Differences for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-differences.html).
- To build applications that use directory buckets, see [Developing with directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-developing.html).
- To improve application performance, see [Optimizing S3 Express One Zone performance](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-optimizing-performance.html).

#### Create and manage directory buckets
- To name a directory bucket, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html).
- To inspect a bucket, see [Viewing directory bucket properties](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-view.html).
- To find your buckets, see [Listing directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-ListExamples.html).
- To remove the objects from a bucket, see [Emptying a directory bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-empty.html).
- To remove a bucket, see [Deleting a directory bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-delete.html).
- To categorize and manage buckets, see [Using tags with S3 directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-tagging.html).

#### Configure access and networking
- To configure network connectivity, see [Networking for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-networking.html).
- To control bucket-level permissions, see [Managing directory bucket policies](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-bucket-policy.html).
- To verify access, see [Determining whether you can access a directory bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-HeadExamples.html).
- To understand security controls, see [Security for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security.html).
- To manage access to shared datasets, see [Managing access to shared datasets in directory buckets with access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets.html).

#### Work with objects and test resilience
- To use object operations, see [Working with objects in a directory bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects.html).
- To test how an application responds to an Availability Zone interruption, see [Resilience testing in S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-fis.html).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [overview](./README.md)
- [creating-buckets-s3](./creating-buckets-s3.md)
- [optimizing-performance](./optimizing-performance.md)
- [s3-tables](./s3-tables.md)
