---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-ListExamples.html
---

# Listing directory buckets

## Signature / Usage

The following examples show how to list directory buckets by using the AWS Management Console, AWS SDKs, and AWS CLI.

### Using the S3 console

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar, choose the name of the currently displayed AWS Region. Next, choose the Region in which you want to view a list of your directory buckets.

1. In the left navigation pane, choose **Directory buckets**. A list of directory buckets appears. To view the objects in the bucket, bucket properties, bucket permissions, metrics, access points associated with the bucket, or to manage the bucket, choose the bucket name.

### Using the AWS SDKs

#### SDK for Python (Boto3)

**Example**
The following example lists directory buckets by using the AWS SDK for Python (Boto3).

Adapted (not in the official docs): the body of `list_directory_buckets` is indented (the source has no indentation, which is not valid Python) trailing whitespace is removed, and the call uses the `list_directory_buckets` paginator so that all pages (`ContinuationToken`) are read.

```python
import logging
import boto3
from botocore.exceptions import ClientError
                                       
def list_directory_buckets(s3_client):
    '''
    Prints a list of all directory buckets in a Region

    :param s3_client: boto3 S3 client
    :return: True if there are buckets in the Region, else False
    '''
    try:
        paginator = s3_client.get_paginator('list_directory_buckets')
        for page in paginator.paginate():
            for bucket in page['Buckets']:
                print (bucket['Name'])
    except ClientError as e:
        logging.error(e)
        return False
    return True


if __name__ == '__main__': 
    region = '{{us-east-1}}'
    s3_client = boto3.client('s3', region_name = region)
    list_directory_buckets(s3_client)
```

### Using the AWS CLI

The following `list-directory-buckets` example command shows how you can use the AWS CLI to list your directory buckets in the {{us-east-1}} region. To run this command, replace the `{{user input placeholders}}` with your own information.

```bash
aws s3api list-directory-buckets --region {{us-east-1}} 
```

For more information, see [list-directory-buckets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/list-directory-buckets.html) in the *AWS CLI Command Reference*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-ListExamples.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-ListExamples.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: .NET, Java, PHP, Ruby (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Adapted (not in the official docs): the Python example is indented so that it is valid Python; the source shows the function body without indentation.

## Related

- [Determining whether you can access a directory bucket](./directory-buckets-objects-headexamples.md)
- [Creating directory buckets in an Availability Zone](./directory-bucket-create.md)
- [Deleting a directory bucket](./directory-bucket-delete.md)
- [working-with-directory-buckets](./README.md)
