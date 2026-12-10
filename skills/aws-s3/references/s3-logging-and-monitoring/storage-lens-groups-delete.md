---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-delete.html
---

# Deleting a Storage Lens group

## Signature / Usage

The following examples demonstrate how to delete an Amazon S3 Storage Lens group by using the Amazon S3 console, AWS Command Line Interface (AWS CLI), and AWS SDK for Java.

### Using the S3 console

**To delete a Storage Lens group**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Storage Lens groups**.

1. Under **Storage Lens groups**, choose the option button next to the Storage Lens group that you want to delete.

1. Choose **Delete**. A **Delete Storage Lens group** dialog box displays.

1. Choose **Delete** again to permanently delete your Storage Lens group.

   > [!NOTE]
   > After you delete a Storage Lens group, it can't be restored.

### Using the AWS CLI

The following AWS CLI example deletes the Storage Lens group named `{{marketing-department}}`. To use this example command, replace the `{{user input placeholders}}` with your own information.

Adapted (not in the official docs): removed the trailing space after the line-continuation backslash.

```bash
aws s3control delete-storage-lens-group --account-id {{111122223333}} \
--region {{us-east-1}} --name {{marketing-department}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-delete.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-delete.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Adapted from the official docs: removed the trailing space after the line-continuation backslash in the `aws s3control` example; a backslash followed by a space does not continue the line in a shell.
- `delete-storage-lens-group` deletes the Storage Lens group, and the source states that a deleted group cannot be restored; keep the `--account-id`, `--region` and `--name` options when you adapt the command.
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.

## Related

- [README](./README.md)
- [Monitoring your storage activity and usage with Amazon S3 Storage Lens](./storage-lens.md)
- [How S3 Storage Lens groups work](./storage-lens-groups.md)
- [Creating a Storage Lens group](./storage-lens-groups-create.md)
- [Updating a Storage Lens group](./storage-lens-groups-update.md)
- [Managing AWS resource tags with Storage Lens groups](./storage-lens-groups-manage-tags.md)
