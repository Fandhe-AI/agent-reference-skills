---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-basics.html
---

# Policy evaluation for requests within a single account

## Signature / Usage

### Policy evaluation for an IAM role

The following flow chart provides details about how a policy evaluation decision is made for an IAM role within a single account. The flow chart is an image on the official page and is not reproduced here; see https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-basics.html for the figure. In short: an explicit `Deny` in any applicable policy ends evaluation with a denial; otherwise at least one applicable `Allow` is needed, and permissions boundaries, session policies and SCPs must also allow the request.

### Policy evaluation for an IAM user

The following flow chart provides details about how a policy evaluation decision is made for an IAM user within a single account. The figure is on the same official page (see above); the decision logic is the same as for a role, except that no session policy applies.

### Example identity-based and resource-based policy evaluation

The most common types of policies are identity-based policies and resource-based policies. When access to a resource is requested, AWS evaluates all the permissions granted by the policies for **at least one Allow** within the same account. An explicit deny in any of the policies overrides the allow.

> [!IMPORTANT]
> If either the identity-based policy or the resource-based policy within the same account allows the request and the other doesn't, the request is still allowed.

Assume that Carlos has the user name `carlossalazar` and he tries to save a file to the `amzn-s3-demo-bucket-carlossalazar-logs` Amazon S3 bucket. 

Also assume that the following policy is attached to the `carlossalazar` IAM user.

#### JSON

Adapted (not in the official docs): `"Resource": "arn:aws:s3:::*"` was changed to `"Resource": "*"` because `s3:ListAllMyBuckets`, `s3:GetAccountPublicAccessBlock` and `s3:ListAccessPoints` do not support resource-level permissions; the wildcard resource is intentionally broad.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowS3ListRead",
            "Effect": "Allow",
            "Action": [
                "s3:GetBucketLocation",
                "s3:GetAccountPublicAccessBlock",
                "s3:ListAccessPoints",
                "s3:ListAllMyBuckets"
            ],
            "Resource": "*"
        },
        {
            "Sid": "AllowS3Self",
            "Effect": "Allow",
            "Action": "s3:*",
            "Resource": [
                "arn:aws:s3:::amzn-s3-demo-bucket-carlossalazar/*",
                "arn:aws:s3:::amzn-s3-demo-bucket-carlossalazar"
            ]
        },
        {
            "Sid": "DenyS3Logs",
            "Effect": "Deny",
            "Action": "s3:*",
            "Resource": "arn:aws:s3:::*log*"
        }
    ]
}
```

The `AllowS3ListRead` statement in this policy allows Carlos to view a list of all of the buckets in the account. The `AllowS3Self` statement allows Carlos full access to the bucket with the same name as his user name. The `DenyS3Logs` statement denies Carlos access to any S3 bucket with `log` in its name. 

Additionally, the following resource-based policy (called a bucket policy) is attached to the `amzn-s3-demo-bucket-carlossalazar` bucket. 

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::{{123456789012}}:user/carlossalazar"
            },
            "Action": "s3:*",
            "Resource": [
                "arn:aws:s3:::amzn-s3-demo-bucket-carlossalazar/*",
                "arn:aws:s3:::amzn-s3-demo-bucket-carlossalazar"
            ]
        }
    ]
}
```

This policy specifies that the `carlossalazar` user is allowed to access the `amzn-s3-demo-bucket-carlossalazar` bucket.

When Carlos makes his request to save a file to the `amzn-s3-demo-bucket-carlossalazar-logs` bucket, AWS determines what policies apply to the request. In this case, only the identity-based policy and the resource-based policy apply. These are both permissions policies. Because no permissions boundaries apply, the evaluation logic is reduced to the following logic.

AWS first checks for a `Deny` statement that applies to the context of the request. It finds one, because the identity-based policy explicitly denies Carlos access to any S3 buckets used for logging. Carlos is denied access. 

Assume that he then realizes his mistake and tries to save the file to the `amzn-s3-demo-bucket-carlossalazar` bucket. AWS checks for a `Deny` statement and does not find one. It then checks the permissions policies. Both the identity-based policy and the resource-based policy allow the request. Therefore, AWS allows the request. If either of them explicitly denied the statement, the request would have been denied. If one of the policy types allows the request and the other doesn't, the request is still allowed.

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-basics.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-basics.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- The figures of the source page are not reproduced; the sentences that refer to them are kept as written.
- Some example policies are intentionally broad (for example a wildcard `Resource`, `Principal` or `Action`) and must be narrowed for real use.
- Adapted (not in the official docs): `"Resource": "arn:aws:s3:::*"` was changed to `"Resource": "*"` in the `AllowS3ListRead` statement, because `s3:ListAllMyBuckets`, `s3:GetAccountPublicAccessBlock` and `s3:ListAccessPoints` do not support resource-level permissions and require `"Resource": "*"`; this resource is intentionally broad.
- Corrected from the official docs: the source says "only the `carlossalazar` user can access"; an `Allow` statement adds permissions for the named principal and does not deny other principals (access for others depends on their own policies; https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html, retrieved 2026-12-04), so the text now reads "the `carlossalazar` user is allowed to access".
- The flow charts for "Policy evaluation for an IAM role" and "Policy evaluation for an IAM user" are not reproduced (images). The evaluation order is described in the policy evaluation logic page of this skill (reference-policies-evaluation-logic.md).

## Related

- [Policy evaluation logic](./reference-policies-evaluation-logic.md)
- [Processing the request context](./reference-policies-evaluation-logic-policy-eval-reqcontext.md)
- [How AWS enforcement code logic evaluates requests to allow or deny access](./reference-policies-evaluation-logic-policy-eval-denyallow.md)
- [Cross-account policy evaluation logic](./reference-policies-evaluation-logic-cross-account.md)
- [The difference between explicit and implicit denies](./reference-policies-evaluation-logic-accesspolicylanguage-interplay.md)
- [Reference](./README.md)
