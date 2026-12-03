---
source: https://docs.aws.amazon.com/boto3/latest/guide/s3-example-access-permissions.html
---

# Access permissions

## Signature / Usage

This section demonstrates how to manage the access permissions for an S3
bucket or object by using an access control list (ACL).

### Get a bucket access control list

The example retrieves the current access control list of an S3 bucket.

```python
import boto3

# Retrieve a bucket's ACL
s3 = boto3.client('s3')
result = s3.get_bucket_acl(Bucket='amzn-s3-demo-bucket')
print(result)
```

## Notes

- Source: https://docs.aws.amazon.com/boto3/latest/guide/s3-example-access-permissions.html (reStructuredText source https://github.com/boto/boto3/blob/1.44.15/docs/source/guide/s3-example-access-permissions.rst, tag 1.44.15; retrieved 2026-12-02)

## Related

- [boto3-examples](./README.md)
- [s3-examples](./s3-examples.md)
- [s3-example-creating-buckets](./s3-example-creating-buckets.md)
