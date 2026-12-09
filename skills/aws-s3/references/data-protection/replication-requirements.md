---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-requirements.html
---

# Requirements and considerations for replication

## Signature / Usage

Amazon S3 replication requires the following:

- The source bucket owner must have the source and destination AWS Regions enabled for their account. The destination bucket owner must have the destination Region enabled for their account.

  For more information about enabling or disabling an AWS Region, see [Specify which AWS Regions your account can use](https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-regions.html) in the *AWS Account Management Reference Guide*.
- Both source and destination buckets must have versioning enabled. For more information about versioning, see [Retaining multiple versions of objects with S3 Versioning](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html).
- Amazon S3 must have permissions to replicate objects from the source bucket to the destination bucket or buckets on your behalf. For more information about these permissions, see [Setting up permissions for live replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/setting-repl-config-perm-overview.html).
- If the owner of the source bucket doesn't own the object in the bucket, the object owner must grant the bucket owner `READ` and `READ_ACP` permissions with the object access control list (ACL). For more information, see [Access control list (ACL) overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html).
- If the source bucket has S3 Object Lock enabled, the destination buckets must also have S3 Object Lock enabled.

  To enable replication on a bucket that has Object Lock enabled, you must use the AWS Command Line Interface, REST API, or AWS SDKs. For more general information, see [Locking objects with Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html).

> [!NOTE]
> You must grant two new permissions on the source S3 bucket in the AWS Identity and Access Management (IAM) role that you use to set up replication. The two new permissions are `s3:GetObjectRetention` and `s3:GetObjectLegalHold`. If the role has an `s3:Get*` permission, it satisfies the requirement. For more information, see [Setting up permissions for live replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/setting-repl-config-perm-overview.html).

For more information, see [Setting up live replication overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-how-setup.html).

If you are setting the replication configuration in a *cross-account scenario*, where the source and destination buckets are owned by different AWS accounts, the following additional requirement applies:

