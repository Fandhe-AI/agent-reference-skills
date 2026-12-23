---
source: https://docs.aws.amazon.com/boto3/latest/guide/examples.html
---

# Code Examples

## Signature / Usage

This section describes code examples that demonstrate how to use the AWS SDK
for Python (Boto3) to call various AWS services. The source files for the examples,
plus additional example programs, are available in the `AWS Code
Catalog <https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code>`_.

To propose a new code example for the AWS documentation team to consider producing, create a new request.
The team is looking to produce code examples that cover broader scenarios and use cases,
versus simple code snippets that cover only individual API calls. For instructions, see
the "Proposing new code examples" section in the
`Readme on GitHub <https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/README.md>`_.

Before running an example, your AWS credentials must be configured as
described in :doc:`quickstart`.

Snippet taken from https://docs.aws.amazon.com/boto3/latest/guide/s3-example-download-file.html

```python
import boto3

s3 = boto3.client('s3')
s3.download_file('amzn-s3-demo-bucket', 'OBJECT_NAME', 'FILE_NAME')
```

## Notes

- Source: https://docs.aws.amazon.com/boto3/latest/guide/examples.html (reStructuredText source https://github.com/boto/boto3/blob/1.45.7/docs/source/guide/examples.rst, tag 1.45.7; retrieved 2026-12-24)
- Snippet taken from https://docs.aws.amazon.com/boto3/latest/guide/s3-example-download-file.html (retrieved 2026-12-24): downloading an object from S3 is a minimal example of the kind of call the examples in this section make.

## Related

- [boto3-examples](./README.md)
- [quickstart](../boto3-developer-guide/quickstart.md)
- [dynamodb](./dynamodb.md)
- [iam-examples](./iam-examples.md)
- [s3-examples](./s3-examples.md)
