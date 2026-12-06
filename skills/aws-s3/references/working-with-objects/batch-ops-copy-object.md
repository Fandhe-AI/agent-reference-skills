---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-copy-object.html
---

# Copy objects

## Signature / Usage

You can use Amazon S3 Batch Operations to perform large-scale batch operations on Amazon S3 objects. The Batch Operations **Copy** operation copies each object that is specified in the manifest. You can copy objects to a bucket in the same AWS Region or to a bucket in a different Region. S3 Batch Operations supports most options available through Amazon S3 for copying objects. These options include setting object metadata, setting permissions, and changing an object's storage class. 

You can also use the **Copy** operation to copy existing unencrypted objects and write them back to the same bucket as encrypted objects. For more information, see [Encrypting objects with Amazon S3 Batch Operations](https://aws.amazon.com/blogs/storage/encrypting-objects-with-amazon-s3-batch-operations/).

When you copy objects, you can change the checksum algorithm used to calculate the checksum of the object. If objects don't have an additional checksum calculated, you can also add one by specifying the checksum algorithm for Amazon S3 to use. For more information, see [Checking object integrity in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html).

For more information about copying objects in Amazon S3 and the required and optional parameters, see [Copying, moving, and renaming objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/copy-object.html) in this guide and [CopyObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CopyObject.html) in the *Amazon Simple Storage Service API Reference*.

### Restrictions and limitations

When you're using the Batch Operations **Copy** operation, the following restrictions and limitations apply:
- All source objects must be in one bucket.
- All destination objects must be in one bucket.
- You must have read permissions for the source bucket and write permissions for the destination bucket.
- Objects to be copied can be up to 5 GB in size.
- If you try to copy objects from the S3 Glacier Flexible Retrieval or S3 Glacier Deep Archive classes to the S3 Standard storage class, you must first restore these objects. For more information, see [Restoring an archived object](https://docs.aws.amazon.com/AmazonS3/latest/userguide/restoring-objects.html).
- You must create your Batch Operations **Copy** jobs in the destination Region, which is the Region that you intend to copy the objects to.
- All `CopyObject` options are supported except for conditional checks on entity tags (ETags) and server-side encryption with customer-provided encryption keys (SSE-C).
- If the destination bucket is unversioned, you will overwrite any objects that have the same key names.
- Objects aren't necessarily copied in the same order as they appear in the manifest. For versioned buckets, if preserving the current or noncurrent version order is important, copy all noncurrent versions first. Then, after the first job is complete, copy the current versions in a subsequent job. 
- Copying objects to the Reduced Redundancy Storage (RRS) class isn't supported.
- A single Batch Operations Copy job can support a manifest with up to 20 billion objects.

### Copying objects using S3 Batch Operations

You can use Amazon S3 Batch Operations to perform large-scale batch operations on Amazon S3 objects. You can use S3 Batch Operations to create a **Copy** (`CopyObject`) job to copy objects within the same account or to a different destination account. 

The following examples show how to store and use a manifest that is in a different account. The first example shows how you can use Amazon S3 Inventory to deliver the inventory report to the destination account for use during job creation. The second example shows how to use a comma-separated values (CSV) manifest in the source or destination account. The third example shows how to use the **Copy** operation to enable S3 Bucket Keys for existing objects that have been encrypted by using server-side encryption with AWS Key Management Service (AWS KMS) keys (SSE-KMS).

For examples that show the copy operation with tags using the AWS CLI and AWS SDK for Java, see [Creating a Batch Operations job with job tags used for labeling](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-tags-create.html).

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-iam-role-policies.html

Adapted (not in the official docs): `s3:GetObjectVersion`, `s3:GetObjectVersionAcl` and `s3:GetObjectVersionTagging` are added to the source-bucket statement for manifests that specify version IDs (see Notes).

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Action": [
                "s3:PutObject",
                "s3:PutObjectAcl",
                "s3:PutObjectTagging"
            ],
            "Effect": "Allow",
            "Resource": "arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}/*"
        },
        {
            "Action": [
                "s3:GetObject",
                "s3:GetObjectAcl",
                "s3:GetObjectTagging",
                "s3:GetObjectVersion",
                "s3:GetObjectVersionAcl",
                "s3:GetObjectVersionTagging",
                "s3:ListBucket"
            ],
            "Effect": "Allow",
            "Resource": [
                "arn:aws:s3:::{{amzn-s3-demo-source-bucket}}",
                "arn:aws:s3:::{{amzn-s3-demo-source-bucket}}/*"
            ]
        },
        {
            "Effect": "Allow",
            "Action": [
                "s3:GetObject",
                "s3:GetObjectVersion"
            ],
            "Resource": [
                "arn:aws:s3:::{{amzn-s3-demo-manifest-bucket}}/*"
            ]
        },
        {
            "Effect": "Allow",
            "Action": [
                "s3:PutObject"
            ],
            "Resource": [
                "arn:aws:s3:::{{amzn-s3-demo-completion-report-bucket}}/*"
            ]
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-copy-object.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-copy-object.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-examples-copy.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-examples-copy.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Copying objects using S3 Batch Operations" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-iam-role-policies.html (retrieved 2026-12-02): the source page has no code, so the Copy objects IAM permissions policy is borrowed from a related page of this skill.
- Adapted (not in the official docs): the source-bucket statement of the Copy policy also lists `s3:GetObjectVersion`, `s3:GetObjectVersionAcl` and `s3:GetObjectVersionTagging`. The same page states that version-specific permissions such as `s3:GetObjectVersion` are required when the manifest specifies version IDs, so a manifest with a VersionId column would otherwise fail with AccessDenied on the source objects. Drop them if the manifest has no version IDs.

## Related

- [Performing object operations in bulk with Batch Operations](./batch-ops.md)
- [Using an inventory report to copy objects across AWS accounts](./specify-batchjob-manifest-xaccount-inventory.md)
- [Using Batch Operations to enable S3 Bucket Keys for SSE-KMS](./batch-ops-copy-example-bucket-key.md)
- [working-with-objects](./README.md)
