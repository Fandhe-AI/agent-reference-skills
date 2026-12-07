---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-resources.html
---

# Creating and managing S3 Files resources

## Signature / Usage

This page describes how to create, configure, and manage S3 Files resources. To manage your resources using the AWS CLI, see [S3 Files API reference](https://docs.aws.amazon.com/AmazonS3/latest/API/API_Operations_Amazon_S3_Files.html).

**File systems**
A shared file system linked to your S3 bucket. It stores a fraction of your actively used S3 data as files and directories so that your applications and users can benefit from low-latency performance. You can access your data using standard file system operations, including reading, writing, and locking files.
- [Creating file systems](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-file-systems-creating.html)
- [Deleting file systems](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-file-systems-deleting.html)

**Mount targets**
A mount target provides network access to your file system within a single Availability Zone in your VPC. You need at least one mount target to access your file system from compute resources, and you can create a maximum of one mount target per Availability Zone. We recommend creating one mount target in each Availability Zone you operate in so that your compute resources always have a local network path to the file system, improving both availability and latency. When you create a file system using the AWS Management Console, S3 Files automatically creates one mount target in every Availability Zone in your default VPC.
- [Creating mount targets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-mount-targets-creating.html)
- [Managing mount targets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-mount-targets-managing.html)
- [Deleting mount targets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-mount-targets-deleting.html)

**File system policies**
A file system policy is an optional IAM resource policy that you can create for your S3 file system to control NFS client access to the file system.
- [Creating file system policies](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-file-system-policies-creating.html)
- [Deleting file system policies](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-file-system-policies-deleting.html)

**Access points**
Access points are application-specific entry points to a file system that simplify managing data access at scale for shared datasets. You can use access points to enforce user identities and permissions for all file system requests that are made through the access point. Additionally, access points can restrict clients to only access data within a specified root directory and its subdirectories. When you create a file system using the AWS Management Console, S3 Files automatically creates one access point for the file system.
A file system can have a maximum of 25,000 access points. For more information, see [Unsupported features, limits, and quotas](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-quotas.html).
- [Creating access points for an S3 file system](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-access-points-creating.html)
- [Deleting access points for an S3 file system](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-access-points-deleting.html)

**Tags**
Tags are key-value pairs that you define and associate with your S3 Files resources to help organize, identify, and manage them.
- [Tagging S3 Files resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-tagging.html)

### CloudFormation template

You can also use CloudFormation templates to create and manage S3 Files resources. See [Amazon Simple Storage Service Files (Amazon S3 Files)](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/AWS_S3Files.html) in the *AWS CloudFormation User Guide* for all available S3 Files resource types.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-file-systems-creating.html

```bash
aws s3files create-file-system --region {{aws-region}} --bucket {{s3-bucket-arn}} --client-token {{idempotency-token}} --role-arn {{iam-role}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-resources.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-resources.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-file-systems-creating.html (retrieved 2026-12-02): creating a file system, one of the resources this page lists.

## Related

- [working-with-amazon-s3-files](./README.md)
- [Mounting S3 file systems on Amazon EKS](./s3-files-mounting-eks.md)
- [Mounting S3 file systems on Amazon ECS](./s3-files-mounting-ecs.md)
- [Tutorial: Mount an S3 file system across accounts](./s3-files-cross-account.md)
- [Creating file systems](./s3-files-file-systems-creating.md)
- [Deleting file systems](./s3-files-file-systems-deleting.md)
- [Creating mount targets](./s3-files-mount-targets-creating.md)
