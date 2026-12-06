---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-HeadObjectExamples.html
---

# Retrieving object metadata from directory buckets

## Signature / Usage

The following AWS SDK and AWS CLI examples show how to use the `HeadObject` and `GetObjectAttributes` API operation to retrieve metadata from an object in an Amazon S3 directory bucket without returning the object itself.

### Using the AWS CLI

The following `head-object` example command shows how you can use the AWS CLI to retrieve metadata from an object. To run this command, replace the `{{user input placeholders}}` with your own information.

```bash
aws s3api head-object --bucket {{bucket-base-name}}--{{zone-id}}--x-s3 --key {{KEY_NAME}}
```

For more information, see [head-object](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/head-object.html) in the *AWS CLI Command Reference*.

The following `get-object-attributes` example command shows how you can use the AWS CLI to retrieve metadata from an object. To run this command, replace the `{{user input placeholders}}` with your own information.

```bash
aws s3api get-object-attributes --bucket {{bucket-base-name}}--{{zone-id}}--x-s3 --key {{KEY_NAME}} --object-attributes "StorageClass" "ETag" "ObjectSize"
```

For more information, see [get-object-attributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-object-attributes.html) in the *AWS CLI Command Reference*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-HeadObjectExamples.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-HeadObjectExamples.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).

## Related

- [working-with-directory-buckets](./README.md)
