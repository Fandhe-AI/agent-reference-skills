---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_federated-home-directory-console.html
---

# Amazon S3: Allows federated users access to their Amazon S3 home directory, programmatically and in the console

## Signature / Usage

This example shows how you might create an identity-based policy that allows federated principals to access their own home directory bucket object in S3. The home directory is a bucket that includes a `home` folder and folders for individual federated principals. This policy defines permissions for programmatic and console access. To use this policy, replace the {{italicized placeholder text}} in the example policy with your own information. Then, follow the directions in [create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

The `${aws:userid}` variable in this policy resolves to `role-id:specified-name`. The `role-id` part of the federated principal ID is a unique identifier assigned to the federated principal's role during creation. For more information, see [Unique identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-unique-ids). The `specified-name` is the [RoleSessionName parameter](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithWebIdentity.html#API_AssumeRoleWithWebIdentity_RequestParameters) passed to the `AssumeRoleWithWebIdentity` request when the federated principal assumed their role.

You can view the role ID using the AWS CLI command `aws iam get-role --role-name {{role-name}}`, where `{{role-name}}` is the name of the IAM role that the federated principal assumed (not the `RoleSessionName`). For example, imagine that the CLI returns the role ID `AROAXXT2NJT7D3SIQN7Z6` and the federated principal passed `John` as the `RoleSessionName`. In this case, the federated principal's user ID is `AROAXXT2NJT7D3SIQN7Z6:John`. This policy then allows the federated principal John to access the Amazon S3 bucket with prefix `home/AROAXXT2NJT7D3SIQN7Z6:John/`.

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
                        "home/${aws:userid}/*"
                    ]
                }
            }
        },
        {
            "Effect": "Allow",
            "Action": "s3:*",
            "Resource": [
                "arn:aws:s3:::{{amzn-s3-demo-bucket}}/home/${aws:userid}",
                "arn:aws:s3:::{{amzn-s3-demo-bucket}}/home/${aws:userid}/*"
            ]
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_federated-home-directory-console.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_federated-home-directory-console.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Corrected from the official docs: the source says "`aws iam get-role --role-name {{specified-name}}`. For example, imagine that you specify the friendly name `John` and the CLI returns the role ID `AROAXXT2NJT7D3SIQN7Z6`. In this case, the federated principal's user ID is `AROAXXT2NJT7D3SIQN7Z6:John`. This policy then allows the federated principal John to access the Amazon S3 bucket with prefix `AROAXXT2NJT7D3SIQN7Z6:John`."; the `get-role` AWS CLI reference (https://docs.aws.amazon.com/cli/latest/reference/iam/get-role.html, retrieved 2026-12-04) defines `--role-name` as "The name of the IAM role to get information about", while `specified-name` is the `RoleSessionName` (previous paragraph), and the source's own policy allows `s3:*` only on `home/${aws:userid}` and `home/${aws:userid}/*`, so the prefix is `home/AROAXXT2NJT7D3SIQN7Z6:John/`.
- Caution: the `S3ConsoleAccess` statement uses `"Resource": "*"`. `s3:GetAccountPublicAccessBlock`, `s3:ListAccessPoints` and `s3:ListAllMyBuckets` list no resource type in the Service Authorization Reference, so they need `*`; `s3:GetBucketAcl`, `s3:GetBucketLocation`, `s3:GetBucketPolicyStatus` and `s3:GetBucketPublicAccessBlock` support the `bucket` resource type, so they could be moved to a separate statement scoped to the bucket ARN (see the `aws-s3` skill's `references/iam-actions/s3-1.md`).
- Caution: the policy uses wildcard actions (`s3:*`); it is an intentionally broad official example, so review the granted actions before use. The `s3:*` statement is limited to the `home/${aws:userid}` prefix.

## Related

- [access-management](./README.md)
- [Amazon S3: Allows IAM users access to their S3 home directory, programmatically and in the console](./reference-policies-examples-s3-home-directory-console.md)
- [Amazon S3: Allows read and write access to objects in an S3 Bucket, programmatically and in the console](./reference-policies-examples-s3-rw-bucket-console.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
