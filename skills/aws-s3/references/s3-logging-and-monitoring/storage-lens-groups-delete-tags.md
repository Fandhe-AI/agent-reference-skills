---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-delete-tags.html
---

# Deleting an AWS resource tag from a Storage Lens group

## Signature / Usage

The following examples demonstrate how to delete an AWS resource tag from a Storage Lens group. You can delete tags by using the Amazon S3 console, AWS Command Line Interface (AWS CLI), and AWS SDK for Java.

### Using the S3 console

**To delete an AWS resource tag from a Storage Lens group**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Storage Lens groups**.

1. Under **Storage Lens groups**, choose the Storage Lens group that you want to update.

1. Under **AWS resource tags**, select the key-value pair that you want to delete.

1. Choose **Delete**. The **Delete AWS resource tags** dialog box appears.

   > [!NOTE]
   > If tags are used to control access, proceeding with this action can affect related resources. After you permanently delete a tag, it can't be restored.

1. Choose **Delete** to permanently delete the key-value pair.

### Using the AWS CLI

The following AWS CLI command deletes two AWS resource tags from an existing Storage Lens group: To use this example command, replace the `{{user input placeholders}}` with your own information.

```bash
aws s3control untag-resource --account-id {{111122223333}} \
--resource-arn arn:aws:s3:{{us-east-1}}:{{111122223333}}:storage-lens-group/{{Marketing-Department}} \
--region {{us-east-1}} --tag-keys {{k1}} {{k2}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-delete-tags.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-delete-tags.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.

## Related

- [README](./README.md)
- [Monitoring your storage activity and usage with Amazon S3 Storage Lens](./storage-lens.md)
- [How S3 Storage Lens groups work](./storage-lens-groups.md)
- [Managing AWS resource tags with Storage Lens groups](./storage-lens-groups-manage-tags.md)
- [Creating a Storage Lens group](./storage-lens-groups-create.md)
- [Updating a Storage Lens group](./storage-lens-groups-update.md)
