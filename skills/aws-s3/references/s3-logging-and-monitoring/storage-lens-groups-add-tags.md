---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-add-tags.html
---

# Adding an AWS resource tag to a Storage Lens group

## Signature / Usage

The following examples demonstrate how to add AWS resource tags to an Amazon S3 Storage Lens group. You can add resource tags by using the Amazon S3 console, AWS Command Line Interface (AWS CLI), and AWS SDK for Java.

### Using the S3 console

**To add an AWS resource tag to a Storage Lens group**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Storage Lens groups**.

1. Under **Storage Lens groups**, choose the Storage Lens group that you want to update.

1. Under **AWS resource tags**, choose **Add tags**.

1. On the **Add tags** page, add the new key-value pair.

   > [!NOTE]
   > Adding a new tag with the same key as an existing tag overwrites the previous tag value.

1. (Optional) To add more than one new tag, choose **Add tag** again to continue adding new entries. You can add up to 50 AWS resource tags to your Storage Lens group.

1. (Optional) If you want to remove a newly added entry, choose **Remove** next to the tag that you want to remove.

1. Choose **Save changes**.

### Using the AWS CLI

The following example AWS CLI command adds two resource tags to an existing Storage Lens group named `{{marketing-department}}`. To use this example command, replace the `{{user input placeholders}}` with your own information.

```bash
aws s3control tag-resource --account-id {{111122223333}} \
--resource-arn arn:aws:s3:{{us-east-1}}:{{111122223333}}:storage-lens-group/{{marketing-department}} \
--region {{us-east-1}} --tags Key={{k1}},Value={{v1}} Key={{k2}},Value={{v2}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-add-tags.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-add-tags.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.

## Related

- [README](./README.md)
- [Monitoring your storage activity and usage with Amazon S3 Storage Lens](./storage-lens.md)
- [How S3 Storage Lens groups work](./storage-lens-groups.md)
- [Managing AWS resource tags with Storage Lens groups](./storage-lens-groups-manage-tags.md)
- [Creating a Storage Lens group](./storage-lens-groups-create.md)
- [Updating a Storage Lens group](./storage-lens-groups-update.md)
