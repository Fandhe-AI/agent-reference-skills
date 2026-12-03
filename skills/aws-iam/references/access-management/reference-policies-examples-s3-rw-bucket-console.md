---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_rw-bucket-console.html
---

# Amazon S3: Allows read and write access to objects in an S3 Bucket, programmatically and in the console

## Signature / Usage

This example shows how you might create an identity-based policy that allows `Read` and `Write` access to objects in a specific S3 bucket. This policy defines permissions for programmatic and console access. To use this policy, replace the {{italicized placeholder text}} in the example policy with your own information. Then, follow the directions in [create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

The `s3:*Object` action uses a wildcard as part of the action name. The `AllObjectActions` statement allows the `GetObject`, `DeleteObject`, `PutObject`, and any other Amazon S3 action that ends with the word "Object".

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "S3ConsoleAccess",
            "Effect": "Allow",
            "Action": [
                "s3:GetAccountPublicAccessBlock",
                "s3:GetBucketAcl",
                "s3:GetBucketLocation",
                "s3:GetBucketPolicyStatus",
                "s3:GetBucketPublicAccessBlock",
                "s3:ListAccessPoints",
                "s3:ListAllMyBuckets"
            ],
            "Resource": "*"
        },
        {
            "Sid": "ListObjectsInBucket",
            "Effect": "Allow",
            "Action": "s3:ListBucket",
            "Resource": ["arn:aws:s3:::{{amzn-s3-demo-bucket}}"]
        },
        {
            "Sid": "AllObjectActions",
            "Effect": "Allow",
            "Action": "s3:*Object",
            "Resource": ["arn:aws:s3:::{{amzn-s3-demo-bucket}}/*"]
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_rw-bucket-console.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_rw-bucket-console.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: the `S3ConsoleAccess` statement uses `"Resource": "*"`. `s3:GetAccountPublicAccessBlock`, `s3:ListAccessPoints` and `s3:ListAllMyBuckets` list no resource type in the Service Authorization Reference, so they need `*`; `s3:GetBucketAcl`, `s3:GetBucketLocation`, `s3:GetBucketPolicyStatus` and `s3:GetBucketPublicAccessBlock` support the `bucket` resource type, so they could be moved to a separate statement scoped to the bucket ARN (see the `aws-s3` skill's `references/iam-actions/s3-1.md`).
- Caution: the policy uses wildcard actions (`s3:*Object`); it is an intentionally broad official example, so review the granted actions before use. It matches every Amazon S3 action that ends with "Object" (read, write and delete), not only the three named in the source.

## Related

- [access-management](./README.md)
- [Grant read and write access to Amazon S3 bucket objects](./reference-policies-examples-s3-rw-bucket.md)
- [Amazon S3: Allows IAM users access to their S3 home directory, programmatically and in the console](./reference-policies-examples-s3-home-directory-console.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
