---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-legal-hold.html
---

# S3 Object Lock legal hold

## Signature / Usage

You can use Amazon S3 Batch Operations to perform large-scale batch operations on Amazon S3 objects. You can use the **Object Lock legal hold** operation to place a legal hold on an object version. Like setting a retention period, a legal hold prevents an object version from being overwritten or deleted. However, a legal hold doesn't have an associated retention period and remains in effect until it's removed. 

You can use S3 Batch Operations with Object Lock to add legal holds to many Amazon S3 objects at once. To do so, specify a list of the target objects in your manifest and submit that list to Batch Operations. Your S3 Batch Operations **Object Lock legal hold** job runs until completion, until cancellation, or until a failure state is reached.

S3 Batch Operations verifies that Object Lock is enabled on your S3 bucket before processing any objects in the manifest. To perform the object operations and bucket-level validation, S3 Batch Operations needs the `s3:PutObjectLegalHold` and `s3:GetBucketObjectLockConfiguration` in an AWS Identity and Access Management (IAM) role. These permissions allow S3 Batch Operations to call S3 Object Lock on your behalf. 

When you create an S3 Batch Operations job to remove a legal hold, you only need to specify `OFF` as the legal hold status. For more information, see [Object Lock considerations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock-managing.html).

For information about how to use this operation with the Amazon S3 REST API, see `S3PutObjectLegalHold` in the [CreateJob](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateJob.html) operation in the *Amazon Simple Storage Service API Reference*. 

For an example of using this operation, see [Using the AWS SDK for Java](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-legal-hold-off.html#batch-ops-examples-java-object-lock-legalhold). 

### Restrictions and limitations

When you're using Batch Operations to apply or remove an Object Lock legal hold, the following restrictions and limitations apply: 
- S3 Batch Operations doesn't make any bucket-level changes.
- All objects listed in the manifest must be in the same bucket.
- Versioning and S3 Object Lock must be configured on the bucket where the job is performed.
- The **Object Lock legal hold** operation works on the latest version of the object unless a version is explicitly specified in the manifest.
- The `s3:PutObjectLegalHold` permission is required in your IAM role to add or remove a legal hold from objects.
- The `s3:GetBucketObjectLockConfiguration` IAM permission is required to confirm that S3 Object Lock is enabled for the S3 bucket where the job is performed. 
- A single S3 Object Lock legal hold job can support a manifest with up to 20 billion objects.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-iam-role-policies.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "s3:GetBucketObjectLockConfiguration",
            "Resource": [
                "arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}"
            ]
        },
        {
            "Effect": "Allow",
            "Action": "s3:PutObjectLegalHold",
            "Resource": [
                "arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}/*"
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

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-legal-hold.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-legal-hold.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source says "you only need to specify `Off` as the legal hold status"; the S3ObjectLockLegalHold data type in the S3 Control API reference (https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_S3ObjectLockLegalHold.html, retrieved 2026-12-06) lists `Status` "Valid Values: `OFF | ON`".
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-iam-role-policies.html (retrieved 2026-12-02): the source page has no code, so the Object Lock legal hold IAM permissions policy is borrowed from a related page of this skill.

## Related

- [Performing object operations in bulk with Batch Operations](./batch-ops.md)
- [S3 Object Lock retention](./batch-ops-retention-date.md)
- [Using S3 Batch Operations to turn off S3 Object Lock legal holds](./batch-ops-legal-hold-off.md)
- [working-with-objects](./README.md)
