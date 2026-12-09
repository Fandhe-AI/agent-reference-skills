---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/default-s3-c-encryption-setting-faq.html
---

# Default SSE-C setting for new buckets FAQ

## Signature / Usage

> [!IMPORTANT]
> Amazon Simple Storage Service now applies a new default bucket security setting that automatically disables server-side encryption with customer-provided keys (SSE-C) for all new general purpose buckets. In April 2026, Amazon S3 deployed an update so all new general purpose buckets have SSE-C encryption disabled for all new write requests. For existing buckets in AWS accounts with no SSE-C encrypted objects, Amazon S3 also disabled SSE-C for all new write requests. With this change, applications that need SSE-C encryption must deliberately enable SSE-C by using the [PutBucketEncryption](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketEncryption.html) API operation after creating a new bucket.

The following sections answer questions about this update.

**1. Does the new SSE-C setting take effect for all newly created buckets?**

Yes. This deployment completed in 37 AWS Regions, including the AWS China and AWS GovCloud (US) Regions, in April 2026.

> [!NOTE]
> All newly created buckets in all AWS Regions except Middle East (Bahrain) and Middle East (UAE) will have SSE-C disabled by default.

**2. Did Amazon S3 update my existing bucket configurations?**

If your AWS account did not have any SSE-C encrypted objects, then AWS disabled SSE-C encryption on all of your existing buckets. If any bucket in your AWS account had SSE-C encrypted objects, then AWS did not change the bucket configurations on any of your buckets in that account. The new default setting applies to all new general purpose buckets.

 **3. Can I disable SSE-C encryption for my buckets?**

Yes. You can disable SSE-C encryption for any bucket by calling the [PutBucketEncryption](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketEncryption.html) API operation and specifying the new `BlockedEncryptionTypes` parameter.

**4. Can I use SSE-C to encrypt data in my new buckets?**

Yes. Most modern use cases in Amazon S3 no longer use SSE-C because it lacks the flexibility of server-side encryption is with Amazon S3 managed keys (SSE-S3) or server-side encryption with AWS KMS keys (SSE-KMS). If you need to use SSE-C encryption in a new bucket, you can create the new bucket and then enable the use of SSE-C encryption in a separate `PutBucketEncryption` request.

> [!NOTE]
> You must have the `s3:PutEncryptionConfiguration`permission to call the `PutBucketEncryption` API.

**5. How does blocking SSE-C affect requests to my bucket?**

When SSE-C is blocked for a bucket, any `PutObject`, `CopyObject`, `PostObject`, or Multipart Upload or replication requests that specify SSE-C encryption will be rejected with an HTTP 403 `AccessDenied` error.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/blocking-unblocking-s3-c-encryption-gpb.html

```bash
aws s3api put-bucket-encryption \
  --bucket amzn-s3-demo-bucket \
  --server-side-encryption-configuration '{
    "Rules": [{
      "BlockedEncryptionTypes": {
        "EncryptionType": ["NONE"]
      }
    }]
  }'
```

## Notes

- Corrected from the official docs: the source says "`BlockedEncryptionTypes` header"; the S3 API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3/service/2006-03-01/s3-2006-03-01.json, commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30; `references/api/s3/operations-3.md` and `shapes-2.md`) sends `ServerSideEncryptionConfiguration` as the request payload of `PutBucketEncryption` and defines `BlockedEncryptionTypes` as a member of `ServerSideEncryptionRule`, not as a header.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/default-s3-c-encryption-setting-faq.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/default-s3-c-encryption-setting-faq.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the `**Example**` label and the `aws s3api create-bucket` / `put-bucket-encryption` example after Question 4, because the commands are not valid (`bucket` and `region` without `--`, `-- bucket` with a space, `\Rules\` and similar without quotes, and JSON that does not parse); the page "Blocking or unblocking SSE-C" shows the working `put-bucket-encryption` form that sets `BlockedEncryptionTypes` to `NONE` (https://docs.aws.amazon.com/AmazonS3/latest/userguide/blocking-unblocking-s3-c-encryption-gpb.html, retrieved 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/blocking-unblocking-s3-c-encryption-gpb.html (retrieved 2026-12-02): the FAQ explains how to enable SSE-C on a new bucket, and the `put-bucket-encryption` example that sets `BlockedEncryptionTypes` to `NONE` is borrowed from the page "Blocking or unblocking SSE-C" of this skill.

## Related

- [security](./README.md)
- [Specifying server-side encryption with customer-provided keys (SSE-C)](./specifying-s3-c-encryption.md)
- [Blocking or unblocking SSE-C for a general purpose bucket](./blocking-unblocking-s3-c-encryption-gpb.md)
- [Protecting data in transit with encryption](./usingencryptionintransit.md)
- [Using hybrid post-quantum TLS with Amazon S3](./usingencryptionintransit-pq-tls.md)
