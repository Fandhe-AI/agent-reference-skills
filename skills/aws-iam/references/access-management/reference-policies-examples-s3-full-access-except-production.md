---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_full-access-except-production.html
---

# Amazon S3: S3 Bucket access, but production bucket denied without recent MFA

## Signature / Usage

This example shows how you might create an identity-based policy that allows an Amazon S3 administrator to access any bucket, including updating, adding, and deleting objects. However, it explicitly denies access to the `amzn-s3-demo-bucket-production` bucket if the user has not signed in using [multi-factor authentication (MFA)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html) within the last thirty minutes. This policy grants the permissions necessary to perform this action in the console or programmatically using the AWS CLI or AWS API. To use this policy, replace the {{italicized placeholder text}} in the example policy with your own information. Then, follow the directions in [create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

This policy never allows programmatic access to the `amzn-s3-demo-bucket-production` bucket using long-term user access keys. This is accomplished using the `aws:MultiFactorAuthAge` condition key with the `NumericGreaterThanIfExists` condition operator. This policy condition returns `true` if MFA is not present or if the age of the MFA is greater than 30 minutes. In those situations, access is denied. To access the `amzn-s3-demo-bucket-production` bucket programmatically, the S3 administrator must use temporary credentials that were generated in the last 30 minutes using the [GetSessionToken](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html#api_getsessiontoken) API operation.

### JSON

Adapted (not in the official docs): the `ListAllS3Buckets` statement uses `"Resource": "*"` instead of `"arn:aws:s3:::*"`, because `s3:ListAllMyBuckets` does not support resource-level permissions.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ListAllS3Buckets",
            "Effect": "Allow",
            "Action": ["s3:ListAllMyBuckets"],
            "Resource": "*"
        },
        {
            "Sid": "AllowBucketLevelActions",
            "Effect": "Allow",
            "Action": [
                "s3:ListBucket",
                "s3:GetBucketLocation"
            ],
            "Resource": "arn:aws:s3:::*"
        },
        {
            "Sid": "AllowBucketObjectActions",
            "Effect": "Allow",
            "Action": [
                "s3:PutObject",
                "s3:PutObjectAcl",
                "s3:GetObject",
                "s3:GetObjectAcl",
                "s3:DeleteObject"
            ],
            "Resource": "arn:aws:s3:::*/*"
        },
        {
            "Sid": "RequireMFAForProductionBucket",
            "Effect": "Deny",
            "Action": "s3:*",
            "Resource": [
                "arn:aws:s3:::amzn-s3-demo-bucket-production/*",
                "arn:aws:s3:::amzn-s3-demo-bucket-production"
            ],
            "Condition": {
                "NumericGreaterThanIfExists": {"aws:MultiFactorAuthAge": "1800"}
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_full-access-except-production.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_full-access-except-production.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Corrected from the official docs: the source says "programmatic access to the `amzn-s3-demo-bucket` bucket"; the source's own policy (retrieved 2026-12-04) applies the MFA `Deny` only to `arn:aws:s3:::amzn-s3-demo-bucket-production` and `arn:aws:s3:::amzn-s3-demo-bucket-production/*`, and the next sentence of the source also names the production bucket, so access without recent MFA is denied only for `amzn-s3-demo-bucket-production`.
- Adapted (not in the official docs): the `ListAllS3Buckets` statement uses `"Resource": "*"` instead of `"arn:aws:s3:::*"`. The Service Authorization Reference for Amazon S3 (https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazons3.html, retrieved 2026-12-04) lists no resource type for `s3:ListAllMyBuckets`, and it states that for such actions "you must specify all resources ("\*") in your policy" (https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html, retrieved 2026-12-04).
- Caution: the `Allow` statements cover every bucket and object in the account (`arn:aws:s3:::*`, `arn:aws:s3:::*/*`); it is an intentionally broad official example, so scope them to the buckets the administrator manages.

## Related

- [access-management](./README.md)
- [Amazon S3: Restrict management to a specific S3 bucket](./reference-policies-examples-s3-deny-except-bucket.md)
- [AWS: Allows specific access using MFA within specific dates](./reference-policies-examples-aws-mfa-dates.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
