---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-key.html
---

# Reducing the cost of SSE-KMS with Amazon S3 Bucket Keys

## Signature / Usage

Amazon S3 Bucket Keys reduce the cost of Amazon S3 server-side encryption with AWS Key Management Service (AWS KMS) keys (SSE-KMS). Using a bucket-level key for SSE-KMS can reduce AWS KMS request costs by up to 99 percent by decreasing the request traffic from Amazon S3 to AWS KMS. With a few clicks in the AWS Management Console, and without any changes to your client applications, you can configure your bucket to use an S3 Bucket Key for SSE-KMS encryption on new objects.

> [!NOTE]
> S3 Bucket Keys aren't supported for dual-layer server-side encryption with AWS Key Management Service (AWS KMS) keys (DSSE-KMS).

### S3 Bucket Keys for SSE-KMS

Workloads that access millions or billions of objects encrypted with SSE-KMS can generate large volumes of requests to AWS KMS. When you use SSE-KMS to protect your data without an S3 Bucket Key, Amazon S3 uses an individual AWS KMS [data key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#data-keys) for every object. In this case, Amazon S3 makes a call to AWS KMS every time a request is made against a KMS-encrypted object. For information about how SSE-KMS works, see [Using server-side encryption with AWS KMS keys (SSE-KMS)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html).

When you configure your bucket to use an S3 Bucket Key for SSE-KMS, AWS generates a short-lived bucket-level key from AWS KMS, then temporarily keeps it in S3. This bucket-level key will create data keys for new objects during its lifecycle. S3 Bucket Keys are used for a limited time period within Amazon S3, reducing the need for S3 to make requests to AWS KMS to complete encryption operations. This reduces traffic from S3 to AWS KMS, allowing you to access AWS KMS-encrypted objects in Amazon S3 at a fraction of the previous cost.

Unique bucket-level keys are fetched at least once per requester to ensure that the requester's access to the key is captured in an AWS KMS CloudTrail event. Amazon S3 treats callers as different requesters when they use different roles or accounts, or the same role with different IAM session policies. Separate sessions of the same IAM role with the same IAM session policies can reuse a cached S3 Bucket Key. A different role session name alone does not make a session a different requester.

AWS KMS request savings reflect the number of requesters, request patterns, and the relative age of the objects requested. Savings are greater when fewer requesters access multiple objects encrypted with the same bucket-level key within a limited time window.

> [!NOTE]
> When Amazon S3 uses a cached S3 Bucket Key, it doesn't call AWS KMS for that key. AWS KMS doesn't check its key policy for that use.

When you configure an S3 Bucket Key, objects that are already in the bucket do not use the S3 Bucket Key. To configure an S3 Bucket Key for existing objects, you can use a `CopyObject` operation. For more information, see [Configuring an S3 Bucket Key at the object level](https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-bucket-key-object.html).

Amazon S3 will only share an S3 Bucket Key for objects encrypted by the same AWS KMS key. S3 Bucket Keys are compatible with KMS keys created by AWS KMS, [imported key material](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys.html), and [key material backed by custom key stores](https://docs.aws.amazon.com/kms/latest/developerguide/custom-key-store-overview.html).

### Configuring S3 Bucket Keys

You can configure your bucket to use an S3 Bucket Key for SSE-KMS on new objects through the Amazon S3 console, AWS SDKs, AWS CLI, or REST API. With S3 Bucket Keys enabled on your bucket, objects uploaded with a different specified SSE-KMS key will use their own S3 Bucket Keys. Regardless of your S3 Bucket Key setting, you can include the `x-amz-server-side-encryption-bucket-key-enabled` header with a `true` or `false` value in your request, to override the bucket setting.

Before you configure your bucket to use an S3 Bucket Key, review [Changes to note before enabling an S3 Bucket Key](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-key.html#bucket-key-changes).

#### Configuring an S3 Bucket Key using the Amazon S3 console

When you create a new bucket, you can configure your bucket to use an S3 Bucket Key for SSE-KMS on new objects. You can also configure an existing bucket to use an S3 Bucket Key for SSE-KMS on new objects by updating your bucket properties.

For more information, see [Configuring your bucket to use an S3 Bucket Key with SSE-KMS for new objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-bucket-key.html).

#### REST API, AWS CLI, and AWS SDK support for S3 Bucket Keys

You can use the REST API, AWS CLI, or AWS SDK to configure your bucket to use an S3 Bucket Key for SSE-KMS on new objects. You can also enable an S3 Bucket Key at the object level.

For more information, see the following:
- [Configuring an S3 Bucket Key at the object level](https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-bucket-key-object.html)
- [Configuring your bucket to use an S3 Bucket Key with SSE-KMS for new objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-bucket-key.html)

The following API operations support S3 Bucket Keys for SSE-KMS:
- [PutBucketEncryption](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketEncryption.html)
  - `ServerSideEncryptionRule` accepts the `BucketKeyEnabled` parameter for enabling and disabling an S3 Bucket Key.
- [GetBucketEncryption](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketEncryption.html)
  - `ServerSideEncryptionRule` returns the settings for `BucketKeyEnabled`.
- [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html), [CopyObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CopyObject.html), [CreateMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateMultipartUpload.html), and [POST Object](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTObjectPOST.html)
  - The `x-amz-server-side-encryption-bucket-key-enabled` request header enables or disables an S3 Bucket Key at the object level.
- [HeadObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_HeadObject.html), [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html), [UploadPartCopy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPartCopy.html), [UploadPart](https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPart.html), and [CompleteMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CompleteMultipartUpload.html)
  - The `x-amz-server-side-encryption-bucket-key-enabled` response header indicates if an S3 Bucket Key is enabled or disabled for an object.

#### Working with CloudFormation

In CloudFormation, the `AWS::S3::Bucket` resource includes an encryption property called `BucketKeyEnabled` that you can use to enable or disable an S3 Bucket Key.

For more information, see [Using CloudFormation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-bucket-key.html#enable-bucket-key-cloudformation).

### Changes to note before enabling an S3 Bucket Key

Before you enable an S3 Bucket Key, note the following related changes:

#### IAM or AWS KMS key policies

If your existing AWS Identity and Access Management (IAM) policies or AWS KMS key policies use your object Amazon Resource Name (ARN) as the encryption context to refine or limit access to your KMS key, these policies won't work with an S3 Bucket Key. S3 Bucket Keys use the bucket ARN as encryption context. Before you enable an S3 Bucket Key, update your IAM policies or AWS KMS key policies to use your bucket ARN as the encryption context.

For more information about the encryption context and S3 Bucket Keys, see [Encryption context](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html#encryption-context).

If access to your objects depends on session tags, source identity, network context, or the time of the request, then enforce those conditions on the relevant Amazon S3 actions, for example in a bucket policy. Because Amazon S3 doesn't call AWS KMS to reuse a cached S3 Bucket Key, AWS KMS doesn't evaluate its key policy for that use. For more information, see [Using session-specific context with AWS services that cache data keys](https://docs.aws.amazon.com/kms/latest/developerguide/conditions-aws.html#conditions-aws-session-data-key-caching) in the *AWS Key Management Service Developer Guide*.

For general purpose buckets, changing the bucket's S3 Bucket Key setting doesn't rewrite existing objects. You can [copy an existing object without an S3 Bucket Key](https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-bucket-key-object.html#copy-object-without-bucket-key).

#### CloudTrail events for AWS KMS

After you enable an S3 Bucket Key, your AWS KMS CloudTrail events log your bucket ARN instead of your object ARN. Additionally, you see fewer KMS CloudTrail events for SSE-KMS objects in your logs. Because key material is time-limited in Amazon S3, fewer requests are made to AWS KMS.

### Using an S3 Bucket Key with replication

You can use S3 Bucket Keys with Same-Region Replication (SRR) and Cross-Region Replication (CRR).

When Amazon S3 replicates an encrypted object, it generally preserves the encryption settings of the replica object in the destination bucket. However, if the source object is not encrypted and your destination bucket uses default encryption or an S3 Bucket Key, Amazon S3 encrypts the object with the destination bucket’s configuration.

The following examples illustrate how an S3 Bucket Key works with replication. For more information, see [Replicating encrypted objects (SSE-S3, SSE-KMS, DSSE-KMS, SSE-C)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-config-for-kms-objects.html).

**Example 1 – Source object uses S3 Bucket Keys; destination bucket uses default encryption**  
If your source object uses an S3 Bucket Key but your destination bucket uses default encryption with SSE-KMS, the replica object maintains its S3 Bucket Key encryption settings in the destination bucket. The destination bucket still uses default encryption with SSE-KMS.  

**Example 2 – Source object is not encrypted; destination bucket uses an S3 Bucket Key with SSE-KMS**  
If your source object is not encrypted and the destination bucket uses an S3 Bucket Key with SSE-KMS, the replica object is encrypted by using an S3 Bucket Key with SSE-KMS in the destination bucket. This results in the `ETag` of the source object being different from the `ETag` of the replica object. You must update applications that use the `ETag` to accommodate for this difference.

### Working with S3 Bucket Keys

For more information about enabling and working with S3 Bucket Keys, see the following sections:
- [Configuring your bucket to use an S3 Bucket Key with SSE-KMS for new objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-bucket-key.html)
- [Configuring an S3 Bucket Key at the object level](https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-bucket-key-object.html)
- [Viewing the settings for an S3 Bucket Key](https://docs.aws.amazon.com/AmazonS3/latest/userguide/viewing-bucket-key-settings.html)

Adapted (not in the official docs): the `put-bucket-encryption` example from https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-bucket-key.html, with the no-break spaces (U+00A0) in its indentation replaced with ASCII spaces, because JSON does not accept U+00A0 as whitespace.

```bash
aws s3api put-bucket-encryption --bucket {{amzn-s3-demo-bucket}} --server-side-encryption-configuration '{
        "Rules": [
            {
                "ApplyServerSideEncryptionByDefault": {
                    "SSEAlgorithm": "aws:kms",
                    "KMSMasterKeyID": "{{KMS-Key-ARN}}"
                },
                "BucketKeyEnabled": true
            }
        ]
    }'
```

## Notes

- Omitted: the diagram image (S3-Bucket-Keys.png), because this skill does not keep images.
- Adapted (not in the official docs): the indentation of the borrowed `put-bucket-encryption` example contains no-break spaces (U+00A0) in the source, which JSON does not accept as whitespace; they are replaced with ASCII spaces.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-key.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-key.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-bucket-key.html (retrieved 2026-12-24): the page describes how S3 Bucket Keys are configured for default bucket encryption, and the `put-bucket-encryption` example with `BucketKeyEnabled` is borrowed from the page "Configuring an S3 Bucket Key for your bucket" of this skill.

## Related

- [security](./README.md)
- [Using server-side encryption with AWS KMS keys (SSE-KMS)](./usingkmsencryption.md)
- [Specifying server-side encryption with AWS KMS (SSE-KMS)](./specifying-kms-encryption.md)
- [Configuring your bucket to use an S3 Bucket Key with SSE-KMS for new objects](./configuring-bucket-key.md)
- [Configuring an S3 Bucket Key at the object level](./configuring-bucket-key-object.md)
