---
source: https://docs.aws.amazon.com/boto3/latest/guide/s3-example-bucket-policies.html
---

# Bucket policies

## Signature / Usage

An S3 bucket can have an optional policy that grants access permissions to
other AWS accounts or AWS Identity and Access Management (IAM) users. Bucket
policies are defined using the same JSON format as a resource-based IAM policy.

### Retrieve a bucket policy

Retrieve a bucket's policy by calling the AWS SDK for Python
``get_bucket_policy`` method. The method accepts a parameter that specifies
the bucket name.

```python
import boto3

# Retrieve the policy of the specified bucket
s3 = boto3.client('s3')
result = s3.get_bucket_policy(Bucket='amzn-s3-demo-bucket')
print(result['Policy'])
```

### Set a bucket policy

A bucket's policy can be set by calling the ``put_bucket_policy`` method.

The policy is defined in the same JSON format as an IAM policy. The policy
defined in the example below enables any user to retrieve any object
stored in the bucket identified by the ``bucket_name`` variable.

```python
import json

# Create a bucket policy
bucket_name = 'amzn-s3-demo-bucket'
bucket_policy = {
    'Version': '2012-10-17',
    'Statement': [{
        'Sid': 'AddPerm',
        'Effect': 'Allow',
        'Principal': '*',
        'Action': ['s3:GetObject'],
        'Resource': f'arn:aws:s3:::{bucket_name}/*'
    }]
}

# Convert the policy from JSON dict to string
bucket_policy = json.dumps(bucket_policy)

# Set the new policy
s3 = boto3.client('s3')
s3.put_bucket_policy(Bucket=bucket_name, Policy=bucket_policy)
```

### Delete a bucket policy

A bucket's policy can be deleted by calling the ``delete_bucket_policy`` method.

```python
# Delete a bucket's policy
s3 = boto3.client('s3')
s3.delete_bucket_policy(Bucket='BUCKET_NAME')
```

## Notes

- Source: https://docs.aws.amazon.com/boto3/latest/guide/s3-example-bucket-policies.html (reStructuredText source https://github.com/boto/boto3/blob/1.44.15/docs/source/guide/s3-example-bucket-policies.rst, tag 1.44.15; retrieved 2026-12-02)
- The example policy allows `s3:GetObject` to `Principal: '*'`, which makes the objects publicly readable on purpose; restrict the principal and resource in real use.
- `delete_bucket_policy` in the example removes the bucket policy; run it only against a bucket you intend to change.

## Related

- [boto3-examples](./README.md)
- [s3-examples](./s3-examples.md)
- [s3-example-configuring-buckets](./s3-example-configuring-buckets.md)
