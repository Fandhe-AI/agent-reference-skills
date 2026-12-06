---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-tutorial-Upload.html
---

# Step 4: Manually upload objects to your S3 Express One Zone directory bucket

## Signature / Usage

You can also manually upload objects to your directory bucket.

**To manually upload objects**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar, choose the name of the currently displayed AWS Region. Next, choose the Region associated with the Availability Zone in which your directory bucket is located.

1. In the left navigation pane, choose **Directory buckets**.

1. Choose the name of the bucket that you want to upload your folders or files to.

> [!NOTE]
> If you chose the same directory bucket that you used in previous steps of this tutorial, your directory bucket will contain the objects that were uploaded from the Import tool. Notice that these objects are now stored in the S3 Express One Zone storage class.

1. In the **Objects** list, choose **Upload**.

1. On the **Upload** page, do one of the following:
   - Drag and drop files and folders to the dotted upload area.
   - Choose **Add files** or **Add folder**, choose the files or folders to upload, and then choose **Open** or **Upload**.

1. Under **Checksums**, choose the **Checksum function** that you want to use.

> [!NOTE]
> We recommend using CRC32 and CRC32C for the best performance with the S3 Express One Zone storage class. For more information, see [S3 additional checksum best practices](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-optimizing-performance.html#s3-express-optimizing-performance-checksums).

   (Optional) If you're uploading a single object that's less than 16 MB in size, you can also specify a pre-calculated checksum value. When you provide a pre-calculated value, Amazon S3 compares it with the value that it calculates by using the selected checksum function. If the values don't match, the upload won't start.

1. The options in the **Permissions** and **Properties** sections are automatically set to default settings and can't be modified. Block Public Access is automatically enabled, and S3 Versioning and S3 Object Lock can't be enabled for directory buckets.

   (Optional) If you want to add metadata in key-value pairs to your objects, expand the **Properties** section, and then in the **Metadata** section, choose **Add metadata**.

1. To upload the listed files and folders, choose **Upload**.

   Amazon S3 uploads your objects and folders. When the upload is finished, you see a success message on the **Upload: status** page.

    You have successfully created a directory bucket and uploaded objects to your bucket.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-upload.html

```bash
aws s3api put-object --bucket {{bucket-base-name}}--{{zone-id}}--x-s3 --key {{sampleinut/file001.bin}} --body {{bucket-seed/file001.bin}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-tutorial-Upload.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-tutorial-Upload.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-upload.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because it shows an AWS CLI command that uploads an object to a directory bucket.
<!-- markdownlint-disable MD037 -->
- Corrected from the official docs: the source says "**Permissions **"; written as "**Permissions**" so that the emphasis markers enclose the text (MD037).
<!-- markdownlint-enable MD037 -->

## Related

- [Tutorial: Getting started with S3 Express One Zone](./s3-express-getting-started.md)
- [Step 3: Importing data into a S3 Express One Zone directory bucket](./s3-express-tutorial-import.md)
- [Step 6: Delete your S3 Express One Zone directory bucket](./s3-express-tutoiral-delete.md)
- [working-with-directory-buckets](./README.md)
