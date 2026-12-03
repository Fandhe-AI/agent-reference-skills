---
source: https://docs.aws.amazon.com/boto3/latest/guide/s3-examples.html
---

# Amazon S3 examples

## Signature / Usage

Amazon Simple Storage Service (Amazon S3) is an object storage service that
offers scalability, data availability, security, and performance.

This section demonstrates how to use the AWS SDK for Python to access Amazon S3
services.

> [!NOTE]
> Boto3 clients and resources have an option to use a custom endpoint using the ``endpoint_url`` parameter as shown in the `Session Reference <https://docs.aws.amazon.com/boto3/latest/reference/core/session.html>`_ guide.
> This overrides the default endpoint the client or resource will use.
> Use caution when configuring this parameter as it can cause unintended behavior including S3 redirect issues.
> See `Service-specific endpoints <https://docs.aws.amazon.com/sdkref/latest/guide/feature-ss-endpoints.html>`_ page in the *AWS SDK reference guide* for more information.

Snippet taken from https://docs.aws.amazon.com/boto3/latest/guide/s3-example-privatelink.html

```python
import boto3

s3_client = boto3.client(
    service_name='s3',
    endpoint_url='https://bucket.vpce-abc123-abcdefgh.s3.us-east-1.vpce.amazonaws.com'
)
```

## Notes

- Source: https://docs.aws.amazon.com/boto3/latest/guide/s3-examples.html (reStructuredText source https://github.com/boto/boto3/blob/1.44.15/docs/source/guide/s3-examples.rst, tag 1.44.15; retrieved 2026-12-02)
- Snippet taken from https://docs.aws.amazon.com/boto3/latest/guide/s3-example-privatelink.html (retrieved 2026-12-02): creating an S3 client with a custom `endpoint_url`, the parameter the note on this page describes.
- S3 here is Amazon S3; Cloudflare R2 is covered by cloudflare-storage, Google Cloud Storage by gcp-storage, Supabase Storage by supabase.

<!-- markdownlint-disable-file MD037 -->

## Related

- [boto3-examples](./README.md)
- [s3-examples](./s3-examples.md)
- [s3-example-privatelink](./s3-example-privatelink.md)
- [session](../boto3-developer-guide/session.md)
