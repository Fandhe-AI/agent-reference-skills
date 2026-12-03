---
source: https://docs.aws.amazon.com/boto3/latest/guide/s3-example-static-web-host.html
---

# Using an Amazon S3 bucket as a static web host

## Signature / Usage

An S3 bucket can be configured to host a static website.

### Retrieve a website configuration

Retrieve a bucket's website configuration by calling the AWS SDK for Python
``get_bucket_website`` method.

```python
import boto3

# Retrieve the website configuration
s3 = boto3.client('s3')
result = s3.get_bucket_website(Bucket='amzn-s3-demo-website-bucket')
```

### Set a website configuration

A bucket's website configuration can be set by calling the
``put_bucket_website`` method.

```python
# Define the website configuration
website_configuration = {
    'ErrorDocument': {'Key': 'error.html'},
    'IndexDocument': {'Suffix': 'index.html'},
}

# Set the website configuration
s3 = boto3.client('s3')
s3.put_bucket_website(Bucket='amzn-s3-demo-website-bucket',
                      WebsiteConfiguration=website_configuration)
```

### Delete a website configuration

A bucket's website configuration can be deleted by calling the
``delete_bucket_website`` method.

```python
# Delete the website configuration
s3 = boto3.client('s3')
s3.delete_bucket_website(Bucket='amzn-s3-demo-website-bucket')
```

## Notes

- Source: https://docs.aws.amazon.com/boto3/latest/guide/s3-example-static-web-host.html (reStructuredText source https://github.com/boto/boto3/blob/1.44.15/docs/source/guide/s3-example-static-web-host.rst, tag 1.44.15; retrieved 2026-12-02)
- `delete_bucket_website` in the example removes the bucket's website configuration; run it only against a bucket you intend to change.

## Related

- [boto3-examples](./README.md)
- [s3-examples](./s3-examples.md)
