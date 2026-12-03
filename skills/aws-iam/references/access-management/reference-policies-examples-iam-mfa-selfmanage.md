---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_mfa-selfmanage.html
---

# IAM: Allows IAM users to self-manage an MFA device

## Signature / Usage

This example shows how you might create an identity-based policy that allows IAM users to self-manage their [multi-factor authentication (MFA)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html) device. This policy grants the permissions necessary to complete this action programmatically from the AWS API or AWS CLI.

> [!NOTE]
> If an IAM user with this policy is not MFA-authenticated, this policy denies access to all AWS actions except those necessary to authenticate using MFA. If you add these permissions for a user that is signed in to AWS, they might need to sign out and back in to see these changes.

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowListActions",
            "Effect": "Allow",
            "Action": [
                "iam:ListUsers",
                "iam:ListVirtualMFADevices"
            ],
            "Resource": "*"
        },
        {
            "Sid": "AllowUserToCreateVirtualMFADevice",
            "Effect": "Allow",
            "Action": [
                "iam:CreateVirtualMFADevice"
            ],
            "Resource": "arn:aws:iam::*:mfa/*"
        },
        {
            "Sid": "AllowUserToManageTheirOwnMFA",
            "Effect": "Allow",
            "Action": [
                "iam:EnableMFADevice",
                "iam:GetMFADevice",
                "iam:ListMFADevices",
                "iam:ResyncMFADevice"
            ],
            "Resource": "arn:aws:iam::*:user/${aws:username}"
        },
        {
            "Sid": "AllowUserToDeactivateTheirOwnMFAOnlyWhenUsingMFA",
            "Effect": "Allow",
            "Action": [
                "iam:DeactivateMFADevice"
            ],
            "Resource": [
                "arn:aws:iam::*:user/${aws:username}"
            ],
            "Condition": {
                "Bool": {
                    "aws:MultiFactorAuthPresent": "true"
                }
            }
        },
        {
            "Sid": "BlockMostAccessUnlessSignedInWithMFA",
            "Effect": "Deny",
            "NotAction": [
                "iam:CreateVirtualMFADevice",
                "iam:EnableMFADevice",
                "iam:ListMFADevices",
                "iam:ListUsers",
                "iam:ListVirtualMFADevices",
                "iam:ResyncMFADevice"
            ],
            "Resource": "*",
            "Condition": {
                "BoolIfExists": {
                    "aws:MultiFactorAuthPresent": "false"
                }
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_mfa-selfmanage.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_mfa-selfmanage.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: an `Allow` statement uses `"Resource": "*"`; it is an intentionally broad official example, so narrow the `Resource` of `Allow` statements before using it outside a sandbox account, except for `iam:ListUsers` and `iam:ListVirtualMFADevices` in `AllowListActions`: these two actions do not support resource-level permissions, so keep `"Resource": "*"` for them (narrowing it to an ARN makes the listing fail). Keep the `Resource` of `Deny` statements as broad as shown: narrowing a `Deny` shrinks what it blocks and weakens the enforcement (MFA / IP restriction).
- Caution: a `Deny` statement uses `NotAction`, which applies to every action not listed; it is an intentionally broad official example, so review the list before use.

## Related

- [access-management](./README.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
- [IAM: Access the policy simulator console based on user path](./reference-policies-examples-iam-policy-sim-path-console.md)
- [IAM: Allows IAM users to update their own credentials programmatically and in the console](./reference-policies-examples-iam-credentials-console.md)
