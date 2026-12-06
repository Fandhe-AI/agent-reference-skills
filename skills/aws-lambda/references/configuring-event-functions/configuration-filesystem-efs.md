---
source: https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem-efs.html
---

# Configuring Amazon EFS file system access

## Signature / Usage

You can configure a function to mount an Amazon Elastic File System (Amazon EFS) file system to a local directory. Amazon EFS is a serverless file system that scales automatically with your workloads. With Amazon EFS, your function code can access and modify shared resources safely and at high concurrency.

### Execution role and user permissions

If the file system doesn't have a user-configured AWS Identity and Access Management (IAM) policy, EFS uses a default policy that grants full access to any client that can connect to the file system using a file system mount target. If the file system has a user-configured IAM policy, your function's execution role must have the correct `elasticfilesystem` permissions.

**Execution role permissions**
- **elasticfilesystem:ClientMount**
- **elasticfilesystem:ClientWrite (not required for read-only connections)**

These permissions are included in the **AmazonElasticFileSystemClientReadWriteAccess** managed policy. Additionally, your execution role must have the [permissions required to connect to the file system's VPC](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html#configuration-vpc-permissions).

When you configure a file system, Lambda uses your permissions to verify mount targets. To configure a function to connect to a file system, your user needs the following permissions:

**User permissions**
- **elasticfilesystem:DescribeMountTargets**

### Configuring a file system and access point

Create a file system in Amazon EFS with a mount target in every Availability Zone that your function connects to. For performance and resilience, use at least two Availability Zones. For example, in a simple configuration you could have a VPC with two private subnets in separate Availability Zones. The function connects to both subnets and a mount target is available in each. Ensure that NFS traffic (port 2049) is allowed by the security groups used by the function and mount targets.

> [!NOTE]
> When you create a file system, you choose a performance mode that can't be changed later. **General purpose** mode has lower latency, and **Max I/O** mode supports a higher maximum throughput and IOPS. For help choosing, see [Amazon EFS performance](https://docs.aws.amazon.com/efs/latest/ug/performance.html) in the *Amazon Elastic File System User Guide*.

An access point connects each instance of the function to the right mount target for the Availability Zone it connects to. For best performance, create an access point with a non-root path, and limit the number of files that you create in each directory. The following example creates a directory named `my-function` on the file system and sets the owner ID to 1001 with standard directory permissions (755).

**Example access point configuration**
- **Name** – `files`
- **User ID** – `1001`
- **Group ID** – `1001`
- **Path** – `/my-function`
- **Permissions** – `755`
- **Owner user ID** – `1001`
- **Group user ID** – `1001`

When a function uses the access point, it is given user ID 1001 and has full access to the directory.

For more information, see the following topics in the *Amazon Elastic File System User Guide*:
- [Creating resources for Amazon EFS](https://docs.aws.amazon.com/efs/latest/ug/creating-using.html)
- [Working with users, groups, and permissions](https://docs.aws.amazon.com/efs/latest/ug/accessing-fs-nfs-permissions.html)

### Connecting to a file system (console)

A function connects to a file system over the local network in a VPC. The subnets that your function connects to can be the same subnets that contain mount points for your file system, or subnets in the same Availability Zone that can route NFS traffic (port 2049) to the file system.

> [!NOTE]
> If your function is not already connected to a VPC, see [Giving Lambda Event Functions access to resources in an Amazon VPC](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html).

**To configure EFS file system access**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose a function.

1. Choose **Configuration** and then choose **File systems**.

1. Under **File system**, choose **Add file system**.

1. Select **EFS**.

1. Configure the following properties:
   - **EFS file system** – The access point for a file system in the same VPC.
   - **Local mount path** – The location where the file system is mounted on the Lambda function, starting with `/mnt/`.

**Pricing**
Amazon EFS charges for storage and throughput, with rates that vary by storage class. For details, see [Amazon EFS pricing](https://aws.amazon.com/efs/pricing).
Lambda charges for data transfer between VPCs. This only applies if your function's VPC is peered to another VPC with a file system. The rates are the same as for Amazon EC2 data transfer between VPCs in the same Region. For details, see [Lambda pricing](https://aws.amazon.com/lambda/pricing).

### Supported Regions

Amazon EFS for Lambda is available in all [commercial Regions](https://docs.aws.amazon.com/general/latest/gr/glos-chap.html#region) except Asia Pacific (New Zealand), Asia Pacific (Taipei), Asia Pacific (Malaysia), Asia Pacific (Thailand), and Canada West (Calgary).

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html

Adapted (not in the official docs): changed the handler from `index.js` to `index.handler` (file name `index`, exported function `handler`).

```
aws lambda create-function --function-name {{my-function}} \
--runtime {{nodejs24.x}} --handler {{index.handler}} --zip-file {{fileb://function.zip}} \
--role {{arn:aws:iam::123456789012:role/lambda-role}} \
--vpc-config Ipv6AllowedForDualStack={{true}},SubnetIds={{subnet-071f712345678e7c8}},{{subnet-07fd123456788a036}},SecurityGroupIds={{sg-085912345678492fb}}
```

### File systems

You can configure a Lambda function to mount a file system to a local directory. Lambda supports the following file system types:
- **[Amazon Elastic File System (Amazon EFS)](https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem-efs.html)** – Serverless file system that scales automatically with your workloads.
- **[Amazon S3 Files](https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem-s3files.html)** – Serverless file system for mounting your Amazon S3 bucket. Amazon S3 Files provides access to your Amazon S3 objects as files using standard file system operations such as read and write on the local mount path.

> [!NOTE]
> A Lambda function can use either Amazon EFS or Amazon S3 Files, but not both. If your function is already configured with one file system type, you must remove it before configuring the other.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem-efs.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem-efs.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "File systems" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html (retrieved 2026-12-02): the source page has no code, and an Amazon EFS file system is reached over the local network of a VPC (the page itself refers to the VPC permissions of the VPC page); the borrowed AWS CLI command creates a function and attaches it to a VPC with `--vpc-config`.
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.
- Adapted from the official docs: the `create-function` example used `index.js` as the handler; corrected to `index.handler` (the handler is `<file>.<exported function>`).

## Related

- [configuring-event-functions](./README.md)
- [configuration-vpc](./configuration-vpc.md)
- [configuration-filesystem-s3files](./configuration-filesystem-s3files.md)
