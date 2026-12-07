---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-access-points-deleting.html
---

# Deleting access points for an S3 file system

## Signature / Usage

When deleting an access point, make sure no applications are actively using the access point before deletion to avoid service disruption. Once deleted, the access point and its configuration are permanently removed.

### Using the S3 console

This section explains how to use the Amazon S3 console to delete an access point for S3 Files.

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar, verify you are in the AWS Region of the file system which has the access point that you want to delete.

1. In the left navigation pane, choose **General purpose buckets**.

1. Choose a general purpose bucket your file system is attached to.

1. Select the **File systems** tab and select the file system you wish to use.

1. Select the **Access points** tab and select the access point you wish to delete.

1. Choose **Delete**.

1. In the confirmation window, type **confirm** and choose **Delete**.

### Using the AWS CLI

The following `delete-access-point` example command shows how you can use the AWS CLI to delete an access point for S3 Files.

```bash
aws s3files delete-access-point --access-point-id {{access-point-id}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-access-points-deleting.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-access-points-deleting.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Caution: the delete command on this page removes the named access point; confirm the target ID before running it.

## Related

- [working-with-amazon-s3-files](./README.md)
- [Creating file system policies](./s3-files-file-system-policies-creating.md)
- [Deleting file system policies](./s3-files-file-system-policies-deleting.md)
- [Creating access points for an S3 file system](./s3-files-access-points-creating.md)
- [Tagging S3 Files resources](./s3-files-tagging.md)
- [Understanding how synchronization works](./s3-files-synchronization.md)
- [Customizing synchronization for S3 Files](./s3-files-synchronization-customizing.md)
