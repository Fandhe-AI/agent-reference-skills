---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_policy-sim-path-console.html
---

# IAM: Access the policy simulator console based on user path

## Signature / Usage

This example shows how you might create an identity-based policy that allows using the policy simulator console only for those users that have the path `Department/Development`. To use this policy, replace the {{italicized placeholder text}} in the example policy with your own information. Then, follow the directions in [create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Action": [
                "iam:GetPolicy",
                "iam:GetUserPolicy"
            ],
            "Effect": "Allow",
            "Resource": "*"
        },
        {
            "Action": [
                "iam:GetUser",
                "iam:ListAttachedUserPolicies",
                "iam:ListGroupsForUser",
                "iam:ListUserPolicies",
                "iam:ListUsers"
            ],
            "Effect": "Allow",
            "Resource": "arn:aws:iam::*:user/{{Department/Development}}/*"
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_policy-sim-path-console.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_policy-sim-path-console.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: the first statement uses `"Resource": "*"`; it is an intentionally broad official example. `iam:GetPolicy` supports the `policy` resource type and `iam:GetUserPolicy` supports the `user` resource type (see `iam-actions/iam-1.md`), so `GetPolicy` can be limited to the required policy ARNs and `GetUserPolicy` to the user ARNs under the target path, which keeps users outside the path from having their inline policies viewed. Narrow `Resource` only for actions that support resource-level permissions (see the `iam-actions` pages); keep `"Resource": "*"` for actions that do not (for example `iam:GenerateCredentialReport`, `iam:GetCredentialReport`, `iam:ListUsers`), in a separate statement if the rest is narrowed.
- Caution: the JSON in the official example contains no simulation action such as `iam:SimulatePrincipalPolicy` or `iam:SimulateCustomPolicy`, so it does not by itself let the simulator run a simulation. Only `iam:SimulatePrincipalPolicy` can be limited to the path-limited user ARN (`arn:aws:iam::*:user/Department/Development/*`). `iam:SimulateCustomPolicy` and `iam:ListUsers` do not support resource-level permissions (the `iam-actions` page for IAM lists no resource type for `SimulateCustomPolicy`), so they need `"Resource": "*"` in a separate statement; a user-ARN-scoped `iam:ListUsers` does not let the console list users.

## Related

- [access-management](./README.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
- [IAM: Access the policy simulator API based on user path](./reference-policies-examples-iam-policy-sim-path.md)
- [IAM: Allows IAM users to self-manage an MFA device](./reference-policies-examples-iam-mfa-selfmanage.md)
