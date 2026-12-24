---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-bucket-key-object.html
---

# Configuring an S3 Bucket Key at the object level

## Signature / Usage

When you perform a PUT or COPY operation using the REST API, AWS SDKs, or AWS CLI, you can enable or disable an S3 Bucket Key at the object level by adding the `x-amz-server-side-encryption-bucket-key-enabled` request header with a `true` or `false` value. S3 Bucket Keys reduce the cost of server-side encryption using AWS Key Management Service (AWS KMS) (SSE-KMS) by decreasing request traffic from Amazon S3 to AWS KMS. For more information, see [Reducing the cost of SSE-KMS with Amazon S3 Bucket Keys](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-key.html).

When you configure an S3 Bucket Key for an object using a PUT or COPY operation, Amazon S3 only updates the settings for that object. The S3 Bucket Key settings for the destination bucket do not change. If you submit a PUT or COPY request for a KMS-encrypted object into a bucket with S3 Bucket Keys enabled, your object level operation will automatically use S3 Bucket Keys unless you disable the keys in the request header. If you don't specify an S3 Bucket Key for your object, Amazon S3 applies the S3 Bucket Key settings for the destination bucket to the object.

**Prerequisite:**  
Before you configure your object to use an S3 Bucket Key, review  [Changes to note before enabling an S3 Bucket Key](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-key.html#bucket-key-changes).

### Amazon S3 Batch Operations

To encrypt your existing Amazon S3 objects, you can use Amazon S3 Batch Operations. You provide S3 Batch Operations with a list of objects to operate on, and Batch Operations calls the respective API to perform the specified operation.

You can use the [S3 Batch Operations Copy operation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-copy-object.html) to copy existing unencrypted objects and write them back to the same bucket as encrypted objects. A single Batch Operations job can perform the specified operation on billions of objects. For more information, see [Performing object operations in bulk with Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html) and [Encrypting objects with Amazon S3 Batch Operations](https://aws.amazon.com/blogs/storage/encrypting-objects-with-amazon-s3-batch-operations/).

### Using the REST API

When you use SSE-KMS, you can enable an S3 Bucket Key for an object by using the following API operations:
- [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html) – When you upload an object, you can specify the `x-amz-server-side-encryption-bucket-key-enabled` request header to enable or disable an S3 Bucket Key at the object level.
- `CopyObject` – When both the source and destination are general purpose buckets, you can use the `x-amz-server-side-encryption-bucket-key-enabled` request header to override the destination bucket setting for a new SSE-KMS copy. Set the header to `true` to enable an S3 Bucket Key or `false` to disable it.

  For objects larger than 5 GB, use [multipart copy](https://docs.aws.amazon.com/AmazonS3/latest/userguide/CopyingObjectsMPUapi.html) and set the request header when you initiate the multipart upload.

  For more information, see the [Bucket Key request header](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CopyObject.html#AmazonS3-CopyObject-request-header-BucketKeyEnabled) in the *Amazon S3 API Reference*.
- [POST Object](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTObjectPOST.html) – When you use a `POST` operation to upload an object and configure SSE-KMS, you can use the `x-amz-server-side-encryption-bucket-key-enabled` form field to enable or disable an S3 Bucket Key for your object.
- [CreateMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateMultipartUpload.html) – When you upload large objects by using the `CreateMultipartUpload` API operation and configure SSE-KMS, you can use the `x-amz-server-side-encryption-bucket-key-enabled` request header to enable or disable an S3 Bucket Key for your object.

To enable an S3 Bucket Key at the object level, include the `x-amz-server-side-encryption-bucket-key-enabled` request header. For more information about SSE-KMS and the REST API, see [Using the REST API](https://docs.aws.amazon.com/AmazonS3/latest/userguide/specifying-kms-encryption.html#KMSUsingRESTAPI).

### Using the AWS CLI (PutObject)

You can use the following AWS CLI example to configure an S3 Bucket Key at the object level as part of a `PutObject` request.

```bash
aws s3api put-object --bucket {{amzn-s3-demo-bucket}} --key {{object key name}} --server-side-encryption aws:kms --bucket-key-enabled --body {{filepath}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-bucket-key-object.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-bucket-key-object.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).

## Related

- [security](./README.md)
- [Reducing the cost of SSE-KMS with Amazon S3 Bucket Keys](./bucket-key.md)
- [Configuring your bucket to use an S3 Bucket Key with SSE-KMS for new objects](./configuring-bucket-key.md)
- [Viewing the settings for an S3 Bucket Key](./viewing-bucket-key-settings.md)
- [Using dual-layer server-side encryption with AWS KMS keys (DSSE-KMS)](./usingdssencryption.md)
