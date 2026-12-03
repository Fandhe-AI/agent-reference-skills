---
source: https://docs.aws.amazon.com/boto3/latest/guide/s3-example-creating-buckets.html
---

# Amazon S3 buckets

## Signature / Usage

An Amazon S3 bucket is a storage location to hold files. S3 files are referred
to as objects.

This section describes how to use the AWS SDK for Python to perform common
operations on S3 buckets.

### Create an Amazon S3 bucket

The name of an Amazon S3 bucket must be unique across all regions of the AWS
platform. The bucket can be located in a specific region to minimize latency
or to address regulatory requirements.

> [!NOTE]
> The ``LocationConstraint`` value is used to specify the region where a bucket
> will be created. S3 requires ``LocationConstraint`` to be specified when creating
> buckets using a client in regions other than ``us-east-1``. When no region is
> specified, ``us-east-1`` is used by default. The example below ensures the S3
> client is created in the same region as the bucket to avoid a
> ``IllegalLocationConstraintException`` error.

```python
import logging
import boto3
from botocore.exceptions import ClientError


def create_bucket(bucket_name, region='us-east-1'):
    """Create an S3 bucket in a specified region

    If a region is not specified, the bucket is created in the S3 default
    region (us-east-1).

    :param bucket_name: Bucket to create
    :param region: String region to create bucket in, e.g., 'us-west-2'
    :return: True if bucket created, else False
    """

    # Create bucket
    try:
        bucket_config = {}
        s3_client = boto3.client('s3', region_name=region)
        if region != 'us-east-1':
            bucket_config['CreateBucketConfiguration'] = {'LocationConstraint': region}

        s3_client.create_bucket(Bucket=bucket_name, **bucket_config)
    except ClientError as e:
        logging.error(e)
        return False
    return True
```

### List existing buckets

List all the existing buckets for the AWS account.

```python
# Retrieve the list of existing buckets
s3 = boto3.client('s3')
response = s3.list_buckets()

# Output the bucket names
print('Existing buckets:')
for bucket in response['Buckets']:
    print(f'  {bucket["Name"]}')
```

## Notes

- Source: https://docs.aws.amazon.com/boto3/latest/guide/s3-example-creating-buckets.html (reStructuredText source https://github.com/boto/boto3/blob/1.44.15/docs/source/guide/s3-example-creating-buckets.rst, tag 1.44.15; retrieved 2026-12-02)
- S3 here is Amazon S3; Cloudflare R2 is covered by cloudflare-storage, Google Cloud Storage by gcp-storage, Supabase Storage by supabase.

## Related

- [boto3-examples](./README.md)
- [s3-examples](./s3-examples.md)
- [s3-uploading-files](./s3-uploading-files.md)
