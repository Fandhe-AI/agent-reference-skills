---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_deny-except-bucket.html
---

# Amazon S3: Restrict management to a specific S3 bucket

## Signature / Usage

This example shows how you might create an identity-based policy that allows all Amazon S3 actions on a specific bucket and denies actions other than Amazon S3 actions on resources other than that bucket (`NotAction` with `NotResource`); it does not deny Amazon S3 actions, so S3 actions on other buckets that other policies (such as `AmazonS3FullAccess`) allow remain allowed. This policy grants permission to perform all Amazon S3 actions, but deny access to every AWS service except Amazon S3. See the following example. According to this policy, you can only access Amazon S3 actions that you can perform on an S3 bucket or S3 object resource. This policy grants the permissions necessary to complete this action programmatically from the AWS API or AWS CLI. To use this policy, replace the {{italicized placeholder text}} in the example policy with your own information. Then, follow the directions in [create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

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
- Corrected from the official docs: the source says "restricts management of an Amazon S3 bucket to that specific bucket"; the source's own policy (retrieved 2026-12-04) has a `Deny` with `NotAction: s3:*`, and [IAM JSON policy elements: NotAction](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_notaction.html) (retrieved 2026-12-04) states that `NotAction` "explicitly matches everything *except* the specified list of actions", so the `Deny` never matches an Amazon S3 action and does not restrict S3 access to other buckets granted by other policies.
- Caution: despite the official title and wording, this policy does not restrict S3 access to a single bucket. It allows `s3:*` on the named bucket, and its `Deny` (`NotAction: s3:*` with `NotResource` set to the bucket ARNs) denies only non-S3 actions on resources outside those ARNs; S3 actions are excluded from the deny, so it does not deny every action other than S3. If another policy (such as `AmazonS3FullAccess`) allows S3 actions on other buckets, those remain permitted, including reads, writes, and deletes. To block other buckets, add an explicit `Deny` for `s3:*` with `NotResource` set to the bucket ARNs.
- Caution: the `Deny` statement uses `NotAction` and `NotResource`, which the source marks with a warning as advanced policy elements; check the identities it is attached to before real use.

## Related

- [access-management](./README.md)
- [Grant read and write access to Amazon S3 bucket objects](./reference-policies-examples-s3-rw-bucket.md)
- [AWS: Denies access to AWS based on the requested Region](./reference-policies-examples-aws-deny-requested-region.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
