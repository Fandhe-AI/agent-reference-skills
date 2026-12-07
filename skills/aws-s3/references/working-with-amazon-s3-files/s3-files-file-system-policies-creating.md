---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-file-system-policies-creating.html
---

# Creating file system policies

## Signature / Usage

You can use file system policies to grant or deny permissions for NFS clients to perform operations such as mounting, writing, and root access on your file systems. A file system either has an empty (default) file system policy or exactly one explicit policy. You can update your file system policy at any time after file system creation using the AWS Management Console, AWS CLI, or AWS SDK.

You can update a file system policy by using the Amazon S3 console, the AWS CLI, programmatically with AWS SDKs, or the S3 Files API directly. These policy changes can take several minutes to take effect. S3 file system policies have a 20,000 character limit. For more information about using an S3 file system policy, supported actions, and supported condition keys, see [How S3 Files works with IAM](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-security-iam.html).

### Using the S3 console

This section explains how to use the Amazon S3 console to create a file system policy for S3 Files.

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar, verify you are in the AWS Region where your file system exists.

1. In the left navigation pane, choose **File systems**.

1. Choose your desired file system.

1. Select the **Permissions** tab and select **Edit**.

1. You can use the Policy editor to add your own file system policy.

1. After you complete editing the policy, choose **Save**.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-security-iam.html

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "AllowReadOnly",
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::111122223333:role/ReadOnly"
            },
            "Action": [
                "s3files:ClientMount"
            ],
            "Resource": "arn:aws:s3files:us-east-1:111122223333:file-system/fs-0123456789abcdef0"
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-file-system-policies-creating.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-file-system-policies-creating.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-security-iam.html (retrieved 2026-12-02): an example file system policy, the kind of policy this page creates.

## Related

- [working-with-amazon-s3-files](./README.md)
- [Creating mount targets](./s3-files-mount-targets-creating.md)
- [Managing mount targets](./s3-files-mount-targets-managing.md)
- [Deleting mount targets](./s3-files-mount-targets-deleting.md)
- [Deleting file system policies](./s3-files-file-system-policies-deleting.md)
- [Creating access points for an S3 file system](./s3-files-access-points-creating.md)
- [Deleting access points for an S3 file system](./s3-files-access-points-deleting.md)
