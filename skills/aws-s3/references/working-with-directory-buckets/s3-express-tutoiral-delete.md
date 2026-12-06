---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-tutoiral-Delete.html
---

# Step 6: Delete your S3 Express One Zone directory bucket

## Signature / Usage

After you empty your directory bucket and abort all in-progress multipart uploads, you can delete your bucket by using the Amazon S3 console.

**To delete a directory bucket**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar, choose the name of the currently displayed AWS Region. Next, choose the Region associated with the Availability Zone in which your directory bucket is located.

1. In the left navigation pane, choose **Directory buckets**.

1. In the **Directory buckets** list, choose the option button next to the bucket that you want to delete.

1. Choose **Delete**.

1. On the **Delete bucket** page, enter the name of the bucket in the text field to confirm the deletion of your bucket.

> [!IMPORTANT]
> Deleting a directory bucket can't be undone.

1. To delete your directory bucket, choose **Delete bucket**.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-delete.html

```bash
aws s3api delete-bucket --bucket {{bucket-base-name}}--{{zone-id}}--x-s3 --region {{us-west-2}}
```

### Step 5: Empty your S3 Express One Zone directory bucket

You can empty your Amazon S3 directory bucket by using the Amazon S3 console.

**To empty a directory bucket**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar, choose the name of the currently displayed AWS Region. Next, choose the Region associated with the Availability Zone in which your directory bucket is located.

1. In the left navigation pane, choose **Directory buckets**.

1. Choose the option button next to the name of the bucket that you want to empty, and then choose **Empty**.

1. On the **Empty bucket** page, confirm that you want to empty the bucket by entering **permanently delete** in the text field, and then choose **Empty**.

1. Monitor the progress of the bucket emptying process on the **Empty bucket: status** page.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-tutoiral-Delete.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-tutoiral-Delete.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-tutoiral-Empty.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-tutoiral-Empty.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Step 5: Empty your S3 Express One Zone directory bucket" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-delete.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because it shows the AWS CLI command that deletes a directory bucket.
- Destructive: the borrowed `aws s3api delete-bucket` command deletes the directory bucket named by `--bucket` and can't be undone; it is kept verbatim with its `--bucket` and `--region` targets. The console steps (Empty, then Delete) are the ones the tutorial uses.

## Related

- [Tutorial: Getting started with S3 Express One Zone](./s3-express-getting-started.md)
- [Step 4: Manually upload objects to your S3 Express One Zone directory bucket](./s3-express-tutorial-upload.md)
- [Deleting a directory bucket](./directory-bucket-delete.md)
- [Emptying a directory bucket](./directory-bucket-empty.md)
- [working-with-directory-buckets](./README.md)
