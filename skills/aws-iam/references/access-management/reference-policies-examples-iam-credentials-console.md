---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_credentials_console.html
---

# IAM: Allows IAM users to update their own credentials programmatically and in the console

## Signature / Usage

This example shows how you might create an identity-based policy that allows IAM users to update their own access keys, signing certificates, service specific credentials, and passwords. This policy defines permissions for programmatic and console access.

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "iam:ListUsers",
                "iam:GetAccountPasswordPolicy"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "iam:*AccessKey*",
                "iam:ChangePassword",
                "iam:GetUser",
                "iam:*ServiceSpecificCredential*",
                "iam:*SigningCertificate*"
            ],
            "Resource": ["arn:aws:iam::*:user/${aws:username}"]
        }
    ]
}
```

To learn how a user can change their own password in the console, see [How an IAM user changes their own password](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_user-change-own.html).

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_credentials_console.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_credentials_console.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: a statement uses `"Resource": "*"`; it is an intentionally broad official example. Narrow `Resource` only for actions that support resource-level permissions (see the `iam-actions` pages); keep `"Resource": "*"` for actions that do not (for example `iam:GenerateCredentialReport`, `iam:GetCredentialReport`, `iam:ListUsers`), in a separate statement if the rest is narrowed.
- Caution: the policy uses wildcard actions (`iam:*AccessKey*`, `iam:*ServiceSpecificCredential*`, `iam:*SigningCertificate*`); it is an intentionally broad official example, so review the granted actions before use.

## Related

- [access-management](./README.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
- [IAM: Allows IAM users to self-manage an MFA device](./reference-policies-examples-iam-mfa-selfmanage.md)
- [IAM: View service last accessed information for an AWS Organizations policy](./reference-policies-examples-iam-service-accessed-data-orgs.md)
