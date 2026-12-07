---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-prereq-policies.html
---

# Prerequisites for S3 Files

## Signature / Usage

Before you begin using S3 Files, make sure that you have completed the following prerequisites.

### AWS account and compute setup

- You have an AWS account.
- You have a compute resource and an S3 general purpose bucket in your desired AWS Region where you want to create your file system. For more information, see [Creating a general purpose bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/create-bucket-overview.html).
- Your S3 bucket has versioning enabled. S3 Files requires S3 Versioning to synchronize changes between your file system and your S3 bucket. For more information, see [Enabling versioning on buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/manage-versioning-examples.html).
- Your S3 bucket must use one of the following encryption types: Server-side encryption with Amazon S3 managed keys (SSE-S3) or Server-side encryption with AWS Key Management Service (AWS KMS) keys (SSE-KMS).

### S3 Files client

To use S3 Files with Amazon EC2, you must install the client `amazon-efs-utils`, a shared open-source collection of tools for Amazon EFS and Amazon S3 Files. To work with S3 Files, you need `amazon-efs-utils` version 3.0.0 or above. The client includes a mount helper program that simplifies mounting S3 file systems and enables Amazon CloudWatch metrics for monitoring your file system's mount status.

#### Step 1: Install the client

- Access the terminal for your Amazon EC2 instance through Secure Shell (SSH), and log in with the appropriate user name. For more information, see [Connect to your EC2 instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/connect-to-linux-instance.html) in the *Amazon Elastic Compute Cloud User Guide*.
- For those using Amazon Linux, do the following to install efs-utils from Amazon's repositories:

  ```bash
  sudo yum -y install amazon-efs-utils
  ```
- If you use other supported Linux distributions, you can do the following:

  Adapted (not in the official docs): the official `curl ... | sudo sh` one-liner is split into download, inspect and run steps.

  ```bash
  curl -fsSL https://amazon-efs-utils.aws.com/efs-utils-installer.sh -o efs-utils-installer.sh
  less efs-utils-installer.sh
  sudo sh efs-utils-installer.sh --install
  ```
