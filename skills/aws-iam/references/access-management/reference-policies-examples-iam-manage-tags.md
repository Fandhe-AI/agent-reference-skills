---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam-manage-tags.html
---

# IAM: Manage a specific tag

## Signature / Usage

This example shows how you might create an identity-based policy that allows adding and removing the IAM tag with the tag key `Department` from IAM entities (users and roles). This policy does not limit the value of the `Department` tag. This policy grants the permissions necessary to complete this action programmatically from the AWS API or AWS CLI. To use this policy, replace the {{italicized placeholder text}} in the example policy with your own information. Then, follow the directions in [create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": {
        "Effect": "Allow",
        "Action": [
            "iam:TagUser",
            "iam:TagRole",
            "iam:UntagUser",
            "iam:UntagRole"

        ],
        "Resource": "*",
        "Condition": {"ForAllValues:StringEquals": {"aws:TagKeys": "{{Department}}"}}
    }
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam-manage-tags.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam-manage-tags.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: a statement uses `"Resource": "*"`; it is an intentionally broad official example. Narrow `Resource` only for actions that support resource-level permissions (see the `iam-actions` pages); keep `"Resource": "*"` for actions that do not (for example `iam:GenerateCredentialReport`, `iam:GetCredentialReport`, `iam:ListUsers`), in a separate statement if the rest is narrowed.

## Related

- [access-management](./README.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
- [IAM: Allows managing a group's membership programmatically and in the console](./reference-policies-examples-iam-manage-group-membership.md)
- [IAM: Pass an IAM role to a specific AWS service](./reference-policies-examples-iam-passrole-service.md)
