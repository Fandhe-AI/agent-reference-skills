---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage.html
---

# Manage IAM policies

## Signature / Usage

IAM gives you the tools to create and manage all types of IAM policies (managed policies and inline policies). To add permissions to an IAM identity (IAM user, group, or role), you create a policy, validate the policy, and then attach the policy to the identity. You can attach multiple policies to an identity, and each policy can contain multiple permissions.

### Additional resources

The following resources can help you learn more about AWS policies.
- For more information about the different types of IAM policies, see [Policies and permissions in AWS Identity and Access Management](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html).
- For general information about using policies within IAM, see [Access management for AWS resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html).
- For information about how to use IAM Access Analyzer to generate an IAM policy that is based on access activity for an entity, see [IAM Access Analyzer policy generation](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-generation.html).
- For information about how permissions are evaluated when multiple policies are in effect for a given IAM identity, see [Policy evaluation logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html).
- The number and size of IAM resources in an AWS account are limited. For more information, see [IAM and AWS STS quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html).

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-versioning.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Deny",
            "Action": [
                "iam:CreatePolicyVersion",
                "iam:SetDefaultPolicyVersion"
            ],
            "Resource": "arn:aws:iam::*:policy/{{POLICY-NAME}}"
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-versioning.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; a `Deny` policy for `iam:CreatePolicyVersion` and `iam:SetDefaultPolicyVersion` on one customer managed policy, the permissions that control changes to a managed policy. The `Resource` is a policy ARN pattern with a placeholder.

## Related

- [access-management](./README.md)
- [Policies and permissions in AWS Identity and Access Management](./access-policies.md)
- [Managed policies and inline policies](./access-policies-managed-vs-inline.md)
- [Create IAM policies (console)](./access-policies-create-console.md)
- [IAM policy testing with the IAM policy simulator](./access-policies-testing-policies.md)
- [Adding and removing IAM identity permissions](./access-policies-manage-attach-detach.md)
- [Versioning IAM policies](./access-policies-managed-versioning.md)
- [Edit IAM policies (console)](./access-policies-manage-edit-console.md)
