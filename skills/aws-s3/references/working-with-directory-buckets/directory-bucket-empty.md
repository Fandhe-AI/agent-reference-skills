---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-empty.html
---

# Emptying a directory bucket

## Signature / Usage

You can empty an Amazon S3 directory bucket by using the Amazon S3 console. For more information about directory buckets, see [Working with directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html).

Before you empty a directory bucket, note the following:
- When you empty a directory bucket, you delete all the objects, but you keep the directory bucket.
- After you empty a directory bucket, the empty action can't be undone.
- Objects that are added to the directory bucket while the empty bucket action is in progress might be deleted.

If you also want to delete the bucket, note the following:
- All objects in the directory bucket must be deleted before the bucket itself can be deleted.
- In-progress multipart uploads in the directory bucket must be aborted before the bucket itself can be deleted.

> [!NOTE]
> The `s3 rm` command through the AWS Command Line Interface (CLI), the `delete` operation through Mountpoint, and the **Empty** bucket option button through the AWS Management Console are unable to delete in-progress multipart uploads in a directory bucket. To delete these in-progress multipart uploads, use the `ListMultipartUploads` operation to list the in-progress multipart uploads in the bucket and use the `AbortMultipartUpload` operation to abort all the in-progress multipart uploads.

To delete a directory bucket, see [Deleting a directory bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-delete.html). To abort an in-progress multipart upload, see [Aborting a multipart upload](https://docs.aws.amazon.com/AmazonS3/latest/userguide/abort-mpu.html).

To empty a general purpose bucket, see [Emptying a general purpose bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/empty-bucket.html).

### Using the S3 console

**To empty a directory bucket**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Directory buckets**.

1. Choose the option button next to the name of the bucket that you want to empty, and then choose **Empty**.

1. On the **Empty bucket** page, confirm that you want to empty the bucket by entering **permanently delete** in the text field, and then choose **Empty**.

1. Monitor the progress of the bucket emptying process on the **Empty bucket: status** page.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-delete-object.html

```json
{
    "Objects": [
        {
            "Key": "0.txt"
        },
        {
            "Key": "1.txt"
        },
        {
            "Key": "2.txt"
        },
        {
            "Key": "3.txt"
        }
    ]
}
```

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-delete-object.html

```bash
aws s3api delete-objects --bucket {{bucket-base-name}}--{{zone-id}}--x-s3 --delete file://{{delete.json}} 
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-empty.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-empty.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-delete-object.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because it shows the `delete.json` file that lists the objects to delete.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-delete-object.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because it shows the AWS CLI command that deletes the listed objects from a directory bucket.
- Destructive: the borrowed `aws s3api delete-objects` command deletes the objects listed in `delete.json` from the target directory bucket; it is kept verbatim with its `--bucket` target.

## Related

- [Deleting a directory bucket](./directory-bucket-delete.md)
- [Step 6: Delete your S3 Express One Zone directory bucket](./s3-express-tutoiral-delete.md)
- [Differences for directory buckets](./s3-express-differences.md)
- [working-with-directory-buckets](./README.md)
