---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-file-systems-deleting.html
---

# Deleting file systems

## Signature / Usage

When you delete a file system, the file system, its data, and its configuration are permanently removed. Make sure no applications are actively using the file system before deletion to avoid service disruption. Before deletion, you must delete all mount targets and access points associated with the file system first. For more information, see [Deleting mount targets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-mount-targets-deleting.html) and [Deleting access points for an S3 file system](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-access-points-deleting.html).

When you delete a file system, S3 Files checks whether all changes in your file system have been synchronized with your linked S3 bucket. If there are changes that have not yet been synchronized, S3 Files returns an error and the deletion does not proceed. This ensures that all your data is safely stored in your S3 bucket before the file system is deleted. If you want to proceed with deletion and accept that any unsynchronized changes will be lost, you can retry the delete request with the 'force delete' option. In the AWS CLI, add the `--force-delete` flag to your delete API call. On the AWS Console, choose **Force** button in the error message that appears when you delete a file system while unsynced changes are present.

### Using the S3 console

This section explains how to use the Amazon S3 console to delete a file system for S3 Files.
- Open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).
- In the navigation bar, verify you are in the AWS Region of the file system that you want to delete.
- In the left navigation pane, choose **General purpose buckets**.
- Choose a general purpose bucket your file system is attached to.
- Select the **File systems** tab and select the file system you wish to delete.
- Choose **Delete**.
- In the confirmation window, type `confirm`.

### Using the AWS CLI

The following `delete-file-system` example command shows how you can use the AWS CLI to delete a file system for S3 Files.

```bash
aws s3files delete-file-system --file-system-id {{file-system-id}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-file-systems-deleting.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-file-systems-deleting.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source says "--ForceDelete"; the AWS CLI 2.43.4 Command Reference for `aws s3files delete-file-system` (https://docs.aws.amazon.com/cli/latest/reference/s3files/delete-file-system.html, retrieved 2026-12-08) shows the option as `--force-delete`.
- Caution: `aws s3files delete-file-system` permanently removes the file system, its data and its configuration; confirm the target file system ID before running it. Adding the force option accepts that unsynchronized changes are lost.

## Related

- [working-with-amazon-s3-files](./README.md)
- [Tutorial: Mount an S3 file system across accounts](./s3-files-cross-account.md)
- [Creating and managing S3 Files resources](./s3-files-resources.md)
- [Creating file systems](./s3-files-file-systems-creating.md)
- [Creating mount targets](./s3-files-mount-targets-creating.md)
- [Managing mount targets](./s3-files-mount-targets-managing.md)
- [Deleting mount targets](./s3-files-mount-targets-deleting.md)
