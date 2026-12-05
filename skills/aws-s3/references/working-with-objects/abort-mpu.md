---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/abort-mpu.html
---

# Aborting a multipart upload

## Signature / Usage

After you initiate a multipart upload, you begin uploading parts. Amazon S3 stores these parts, and only creates the object after you upload all parts and send a request to complete the multipart upload. Upon receiving the complete multipart upload request, Amazon S3 assembles the parts and creates an object. If you don't send the complete multipart upload request successfully, S3 does not assemble the parts and does not create any object. If you wish to not complete a multipart upload after uploading parts you should abort the multipart upload.

You are billed for all storage associated with uploaded parts. It's recommended to always either complete the multipart upload or stop the multipart upload to remove any uploaded parts. For more information about pricing, see [Multipart upload and pricing](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html#mpuploadpricing).

You can also stop an incomplete multipart upload using a bucket lifecycle configuration. For more information, see [Configuring a bucket lifecycle configuration to delete incomplete multipart uploads](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpu-abort-incomplete-mpu-lifecycle-config.html).

The following section show how to stop an in-progress multipart upload in Amazon S3 using the AWS Command Line Interface, REST API, or AWS SDKs.

### Using the AWS CLI

For more information about using the AWS CLI to stop a multipart upload, see [abort-multipart-upload](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/abort-multipart-upload.html) in the *AWS CLI Command Reference*.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpu-abort-incomplete-mpu-lifecycle-config.html

```bash
aws s3api put-bucket-lifecycle-configuration  \
        --bucket {{amzn-s3-demo-bucket}}  \
        --lifecycle-configuration file://{{filename-containing-lifecycle-configuration}}
```

### Using the REST API

For more information about using the REST API to stop a multipart upload, see [AbortMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_AbortMultipartUpload.html) in the *Amazon Simple Storage Service API Reference*.

### Using the AWS SDKs (low-level API)

To stop a multipart upload, you provide the upload ID, and the bucket and key names that are used in the upload. After you have stopped a multipart upload, you can't use the upload ID to upload additional parts. For more information about Amazon S3 multipart uploads, see [Uploading and copying objects using multipart upload in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/abort-mpu.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/abort-mpu.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: .NET, Java, PHP (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpu-abort-incomplete-mpu-lifecycle-config.html (retrieved 2026-12-02): the donor page configures a lifecycle rule that aborts incomplete multipart uploads, the alternative to aborting that this page mentions.
- Caution: `put-bucket-lifecycle-configuration` (PutBucketLifecycleConfiguration) replaces the entire lifecycle configuration of the bucket; it does not add a rule to the existing ones. Applying a single-rule file to a bucket that already has lifecycle rules removes those rules (retention, transition and expiration rules included). First retrieve the current configuration with `aws s3api get-bucket-lifecycle-configuration --bucket amzn-s3-demo-bucket`, merge the new rule into its `Rules` array, and then apply the merged file. To stop one specific upload without touching the lifecycle configuration, use `abort-multipart-upload`.
- Adapted (not in the official docs): `--lifecycle-configuration` is given with a `file://` prefix so that the AWS CLI reads the JSON from the file instead of treating the file name as the value.

## Related

- [Using multipart upload](./mpuoverview.md)
- [Configuring a lifecycle configuration to delete incomplete multipart uploads](./mpu-abort-incomplete-mpu-lifecycle-config.md)
- [Uploading an object using multipart upload](./mpu-upload-object.md)
- [README](./README.md)
