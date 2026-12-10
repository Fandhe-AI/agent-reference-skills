---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-update.html
---

# Updating a Storage Lens group

## Signature / Usage

The following examples demonstrate how to update an Amazon S3 Storage Lens group. You can update a Storage Lens group by using the Amazon S3 console, AWS Command Line Interface (AWS CLI), and AWS SDK for Java.

### Using the S3 console

**To update a Storage Lens group**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Storage Lens groups**.

1. Under **Storage Lens groups**, choose the Storage Lens group that you want to update.

1. Under **Scope**, choose **Edit**.

1. On the **Scope** page, select the filter that you want to apply to your Storage Lens group. To apply multiple filters, select your filters, and choose the **AND** or **OR** logical operator.
   - For the **Prefixes** filter, select **Prefixes**, and enter a prefix string. To add multiple prefixes, choose **Add prefix**. To remove a prefix, choose **Remove** next to the prefix that you want to remove.
   - For the **Object tags** filter, enter the key-value pair for your object. Then, choose **Add tag**. To remove a tag, choose **Remove** next to the tag that you want to remove.
   - For the **Suffixes** filter, select **Suffixes**, and enter a suffix string. To add multiple suffixes, choose **Add suffix**. To remove a suffix, choose **Remove** next to the suffix that you want to remove.
   - For the **Age** filter, specify the object age range in days. Choose **Specify minimum object age**, and enter the minimum object age. For **Specify maximum object age**, enter the maximum object age.
   - For the **Size** filter, specify the object size range and unit of measurement. Choose **Specify minimum object size**, and enter the minimum object size. For **Specify maximum object size**, enter the maximum object size.

1. Choose **Save changes**. The details page for the Storage Lens group appears.

1. (Optional) If you want to add a new AWS resource tag, scroll to the **AWS resource tags** section, then choose **Add tags**. The **Add tags** page appears.

   Add the new key-value pair, then choose **Save changes**. The details page for the Storage Lens group appears.

1. (Optional) If you want to remove an existing AWS resource tag, scroll to the **AWS resource tags** section, and select the resource tag. Then, choose **Delete**. The **Delete AWS tags** dialog box appears.

   Choose **Delete** again to permanently delete the AWS resource tag.
   > [!NOTE]
   > After you permanently delete an AWS resource tag, it can’t be restored.

### Using the AWS CLI

The following AWS CLI example command returns the configuration details for a Storage Lens group named `{{marketing-department}}`. To use this example command, replace the `{{user input placeholders}}` with your own information.

Adapted (not in the official docs): removed the trailing spaces after the line-continuation backslashes.

```bash
aws s3control get-storage-lens-group --account-id {{111122223333}} \
--region {{us-east-1}} --name {{marketing-department}}
```

The following AWS CLI example updates a Storage Lens group. To use this example command, replace the `{{user input placeholders}}` with your own information.

Adapted (not in the official docs): removed the trailing spaces after the line-continuation backslashes, and added the required `--name` option.

```bash
aws s3control update-storage-lens-group --account-id {{111122223333}} \
--region {{us-east-1}} --name {{marketing-department}} \
--storage-lens-group=file://./{{marketing-department}}.json
```

For example JSON configurations, see [Storage Lens groups configuration](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups.html#storage-lens-groups-configuration).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-update.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-update.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Adapted from the official docs: removed the trailing spaces after the line-continuation backslashes in the `aws s3control` examples; a backslash followed by a space does not continue the line in a shell.
- Corrected from the official docs: the `update-storage-lens-group` example in the source omits `--name`, which the AWS CLI reference lists as a required option; it is added to the command.
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.

## Related

- [README](./README.md)
- [Monitoring your storage activity and usage with Amazon S3 Storage Lens](./storage-lens.md)
- [How S3 Storage Lens groups work](./storage-lens-groups.md)
- [Creating a Storage Lens group](./storage-lens-groups-create.md)
- [Attaching or removing S3 Storage Lens groups to or from your dashboard](./storage-lens-groups-dashboard-console.md)
- [Managing AWS resource tags with Storage Lens groups](./storage-lens-groups-manage-tags.md)
