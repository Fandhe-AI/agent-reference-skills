---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-list-tags.html
---

# Listing Storage Lens group tags

## Signature / Usage

The following examples demonstrate how to list the AWS resource tags associated with a Storage Lens group. You can list tags by using the Amazon S3 console, AWS Command Line Interface (AWS CLI), and AWS SDK for Java.

### Using the S3 console

**To review the list of tags and tag values for a Storage Lens group**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Storage Lens groups**.

1. Under **Storage Lens groups**, choose the Storage Lens group that you're interested in.

1. Scroll down to the **AWS resource tags** section. All of the user-defined AWS resource tags that are added to your Storage Lens group are listed along with their tag values.

### Using the AWS CLI

The following AWS CLI example command lists all the Storage Lens group tag values for the Storage Lens group named `{{marketing-department}}`. To use this example command, replace the `{{user input placeholders}}` with your own information.

```bash
aws s3control list-tags-for-resource --account-id {{111122223333}} \
--resource-arn arn:aws:s3:{{us-east-1}}:{{111122223333}}:storage-lens-group/{{marketing-department}} \
--region {{us-east-1}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-list-tags.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-list-tags.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.

## Related

- [README](./README.md)
- [Monitoring your storage activity and usage with Amazon S3 Storage Lens](./storage-lens.md)
- [How S3 Storage Lens groups work](./storage-lens-groups.md)
- [Managing AWS resource tags with Storage Lens groups](./storage-lens-groups-manage-tags.md)
- [Creating a Storage Lens group](./storage-lens-groups-create.md)
- [Updating a Storage Lens group](./storage-lens-groups-update.md)
