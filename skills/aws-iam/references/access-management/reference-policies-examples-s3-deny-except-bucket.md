---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_deny-except-bucket.html
---

# Amazon S3: Allow a specific S3 bucket and deny non-S3 actions (official title: Restrict management to a specific S3 bucket)

## Signature / Usage

> [!CAUTION]
> Despite the official title and the sentence below, this policy does not limit S3 access to a single bucket. It allows `s3:*` on the named bucket and denies non-S3 actions. S3 permissions granted by other policies (such as `AmazonS3FullAccess`) on other buckets are not restricted by it.

This example shows how you might create an identity-based policy that restricts management of an Amazon S3 bucket to that specific bucket. This policy grants permission to perform all Amazon S3 actions, but deny access to every AWS service except Amazon S3. See the following example. According to this policy, you can only access Amazon S3 actions that you can perform on an S3 bucket or S3 object resource. This policy grants the permissions necessary to complete this action programmatically from the AWS API or AWS CLI. To use this policy, replace the {{italicized placeholder text}} in the example policy with your own information. Then, follow the directions in [create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

If this policy is used in combination with other policies (such as the [AmazonS3FullAccess](https://console.aws.amazon.com/iam/home#policies/arn:aws:iam::aws:policy/AmazonS3FullAccess) or [AmazonEC2FullAccess](https://console.aws.amazon.com/iam/home#policies/arn:aws:iam::aws:policy/AmazonEC2FullAccess) AWS managed policies) that allow actions denied by this policy, then access is denied. This is because an explicit deny statement takes precedence over allow statements. For more information, see [How AWS enforcement code logic evaluates requests to allow or deny access](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html).

> [!WARNING]
> [`NotAction`](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_notaction.html) and [`NotResource`](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_notresource.html) are advanced policy elements that must be used with care. This policy denies access to every AWS service except Amazon S3. If you attach this policy to a user, any other policies that grant permissions to other services are ignored and access is denied.

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "s3:*",
            "Resource": [
                "arn:aws:s3:::{{bucket-name}}",
                "arn:aws:s3:::{{bucket-name}}/*"
            ]
        },
        {
            "Effect": "Deny",
            "NotAction": "s3:*",
            "NotResource": [
                "arn:aws:s3:::{{bucket-name}}",
                "arn:aws:s3:::{{bucket-name}}/*"
            ]
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_deny-except-bucket.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_deny-except-bucket.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: the policy uses wildcard actions (`s3:*`); it is an intentionally broad official example, so review the granted actions before use.
- Caution: this policy does not restrict the principal to a single bucket. The `Deny` statement's `NotAction: s3:*` excludes all S3 actions from the deny, so S3 actions on other buckets are not denied by it. What it does is allow `s3:*` on the named bucket and deny non-S3 actions (outside the named bucket's ARNs). If another policy (such as `AmazonS3FullAccess`) allows S3 actions on other buckets, those remain permitted, including reads, writes, and deletes. To block other buckets, add an explicit `Deny` for `s3:*` with `NotResource` set to the bucket ARNs.
- Caution: the `Deny` statement uses `NotAction` and `NotResource`, which the source marks with a warning as advanced policy elements; check the identities it is attached to before real use.

## Related

- [access-management](./README.md)
- [Grant read and write access to Amazon S3 bucket objects](./reference-policies-examples-s3-rw-bucket.md)
- [AWS: Denies access to AWS based on the requested Region](./reference-policies-examples-aws-deny-requested-region.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
