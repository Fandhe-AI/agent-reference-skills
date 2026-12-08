---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points.html
---

# Managing access to shared datasets with access points

## Signature / Usage

Amazon S3 access points simplify data access for any AWS service or customer application that stores data in S3. Access points are named network endpoints that are attached to a data source such as a bucket, Amazon FSx for NetApp ONTAP volume, Amazon FSx for OpenZFS volume, or an Amazon S3 recovery point in AWS Backup. For information about working with buckets, see [General purpose buckets overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingBucket.html). For information about working with FSx for NetApp ONTAP, see [What is Amazon FSx for NetApp ONTAP](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/what-is-fsx-ontap.html) in the *FSx for ONTAP User Guide*. For information about working with FSx for OpenZFS, see [What is Amazon FSx for OpenZFS](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/what-is-fsx.html) in the *FSx for OpenZFS User Guide*. An Amazon S3 recovery point (or backup) represents the content of an S3 bucket at a specified point in time, created by AWS Backup. For information about working with Amazon S3 backups, see [Amazon S3 backups](https://docs.aws.amazon.com/aws-backup/latest/devguide/s3-backups.html) in the *AWS Backup Developer Guide*.

You can use access points to perform S3 object operations, such as `GetObject` and `PutObject`. Each access point has distinct permissions and network controls that S3 applies for any request that is made through that access point. Each endpoint enforces a customized access point policy that allow you to control use by resource, user, or other conditions. If your access point is attached to a bucket the access point policy works in conjunction with the underlying bucket policy. You can configure any access point to accept requests only from a virtual private cloud (VPC) to restrict Amazon S3 data access to a private network. You can also configure custom block public access settings for each access point.

The topics in this section explain how to work with Amazon S3 access points. For topics on using access points with directory buckets see, [Managing access to shared datasets in directory buckets with access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets.html).

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/creating-access-points.html.

```
aws s3control create-access-point --name {{example-ap}} --account-id {{111122223333}} --bucket {{amzn-s3-demo-bucket}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the note that begins "You can only use access points to perform operations on objects." https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-service-api-support.html (this skill's page "Access point compatibility", retrieved 2026-12-02) lists bucket operations such as `GetBucketLocation` and `GetBucketAcl` as supported for an access point attached to an S3 bucket, and the `GetBucketLocation` definition in this skill's `references/api/s3/` pages states "When you use this API operation with an access point, provide the alias of the access point in place of the bucket name."
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/creating-access-points.html (retrieved 2026-12-02): the source page has no code block of its own; it shows the `aws s3control create-access-point` command that creates the access point this page introduces.

## Related

- [README](./README.md)
- [Access points naming rules, restrictions, and limitations](./access-points-restrictions-limitations-naming-rules.md)
- [Referencing access points with ARNs, access point aliases, or virtual-hosted–style URIs](./access-points-naming.md)
- [Access point compatibility](./access-points-service-api-support.md)
- [Configuring IAM policies for using access points](./access-points-policies.md)
- [Monitoring and logging access points](./access-points-monitoring-logging.md)
- [Creating an access point](./creating-access-points.md)
- [Creating access points restricted to a virtual private cloud](./access-points-vpc.md)
- [Managing public access to access points for general purpose buckets](./access-points-bpa-settings.md)
- [List your access points for general purpose buckets](./access-points-list.md)
- [View details for your access point for general purpose buckets](./access-points-details.md)
- [Delete your access point for a general purpose bucket](./access-points-delete.md)
- [List objects through an access point for a general purpose bucket](./list-object-ap.md)
- [Download an object through an access point for a general purpose bucket](./get-object-ap.md)
- [Configure access control lists (ACLs) through an access point for a general purpose bucket](./put-acl-permissions-ap.md)
- [Upload an object through an access point for a general purpose bucket](./put-object-ap.md)
- [Add a tag-set through an access point for a general purpose bucket](./add-tag-set-ap.md)
- [Delete an object through an access point for a general purpose bucket](./delete-object-ap.md)
