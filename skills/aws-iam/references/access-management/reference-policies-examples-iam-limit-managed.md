---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_limit-managed.html
---

# IAM: Limits managed policies that can be applied to an IAM user, group, or role

## Signature / Usage

This example shows how you might create an identity-based policy that limits customer managed and AWS managed policies that can be applied to an IAM user, group, or role. This policy grants the permissions necessary to complete this action programmatically from the AWS API or AWS CLI. To use this policy, replace the {{italicized placeholder text}} in the example policy with your own information. Then, follow the directions in [create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": {
        "Effect": "Allow",
        "Action": [
            "iam:AttachUserPolicy",
            "iam:DetachUserPolicy"
        ],
        "Resource": "*",
        "Condition": {
            "ArnEquals": {
                "iam:PolicyARN": [
                    "arn:aws:iam::*:policy/{{policy-name-1}}",
                    "arn:aws:iam::*:policy/{{policy-name-2}}"
                ]
            }
        }
    }
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_limit-managed.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_limit-managed.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: a statement uses `"Resource": "*"`; it is an intentionally broad official example. Narrow `Resource` only for actions that support resource-level permissions (see the `iam-actions` pages); keep `"Resource": "*"` for actions that do not (for example `iam:GenerateCredentialReport`, `iam:GetCredentialReport`, `iam:ListUsers`), in a separate statement if the rest is narrowed.
- Caution: the policy applies only to `AttachUserPolicy` / `DetachUserPolicy`, that is to IAM users; group and role actions (`AttachGroupPolicy`, `AttachRolePolicy`, etc.) are not covered despite the title. It is an `Allow` and is not a boundary: other policies that allow these actions without the `iam:PolicyARN` condition still grant them. Use a `Deny` or a permissions boundary to restrict.

## Related

- [access-management](./README.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
- [IAM: View service last accessed information for an AWS Organizations policy](./reference-policies-examples-iam-service-accessed-data-orgs.md)
