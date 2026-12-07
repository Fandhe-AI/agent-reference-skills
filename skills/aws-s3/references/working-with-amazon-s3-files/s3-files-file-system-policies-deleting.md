---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-file-system-policies-deleting.html
---

# Deleting file system policies

## Signature / Usage

You can delete a file system policy using the Amazon S3 console and the AWS CLI.

### Using the S3 console

This section explains how to use the Amazon S3 console to delete a file system policy for S3 Files.

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar, verify you are in the AWS Region where your file system exists.

1. In the left navigation pane, choose **File systems**.

1. Choose your file system.

1. Select the **Permissions** tab and select **Delete**.

1. In the confirmation window, type **confirm** and choose **Delete**.

### Using the AWS CLI

The following `delete-file-system-policy` example command shows how you can use the AWS CLI to delete a file system policy for S3 Files.

```bash
aws s3files delete-file-system-policy --file-system-id {{file-system-id}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-file-system-policies-deleting.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-file-system-policies-deleting.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Caution: the delete command on this page removes the file system policy of the named file system; confirm the target before running it.

## Related

- [working-with-amazon-s3-files](./README.md)
- [Managing mount targets](./s3-files-mount-targets-managing.md)
- [Deleting mount targets](./s3-files-mount-targets-deleting.md)
- [Creating file system policies](./s3-files-file-system-policies-creating.md)
- [Creating access points for an S3 file system](./s3-files-access-points-creating.md)
- [Deleting access points for an S3 file system](./s3-files-access-points-deleting.md)
- [Tagging S3 Files resources](./s3-files-tagging.md)