- For other Linux distributions, see [On other Linux distributions](https://github.com/aws/efs-utils/?tab=readme-ov-file#on-other-linux-distributions) in the amazon-efs-utils README on GitHub.

#### Step 2: Install botocore

The `amazon-efs-utils` client uses botocore to interact with other AWS services. For example, you need to install botocore to use Amazon CloudWatch to monitor your file system. For instructions on installing and upgrading botocore, see [Installing botocore](https://github.com/aws/efs-utils#install-botocore) in the amazon-efs-utils README on GitHub.

#### Enabling FIPS mode for S3 Files

If you need to comply with Federal Information Processing Standards (FIPS), then you must enable FIPS mode in the client. Enabling the FIPS mode involves modifying the `s3files-utils.conf` file on the operating system.

Follow these steps to enable FIPS mode in the client for S3 Files:

1. Using your text editor of choice, open the `/etc/amazon/efs/s3files-utils.conf` file.

1. Find the line containing the following text:

   ```
   fips_mode_enabled = false
   ```

1. Change the text to the following:

   ```
   fips_mode_enabled = true
   ```

1. Save your changes.

### IAM roles and policies

To use S3 Files, you must configure IAM roles and attached policies for two purposes:
- Accessing your bucket from the file system
- Attaching your file system to AWS compute resources

#### IAM role for accessing your bucket from the file system

When you create an S3 Files file system, you specify an IAM role that S3 Files assumes to read from and write to your S3 bucket. This role grants S3 Files permission to synchronize changes between your file system and your bucket, including Amazon EventBridge rules that trigger synchronization. You must also make sure that your S3 bucket policy does not deny access to your compute resources.

S3 Files requires S3 Versioning on your bucket. It uses version-specific API operations such as `s3:GetObjectVersion` and `s3:GetObjectVersionTagging` in addition to `s3:GetObject`. The following policy uses wildcards (for example, `s3:GetObject*` rather than `s3:GetObject`) to cover both versioned and non-versioned actions.

> [!NOTE]
> When you create a file system using the AWS Management Console, S3 Files automatically creates this IAM role with the required permissions.

This IAM role requires the following:
- An inline policy as follows:

  Adapted (not in the official docs): `events:ListRules` and `events:ListRuleNamesByTarget` do not support rule-level resources, so they are split into a separate statement with `Resource` `*`; `events:DescribeRule` and `events:ListTargetsByRule` keep the rule ARN.

  ```JSON
  {
      "Version": "2012-10-17",
      "Statement": [
          {
              "Sid": "S3BucketPermissions",
              "Effect": "Allow",
              "Action": [
                  "s3:ListBucket",
                  "s3:ListBucketVersions"
              ],
              "Resource": "arn:aws:s3:::{{bucket}}",
              "Condition": {
                  "StringEquals": {
                      "aws:ResourceAccount": "{{accountId}}"
                  }
              }
          },
          {
              "Sid": "S3ObjectPermissions",
              "Effect": "Allow",
              "Action": [
                  "s3:AbortMultipartUpload",
                  "s3:DeleteObject*",
                  "s3:GetObject*",
                  "s3:List*",
                  "s3:PutObject*"
              ],
              "Resource": "arn:aws:s3:::{{bucket}}/*",
              "Condition": {
                  "StringEquals": {
                      "aws:ResourceAccount": "{{accountId}}"
                  }
              }
          },
          {
              "Sid": "UseKmsKeyWithS3Files",
              "Effect": "Allow",
              "Action": [
                  "kms:GenerateDataKey",
                  "kms:Encrypt",
                  "kms:Decrypt",
                  "kms:ReEncryptFrom",
                  "kms:ReEncryptTo"
              ],
              "Condition": {
                  "StringLike": {
                      "kms:ViaService": "s3.{{region}}.amazonaws.com",
                      "kms:EncryptionContext:aws:s3:arn": [
                          "arn:aws:s3:::{{bucket}}",
                          "arn:aws:s3:::{{bucket}}/*"
                      ]
                  }
              },
              "Resource": "arn:aws:kms:{{region}}:{{accountId}}:*"
          },
          {
              "Sid": "EventBridgeManage",
              "Effect": "Allow",
              "Action": [
                  "events:DeleteRule",
                  "events:DisableRule",
                  "events:EnableRule",
                  "events:PutRule",
                  "events:PutTargets",
                  "events:RemoveTargets"
              ],
              "Condition": {
                  "StringEquals": {
                      "events:ManagedBy": "elasticfilesystem.amazonaws.com"
                  }
              },
              "Resource": [
                  "arn:aws:events:*:*:rule/DO-NOT-DELETE-S3-Files*"
              ]
          },
          {
              "Sid": "EventBridgeRead",
              "Effect": "Allow",
              "Action": [
                  "events:DescribeRule",
                  "events:ListTargetsByRule"
              ],
              "Resource": [
                  "arn:aws:events:*:*:rule/*"
              ]
          },
          {
              "Sid": "EventBridgeList",
              "Effect": "Allow",
              "Action": [
                  "events:ListRuleNamesByTarget",
                  "events:ListRules"
              ],
              "Resource": "*"
          }
      ]
  }
  ```

  Replace the placeholder values with your own values.

| # | Placeholder | Description | Example |
| --- | --- | --- | --- |
| 1 | {{bucket}} | The name of your S3 bucket | my-bucket |
| 2 | {{region}} | The AWS Region of your bucket | us-east-1 |
| 3 | {{accountId}} | Your AWS account ID | 123456789012 |

- A trust policy that allows S3 Files to assume the IAM role. Add the following trust policy to the IAM role to allow the S3 Files service to assume it. Replace {{accountId}} and {{region}} with your values.

  ```JSON
  {
      "Version": "2012-10-17",
      "Statement": [
          {
              "Sid": "AllowS3FilesAssumeRole",
              "Effect": "Allow",
              "Principal": {
                  "Service": "elasticfilesystem.amazonaws.com"
              },
              "Action": "sts:AssumeRole",
              "Condition": {
                  "StringEquals": {
                      "aws:SourceAccount": "{{accountId}}"
                  },
                  "ArnLike": {
                      "aws:SourceArn": "arn:aws:s3files:{{region}}:{{accountId}}:file-system/*"
                  }
              }
          }
      ]
  }
  ```

#### IAM role for attaching your file system to AWS compute resources

Your compute resources on which you mount an S3 file system must have an IAM role attached (for example, an EC2 instance profile) with policies that allow your compute resource to interact with your S3 file system and your source S3 bucket. You must also make sure that the bucket policies of your source bucket don't deny access from your compute resource.

Add the following two policies to the IAM role attached to your compute resource:
- **Permissions for the compute resource to connect to and interact with S3 file systems**

  The IAM role must include permissions for the mount helper to connect to and interact with S3 file systems. You can attach an AWS managed policy such as `AmazonS3FilesClientFullAccess` managed policy if you want to grant the compute resource full read and write access to your S3 file system or the `AmazonS3FilesClientReadOnlyAccess` for read-only access. You can also attach the `AmazonElasticFileSystemsUtils` managed policy if you want to enable Amazon CloudWatch monitoring. For more information and a complete list of available managed policies for S3 Files, see [AWS managed policies for Amazon S3 Files](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-security-iam-awsmanpol.html). You can also provide these permissions by adding individual IAM permissions such as `s3files:ClientMount` or `s3files:ClientWrite` (not required for read-only connections) to the IAM role of your compute resource.
- **An inline policy that grants the compute resource read access to S3 objects**

  Add the following inline policy to the IAM role. This policy lets the compute resource read objects directly from the linked S3 bucket in the same account. This improves read performance for large I/O operations. Replace {{bucket}} with your S3 bucket name. To scope access to a prefix, keep the bucket ARN in the `s3:ListBucket` statement and instead append the prefix only to the object `Resource` (for example, `arn:aws:s3:::{{bucket}}/{{prefix}}/*`), and add an `s3:prefix` condition to the `s3:ListBucket` statement.

  ```JSON
  {
      "Version": "2012-10-17",
      "Statement": [
          {
              "Sid": "S3ObjectReadAccess",
              "Effect": "Allow",
              "Action": [
                  "s3:GetObject",
                  "s3:GetObjectVersion"
              ],
              "Resource": "arn:aws:s3:::{{bucket}}/*"
          },
          {
              "Sid": "S3BucketListAccess",
              "Effect": "Allow",
              "Action": "s3:ListBucket",
              "Resource": "arn:aws:s3:::{{bucket}}"
          }
      ]
  }
  ```
**POSIX permissions don't apply to direct S3 access**
This policy grants direct `s3:GetObject` access to the bucket. Reads made directly against Amazon S3 are governed by IAM and bucket policies, not by POSIX permissions. For more information, see [POSIX permissions and direct S3 access](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-posix-permissions.html#s3-files-posix-permissions-direct-s3-access).

### Security groups

Once your file system and mount targets are created, you must configure the right security groups to start using your file system. Security groups on both the compute resource and the mount target must allow the required traffic as shown in the table below:

| Security group | Rule type | Protocol | Port | Source/destination |
| --- | --- | --- | --- | --- |
| EC2 Instance | Outbound | TCP | 2049 | Mount target security group |
| Mount Target | Inbound | TCP | 2049 | EC2 instance security group |

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-prereq-policies.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-prereq-policies.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source tells you to replace `{{bucket}}` with a bucket name and a prefix, which would turn the `s3:ListBucket` `Resource` into an object ARN; `s3:ListBucket` is a bucket-level action and needs the bucket ARN, with the prefix expressed through the `s3:prefix` condition key and the object `Resource` (S3 policy resource and condition key semantics).
- Added (not in the official docs): if the source bucket uses SSE-KMS, direct S3 reads by the compute resource are decrypted by AWS KMS under the compute role's own credentials, so that role also needs `kms:Decrypt` on the bucket's KMS key and the key policy (or a grant) must allow that role; the `kms:Decrypt` in the file-system access role above is not inherited by the compute role (standard S3 SSE-KMS behavior; see [s3-files-encryption](./s3-files-encryption.md) for the key-policy permissions S3 Files documents). Without this, direct reads of SSE-KMS objects fail while reads through the file system still work.
- Adapted (not in the official docs): the official `curl ... | sudo sh` one-liner is split into download, inspect and run steps.
- Adapted (not in the official docs): `events:ListRules` and `events:ListRuleNamesByTarget` are moved to their own statement with `"Resource": "*"`, because rule ARNs in `Resource` do not grant these list actions (they would fail with AccessDenied); the source lists them with the rule ARN.

## Related

- [working-with-amazon-s3-files](./README.md)
- [Tutorial: Getting started with S3 Files](./s3-files-getting-started.md)
- [Mounting S3 file systems on Amazon EC2](./s3-files-mounting.md)
- [Mounting S3 file systems on AWS Lambda functions](./s3-files-mounting-lambda.md)
