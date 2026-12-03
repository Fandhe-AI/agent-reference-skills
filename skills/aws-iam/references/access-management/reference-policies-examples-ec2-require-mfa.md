---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_require-mfa.html
---

# Amazon EC2: Requires MFA (GetSessionToken) for specific EC2 operations

## Signature / Usage

This example shows how you might create an identity-based policy that allows full access to all AWS API operations in Amazon EC2. However, it explicitly denies access to `StopInstances` and `TerminateInstances` API operations if the user is not authenticated using [multi-factor authentication (MFA)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html). To do this programmatically, the user must include optional `SerialNumber` and `TokenCode` values while calling the `GetSessionToken` operation. This operation returns temporary credentials that were authenticated using MFA. To learn more about GetSessionToken, see [Requesting credentials for users in untrusted environments](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html#api_getsessiontoken).

What does this policy do?

- The `AllowAllActionsForEC2` statement allows all Amazon EC2 actions.

- The `DenyStopAndTerminateWhenMFAIsNotPresent` statement denies the `StopInstances` and `TerminateInstances` actions when the MFA context is missing. This means that the actions are denied when the multi-factor authentication context is missing (meaning MFA was not used). A deny overrides the allow.

> [!NOTE]
> The condition check for `MultiFactorAuthPresent` in the `Deny` statement should not be a `{"Bool":{"aws:MultiFactorAuthPresent":false}}` because that key is not present and cannot be evaluated when MFA is not used. So instead, use the `BoolIfExists` check to see whether the key is present before checking the value. For more information, see [...IfExists condition operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_IfExists).

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowAllActionsForEC2",
            "Effect": "Allow",
            "Action": "ec2:*",
            "Resource": "*"
        },
        {
            "Sid": "DenyStopAndTerminateWhenMFAIsNotPresent",
            "Effect": "Deny",
            "Action": [
                "ec2:StopInstances",
                "ec2:TerminateInstances"
            ],
            "Resource": "*",
            "Condition": {
                "BoolIfExists": {"aws:MultiFactorAuthPresent": false}
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_require-mfa.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_require-mfa.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: an `Allow` statement uses `"Resource": "*"`; it is an intentionally broad official example, so narrow the `Resource` of `Allow` statements before using it outside a sandbox account, but only for actions that support resource-level permissions (see the `iam-actions` pages). The Allow uses `ec2:*`, which includes actions such as `ec2:DescribeInstances` that need `"Resource": "*"`; keep those in a separate statement with `"Resource": "*"`. Keep the `Resource` of `Deny` statements as broad as shown: narrowing a `Deny` shrinks what it blocks and weakens the enforcement (MFA / IP restriction).
- Caution: the policy uses wildcard actions (`ec2:*`); it is an intentionally broad official example, so review the granted actions before use.

## Related

- [access-management](./README.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
- [Amazon EC2: Allows starting or stopping an EC2 instance and modifying a security group, programmatically and in the console](./reference-policies-examples-ec2-instance-securitygroup.md)
- [Amazon EC2: Limits terminating EC2 instances to an IP address range](./reference-policies-examples-ec2-terminate-ip.md)
