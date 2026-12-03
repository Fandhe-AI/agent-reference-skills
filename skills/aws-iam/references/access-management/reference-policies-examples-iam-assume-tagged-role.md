---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam-assume-tagged-role.html
---

# IAM: Assume roles that have a specific tag

## Signature / Usage

This example shows how you might create an identity-based policy that allows an IAM user to assume roles with the tag key-value pair `Project = ExampleCorpABC`. This policy grants the permissions necessary to complete this action programmatically from the AWS API or AWS CLI. To use this policy, replace the {{italicized placeholder text}} in the example policy with your own information. Then, follow the directions in [create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

If a role with this tag exists in the same account as the user, then the user can assume that role. If a role with this tag exists in an account other than the user's, it requires additional permissions. The cross-account role's trust policy must also allow the user or all members of the user's account to assume the role. For information about using roles for cross-account access, see [Access for an IAM user in another AWS account that you own](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_aws-accounts.html).

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AssumeTaggedRole",
            "Effect": "Allow",
            "Action": "sts:AssumeRole",
            "Resource": "*",
            "Condition": {
                "StringEquals": {"iam:ResourceTag/{{Project}}": "{{ExampleCorpABC}}"}
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam-assume-tagged-role.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam-assume-tagged-role.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: a statement uses `"Resource": "*"`; it is an intentionally broad official example. Narrow `Resource` only for actions that support resource-level permissions (see the `iam-actions` pages); keep `"Resource": "*"` for actions that do not (for example `iam:GenerateCredentialReport`, `iam:GetCredentialReport`, `iam:ListUsers`), in a separate statement if the rest is narrowed.
- Caution: an identity-based `Allow` on `sts:AssumeRole` is not sufficient on its own. The target role's trust policy must also trust the calling principal. In the same account, the trust policy must name the user or the account (an account principal delegates to identity-based policies). In a cross-account case, the trust policy must trust the calling account or principal and the caller's identity-based policy must also allow the action.

## Related

- [access-management](./README.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
- [IAM: Access the policy simulator console](./reference-policies-examples-iam-policy-sim-console.md)
- [IAM: Allows and denies access to multiple services programmatically and in the console](./reference-policies-examples-iam-multiple-services-console.md)
