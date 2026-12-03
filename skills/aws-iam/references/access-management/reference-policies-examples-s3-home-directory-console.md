---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_home-directory-console.html
---

# Amazon S3: Allows IAM users access to their S3 home directory, programmatically and in the console

## Signature / Usage

This example shows how you might create an identity-based policy that allows IAM users to access their own home directory bucket object in S3. The home directory is a bucket that includes a `home` folder and folders for individual users. This policy defines permissions for programmatic and console access. To use this policy, replace the {{italicized placeholder text}} in the example policy with your own information. Then, follow the directions in [create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

This policy will not work when using IAM roles because the `aws:username` variable is not available when using IAM roles. For details about principal key values, see [Principal key values](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_variables.html#principaltable).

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
            "Resource": "arn:aws:s3:::{{amzn-s3-demo-bucket}}",
            "Condition": {
                "StringLike": {
                    "s3:prefix": [
                        "",
                        "home/",
                        "home/${aws:username}/*"
                    ]
                }
            }
        },
        {
            "Effect": "Allow",
            "Action": "s3:*",
            "Resource": [
                "arn:aws:s3:::{{amzn-s3-demo-bucket}}/home/${aws:username}",
                "arn:aws:s3:::{{amzn-s3-demo-bucket}}/home/${aws:username}/*"
            ]
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_home-directory-console.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_home-directory-console.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: the `S3ConsoleAccess` statement uses `"Resource": "*"`. `s3:GetAccountPublicAccessBlock`, `s3:ListAccessPoints` and `s3:ListAllMyBuckets` list no resource type in the Service Authorization Reference, so they need `*`; `s3:GetBucketAcl`, `s3:GetBucketLocation`, `s3:GetBucketPolicyStatus` and `s3:GetBucketPublicAccessBlock` support the `bucket` resource type, so they could be moved to a separate statement scoped to the bucket ARN (see the `aws-s3` skill's `references/iam-actions/s3-1.md`).
- Caution: the policy uses wildcard actions (`s3:*`); it is an intentionally broad official example, so review the granted actions before use. The `s3:*` statement is limited to the `home/${aws:username}` prefix.

## Related

- [access-management](./README.md)
- [Amazon S3: Allows federated users access to their Amazon S3 home directory, programmatically and in the console](./reference-policies-examples-s3-federated-home-directory-console.md)
- [Amazon S3: Allows read and write access to objects in an S3 Bucket, programmatically and in the console](./reference-policies-examples-s3-rw-bucket-console.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
