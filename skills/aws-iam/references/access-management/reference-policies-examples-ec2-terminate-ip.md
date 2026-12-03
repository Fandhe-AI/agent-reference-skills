---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_terminate-ip.html
---

# Amazon EC2: Limits terminating EC2 instances to an IP address range

## Signature / Usage

This example shows how you might create an identity-based policy that limits EC2 instances by allowing the action, but explicitly denying access when the request comes from outside the specified IP range. The policy is useful when the IP addresses for your company are within the specified ranges. This policy grants the permissions necessary to complete this action programmatically from the AWS API or AWS CLI. To use this policy, replace the {{italicized placeholder text}} in the example policy with your own information. Then, follow the directions in [create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

If this policy is used in combination with other policies that allow the `ec2:TerminateInstances` action (such as the [AmazonEC2FullAccess](https://console.aws.amazon.com/iam/home#policies/arn:aws:iam::aws:policy/AmazonEC2FullAccess) AWS managed policy), then access is denied. This is because an explicit deny statement takes precedence over allow statements. For more information, see [How AWS enforcement code logic evaluates requests to allow or deny access](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html).

> [!IMPORTANT]
> The `aws:SourceIp` condition key denies access to an AWS service, such as AWS CloudFormation, that makes calls on your behalf. For more information about using the `aws:SourceIp` condition key, see [AWS global condition context keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html).

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": ["ec2:TerminateInstances"],
            "Resource": ["*"]
        },
        {
            "Effect": "Deny",
            "Action": ["ec2:TerminateInstances"],
            "Condition": {
                "NotIpAddress": {
                    "aws:SourceIp": [
                        "{{192.0.2.0/24}}",
                        "{{203.0.113.0/24}}"
                    ]
                }
            },
            "Resource": ["*"]
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_terminate-ip.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_terminate-ip.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Corrected from the official docs: the official text above says that access is denied when this policy is combined with other policies that allow `ec2:TerminateInstances`. Under IAM policy evaluation the explicit `Deny` matches only when the `NotIpAddress` condition is met, so requests from outside the listed IP ranges are denied even if another policy allows them, while requests from inside the ranges remain allowed (retrieved 2026-12-04; see the evaluation logic page linked above).
- Caution: an `Allow` statement uses `"Resource": "*"`; it is an intentionally broad official example, so narrow the `Resource` of `Allow` statements before using it outside a sandbox account, but only for actions that support resource-level permissions (see the `iam-actions` pages). Keep `"Resource": "*"` in a separate statement for actions that do not support it (for example `ec2:DescribeInstances`). Keep the `Resource` of `Deny` statements as broad as shown: narrowing a `Deny` shrinks what it blocks and weakens the enforcement (MFA / IP restriction).

## Related

- [access-management](./README.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
- [Amazon EC2: Requires MFA (GetSessionToken) for specific EC2 operations](./reference-policies-examples-ec2-require-mfa.md)
