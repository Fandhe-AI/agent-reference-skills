---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-delete.html
---

# Deleting a directory bucket

## Signature / Usage

You can delete only empty Amazon S3 directory buckets. Before you delete your directory bucket, you must delete all objects in the bucket and abort all in-progress multipart uploads.

If the directory bucket is attached to an access point, you must delete the access point first. For more information, see [Delete your access point for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-delete.html).

To empty a directory bucket, see [Emptying a directory bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-empty.html). To abort an in-progress multipart upload, see [Aborting a multipart upload](https://docs.aws.amazon.com/AmazonS3/latest/userguide/abort-mpu.html).

To delete a general purpose bucket, see [Deleting a general purpose bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-bucket.html).

### Using the S3 console

After you empty your directory bucket and abort all in-progress multipart uploads, you can delete your bucket.

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Directory buckets**.

1. In the **Directory buckets** list, choose the option button next to the bucket that you want to delete.

1. Choose **Delete**.

1. On the **Delete bucket** page, enter the name of the bucket in the text field to confirm the deletion of your bucket.

> [!IMPORTANT]
> Deleting a directory bucket can't be undone.

1. To delete your directory bucket, choose **Delete bucket**.

### Using the AWS SDKs

The following examples delete a directory bucket by using the AWS SDK for Java 2.x and AWS SDK for Python (Boto3).

#### SDK for Python (Boto3)

**Example**

Adapted (not in the official docs): the call `delete_bucket(s3_client, bucket_name)` is added under `if __name__ == '__main__':` (the source defines the function but never calls it).

```python
import logging
import boto3
from botocore.exceptions import ClientError

def delete_bucket(s3_client, bucket_name):
    '''
    Delete a directory bucket in a specified Region

    :param s3_client: boto3 S3 client
    :param bucket_name: Bucket to delete; for example, '{{doc-example-bucket}}--{{usw2-az1}}--x-s3'
    :return: True if bucket is deleted, else False
    '''

    try:
        s3_client.delete_bucket(Bucket = bucket_name)
    except ClientError as e:
        logging.error(e)
        return False
    return True

if __name__ == '__main__':
    bucket_name = '{{BUCKET_NAME}}'
    region = '{{us-west-2}}'
    s3_client = boto3.client('s3', region_name = region)
    delete_bucket(s3_client, bucket_name)
```

### Using the AWS CLI

This example shows how to delete a directory bucket by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

```bash
aws s3api delete-bucket --bucket {{bucket-base-name}}--{{zone-id}}--x-s3 --region {{us-west-2}}
```

For more information, see [delete-bucket](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/delete-bucket.html                 ) in the AWS Command Line Interface.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-delete.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-delete.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Destructive: deleting a directory bucket can't be undone (the source's Important note). `aws s3api delete-bucket` is kept verbatim with its `--bucket` and `--region` targets.
- Adapted (not in the official docs): the Python example calls `delete_bucket(s3_client, bucket_name)`; this deletes the directory bucket named by `bucket_name` (replace `{{BUCKET_NAME}}` first and confirm the target).

## Related

- [Emptying a directory bucket](./directory-bucket-empty.md)
- [Step 6: Delete your S3 Express One Zone directory bucket](./s3-express-tutoiral-delete.md)
- [Managing directory bucket policies](./directory-bucket-bucket-policy.md)
- [working-with-directory-buckets](./README.md)