- The owner of the destination buckets must grant the owner of the source bucket permissions to replicate objects with a bucket policy. For more information, see [(Optional) Step 3: Granting permissions when the source and destination buckets are owned by different AWS accounts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/setting-repl-config-perm-overview.html#setting-repl-config-crossacct).
- The destination buckets cannot be configured as Requester Pays buckets. For more information, see [Using Requester Pays general purpose buckets for storage transfers and usage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/RequesterPaysBuckets.html).

### Considerations for replication

Before you create a replication configuration, be aware of the following considerations.

#### Lifecycle configuration and object replicas

The time it takes for Amazon S3 to replicate an object depends on the size of the object. For large objects, it can take several hours. Although it might take a while before a replica is available in the destination, it takes the same amount of time to create the replica as it took to create the corresponding object in the source bucket. If a lifecycle configuration is enabled on a destination bucket, the lifecycle rules honor the original creation time of the object, not when the replica became available in the destination bucket.

Replication configuration requires the bucket to be versioning-enabled. When you enable versioning on a bucket, keep the following in mind:

- If you have an object Expiration lifecycle configuration, after you enable versioning, add a `NoncurrentVersionExpiration` policy to maintain the same permanent delete behavior as before you enabled versioning.
- If you have a Transition lifecycle configuration, after you enable versioning, consider adding a `NoncurrentVersionTransition` policy.

You can also use an S3 Lifecycle rule to manage incomplete multipart uploads in destination buckets. For more information, see [Managing incomplete multipart uploads in destination buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-requirements.html#replication-and-incomplete-mpu).

#### Managing incomplete multipart uploads in destination buckets

When a source object was uploaded with multipart upload, Amazon S3 replicates it to the destination bucket with multipart upload. As with any multipart upload, if the upload isn't completed, its parts remain in the destination bucket until the upload is stopped. As a best practice, we recommend that you configure an S3 Lifecycle rule on the destination bucket by using the `AbortIncompleteMultipartUpload` action to minimize your storage costs. For more information, see [Configuring a bucket lifecycle configuration to delete incomplete multipart uploads](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpu-abort-incomplete-mpu-lifecycle-config.html).

#### Versioning configuration and replication configuration

Both the source and destination buckets must be versioning-enabled when you configure replication on a bucket. After you enable versioning on both the source and destination buckets and configure replication on the source bucket, you will encounter the following issues:

- If you attempt to disable versioning on the source bucket, Amazon S3 returns an error. You must remove the replication configuration before you can disable versioning on the source bucket.
- If you disable versioning on the destination bucket, replication fails. The source object has the replication status `FAILED`.

#### Using S3 Replication with S3 Intelligent-Tiering

S3 Intelligent-Tiering is a storage class that is designed to optimize storage costs by automatically moving data to the most cost-effective access tier. For a small monthly object monitoring and automation charge, S3 Intelligent-Tiering monitors access patterns and automatically moves objects that have not been accessed to lower-cost access tiers.

Replicating objects stored in S3 Intelligent-Tiering with S3 Batch Replication or invoking [CopyObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CopyObject.html) or [UploadPartCopy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPartCopy.html) constitutes access. In these cases, the source objects of the copy or replication operations are tiered up.

For more information about S3 Intelligent-Tiering see, [Managing storage costs with Amazon S3 Intelligent-Tiering](https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering.html).

#### Logging configuration and replication configuration

If Amazon S3 delivers logs to a bucket that has replication enabled, it replicates the log objects.

If [server access logs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html) or [AWS CloudTrail logs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cloudtrail-logging.html) are enabled on your source or destination bucket, Amazon S3 includes replication-related requests in the logs. For example, Amazon S3 logs each object that it replicates.

#### CRR and the destination Region

Amazon S3 Cross-Region Replication (CRR) is used to copy objects across S3 buckets in different AWS Regions. You might choose the Region for your destination bucket based on either your business needs or cost considerations. For example, inter-Region data transfer charges vary depending on the Regions that you choose.

Suppose that you chose US East (N. Virginia) (`us-east-1`) as the Region for your source bucket. If you choose US West (Oregon) (`us-west-2`) as the Region for your destination buckets, you pay more than if you choose the US East (Ohio) (`us-east-2`) Region. For pricing information, see "Data Transfer Pricing" in [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/).

There are no data transfer charges associated with Same-Region Replication (SRR).

#### S3 Batch Replication

For information about considerations for Batch Replication, see [S3 Batch Replication considerations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-batch-replication-batch.html#batch-replication-considerations).

#### S3 Replication Time Control

For information about best practices and considerations for S3 Replication Time Control (S3 RTC), see [Best practices and guidelines for S3 RTC](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-time-control.html#rtc-best-practices).

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/setting-repl-config-perm-overview.html

```json
{
   "Version":"2012-10-17",
   "Statement":[
      {
         "Effect":"Allow",
         "Principal":{
            "Service":"s3.amazonaws.com"
         },
         "Action":"sts:AssumeRole"
      }
   ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-requirements.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-requirements.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source says "`NonCurrentVersionExpiration`"; the S3 API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3/service/2006-03-01/s3-2006-03-01.json, api-models-aws commit `5f67801`, 2026-11-30) names the lifecycle rule member `NoncurrentVersionExpiration`.
- Corrected from the official docs: the source says "`NonCurrentVersionTransition`"; the S3 API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3/service/2006-03-01/s3-2006-03-01.json, api-models-aws commit `5f67801`, 2026-11-30) names the shape `NoncurrentVersionTransition` (lifecycle rule member `NoncurrentVersionTransitions`).
- Omitted: the source's **Topics** list, which links to the headings of this page by in-page anchors; the headings are kept as they are.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/setting-repl-config-perm-overview.html (retrieved 2026-12-02): the page lists requirements for replication including the IAM role Amazon S3 assumes, and the trust policy is borrowed from the page "Setting up permissions for live replication" of this skill.

## Related

- [data-protection](./README.md)
- [Setting up permissions for live replication](./setting-repl-config-perm-overview.md)
- [Setting up live replication overview](./replication-how-setup.md)
- [Replicating existing objects with Batch Replication](./s3-batch-replication-batch.md)
- [Meeting compliance requirements with S3 Replication Time Control](./replication-time-control.md)
