---
source: https://docs.aws.amazon.com/boto3/latest/guide/s3-example-privatelink.html
---

# AWS PrivateLink for Amazon S3

## Signature / Usage

This section demonstrates how to configure an S3 client to use an interface
VPC endpoint.

### Configuring the client endpoint URL

When configuring an S3 client to use an interface VPC endpoint it's important
to note that only the resource type specified in the endpoint can be addressed
using that client. An exception is Amazon S3 buckets, which can be addressed
using `using an access point alias
<https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-naming.html#access-points-alias>`_
on the bucket endpoint as the bucket name.

The following example configures an S3 client to access S3 buckets via an
interface VPC endpoint. This client cannot be used to address S3 access points
unless you `use an access point alias
<https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-naming.html#access-points-alias>`_.

```python
import boto3

s3_client = boto3.client(
    service_name='s3',
    endpoint_url='https://bucket.vpce-abc123-abcdefgh.s3.us-east-1.vpce.amazonaws.com'
)
```

The following example configures an S3 client to access S3 access points via an
interface VPC endpoint. This client cannot be used to address S3 buckets.

```python
import boto3

s3_client = boto3.client(
    service_name='s3',
    endpoint_url='https://accesspoint.vpce-abc123-abcdefgh.s3.us-east-1.vpce.amazonaws.com'
)
```

The following example configures an S3 Control client to use an interface VPC
endpoint.

```python
import boto3

control_client = boto3.client(
    service_name='s3control',
    endpoint_url='https://control.vpce-abc123-abcdefgh.s3.us-east-1.vpce.amazonaws.com'
)
```

The following example accesses an object in an Amazon S3 bucket using an access point alias.

```python
import boto3

s3_client = boto3.client(
    service_name='s3',
    endpoint_url = 'https://bucket.vpce-abc123-abcdefgh.s3.us-east-1.vpce.amazonaws.com'
)
s3_client.get_object(Bucket='some-bucket-alias-s3alias', Key='file.txt')
```

### Multi-Region Access Points

Amazon S3 Multi-Region Access Points (MRAPs) provide global endpoints that
applications can use to fulfill requests from Amazon S3 buckets located in
multiple AWS Regions. You can use them to build multi-Region applications
with the same architecture used by single-Region applications, then run those
applications anywhere in the world.

To learn more about using Multi-Region Access Points in your Boto3
application, see `Using Multi-Region Access Points with supported API
operations <https://docs.aws.amazon.com/AmazonS3/latest/userguide/MrapOperations.html>`_,
which offers a thorough explanation as well as examples for the CLI and for
the SDK for Python.

## Notes

- Source: https://docs.aws.amazon.com/boto3/latest/guide/s3-example-privatelink.html (reStructuredText source https://github.com/boto/boto3/blob/1.44.15/docs/source/guide/s3-example-privatelink.rst, tag 1.44.15; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/boto3/latest/guide/s3-example-mrap.html (reStructuredText source https://github.com/boto/boto3/blob/1.44.15/docs/source/guide/s3-example-mrap.rst, tag 1.44.15; retrieved 2026-12-02): merged as "Multi-Region Access Points" (decision 2026-12-02).

## Related

- [boto3-examples](./README.md)
- [s3-examples](./s3-examples.md)
