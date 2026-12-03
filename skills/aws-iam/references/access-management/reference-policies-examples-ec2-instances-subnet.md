---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_instances-subnet.html
---

# Amazon EC2: Allows launching EC2 instances in a specific subnet, programmatically and in the console

## Signature / Usage

This example shows how you might create an identity-based policy that allows listing information for all EC2 objects and launching EC2 instances in a specific subnet. This policy defines permissions for programmatic and console access. To use this policy, replace the {{italicized placeholder text}} in the example policy with your own information. Then, follow the directions in [create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "ec2:Describe*",
                "ec2:GetConsole*"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": "ec2:RunInstances",
            "Resource": [
                "arn:aws:ec2:{{*}}:{{*}}:subnet/subnet-{{subnet-id}}",
                "arn:aws:ec2:{{*}}:{{*}}:network-interface/*",
                "arn:aws:ec2:{{*}}:{{*}}:instance/*",
                "arn:aws:ec2:{{*}}:{{*}}:volume/*",
                "arn:aws:ec2:{{*}}::image/ami-*",
                "arn:aws:ec2:{{*}}:{{*}}:key-pair/*",
                "arn:aws:ec2:{{*}}:{{*}}:security-group/*"
            ]
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_instances-subnet.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_instances-subnet.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: a statement uses `"Resource": "*"`; it is an intentionally broad official example. Narrow `Resource` only for actions that support resource-level permissions (see the `iam-actions` pages); keep `"Resource": "*"` for actions that do not (for example `iam:GenerateCredentialReport`, `iam:GetCredentialReport`, `iam:ListUsers`), in a separate statement if the rest is narrowed.

## Related

- [access-management](./README.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
- [Amazon EC2: Allows managing EC2 security groups with a specific tag key-value pair programmatically and in the console](./reference-policies-examples-ec2-securitygroups-vpc.md)
