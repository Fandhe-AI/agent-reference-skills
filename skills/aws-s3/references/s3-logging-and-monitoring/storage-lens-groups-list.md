---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-list.html
---

# Listing all Storage Lens groups

## Signature / Usage

The following examples demonstrate how to list all Amazon S3 Storage Lens groups in an AWS account and home Region. These examples show how list all Storage Lens groups by using the Amazon S3 console, AWS Command Line Interface (AWS CLI), and AWS SDK for Java.

### Using the S3 console

**To list all Storage Lens groups in an account and home Region**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Storage Lens groups**.

1. Under **Storage Lens groups**, the list of Storage Lens groups in your account is displayed.

### Using the AWS CLI

The following AWS CLI example lists all of the Storage Lens groups for your account. To use this example command, replace the `{{user input placeholders}}` with your own information.

```bash
aws s3control list-storage-lens-groups --account-id {{111122223333}} \
--region {{us-east-1}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-list.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-list.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.

## Related

- [README](./README.md)
- [Monitoring your storage activity and usage with Amazon S3 Storage Lens](./storage-lens.md)
- [How S3 Storage Lens groups work](./storage-lens-groups.md)
- [Creating a Storage Lens group](./storage-lens-groups-create.md)
- [Updating a Storage Lens group](./storage-lens-groups-update.md)
- [Managing AWS resource tags with Storage Lens groups](./storage-lens-groups-manage-tags.md)
