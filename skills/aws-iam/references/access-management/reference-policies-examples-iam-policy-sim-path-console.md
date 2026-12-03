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
- Caution: the first statement uses `"Resource": "*"` (needed for `iam:GetPolicy` / `iam:GetUserPolicy`); it is an intentionally broad official example, so narrow `Resource` before using it outside a sandbox account.
- Caution: the JSON in the official example contains no simulation action such as `iam:SimulatePrincipalPolicy` or `iam:SimulateCustomPolicy`, so it does not by itself let the simulator run a simulation. Also, `iam:ListUsers` is scoped to the path-limited user ARN, but listing users is evaluated against `arn:aws:iam::*:user/*`, so the listing may fail. Add `iam:ListUsers` to a separate statement with a broad `Resource` for listing, and grant the simulation actions only for the path-limited user ARN (`arn:aws:iam::*:user/Department/Development/*`).

## Related

- [access-management](./README.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
- [IAM: Access the policy simulator API based on user path](./reference-policies-examples-iam-policy-sim-path.md)
- [IAM: Allows IAM users to self-manage an MFA device](./reference-policies-examples-iam-mfa-selfmanage.md)
