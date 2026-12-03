---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_mfa-dates.html
---

# AWS: Allows specific access using MFA within specific dates

## Signature / Usage

This example shows how you might create an identity-based policy that uses multiple conditions, which are evaluated using a logical `AND`. It allows full access to the service named `SERVICE-NAME-1`, and access to the `ACTION-NAME-A` and `ACTION-NAME-B` actions in the service named `SERVICE-NAME-2`. These actions are allowed only when the user is authenticated using [multifactor authentication (MFA)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html). Access is restricted to actions that occur between July 1, 2017 and December 31, 2017 (UTC), inclusive. This policy grants the permissions necessary to complete this action programmatically from the AWS API or AWS CLI. To use this policy, replace the {{italicized placeholder text}} in the example policy with your own information. Then, follow the directions in [create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

To learn about using multiple conditions within the `Condition` block of an IAM policy, see [Multiple values in a condition](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition.html#Condition-multiple-conditions).

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": {
        "Effect": "Allow",
        "Action": [
            "{{service-prefix-1}}:*",
            "{{service-prefix-2}}:{{action-name-a}}",
            "{{service-prefix-2}}:{{action-name-b}}"
        ],
        "Resource": "*",
        "Condition": {
            "Bool": {"aws:MultiFactorAuthPresent": true},
            "DateGreaterThan": {"aws:CurrentTime": "2017-07-01T00:00:00Z"},
            "DateLessThan": {"aws:CurrentTime": "2017-12-31T23:59:59Z"}
        }
    }
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_mfa-dates.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_mfa-dates.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: the `Allow` statement uses `"Resource": "*"`; it is an intentionally broad official example. Narrow `Resource` only for actions that support resource-level permissions (see the `iam-actions` pages); keep `"Resource": "*"` for actions that do not (for example `iam:GenerateCredentialReport`, `iam:GetCredentialReport`, `iam:ListUsers`), in a separate statement if the rest is narrowed.

## Related

- [access-management](./README.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
- [AWS: Allows MFA-authenticated IAM users to manage their own credentials on the Security credentials page](./reference-policies-examples-aws-my-sec-creds-self-manage.md)
- [AWS: Allows IAM users to manage their own credentials on the Security credentials page](./reference-policies-examples-aws-my-sec-creds-self-manage-no-mfa.md)
