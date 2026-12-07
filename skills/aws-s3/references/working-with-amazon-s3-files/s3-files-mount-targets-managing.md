---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-mount-targets-managing.html
---

# Managing mount targets

## Signature / Usage

You can add or remove security groups associated with a mount target. Security groups define inbound and outbound access. When you change security groups associated with a mount target, make sure that you authorize necessary inbound and outbound access. Doing so enables your compute resource to communicate with the file system. See [Security groups](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-prereq-policies.html#s3-files-prereq-security-groups) in the prerequisites to understand the security group configurations required to start using your file system.

### Using the S3 console

This section explains how to use the Amazon S3 console to add or remove security groups for a mount target in S3 Files.

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar, verify you are in the desired AWS Region where your mount target exists.

1. In the left navigation pane, choose **General purpose buckets**.

1. Choose a general purpose bucket your file system is attached to.

1. Select the **File systems** tab and select your desired file system.

1. Select the **Mount targets** tab and select the mount target that you want to edit.

1. Choose **Edit**. You will see details of your mount target.

1. Add or remove security groups from the security group drop down.

1. Choose **Save**.

### Using the AWS CLI

The following `update-mount-target` example command shows how you can use the AWS CLI to add or remove security groups for a mount target in S3 Files.

```bash
aws s3files update-mount-target --region {{aws-region}} --mount-target-id {{mount-target-id}} --security-groups {{security-group-ids-separated-by-space}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-mount-targets-managing.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-mount-targets-managing.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [working-with-amazon-s3-files](./README.md)
- [Creating file systems](./s3-files-file-systems-creating.md)
- [Deleting file systems](./s3-files-file-systems-deleting.md)
- [Creating mount targets](./s3-files-mount-targets-creating.md)
- [Deleting mount targets](./s3-files-mount-targets-deleting.md)
- [Creating file system policies](./s3-files-file-system-policies-creating.md)
- [Deleting file system policies](./s3-files-file-system-policies-deleting.md)
