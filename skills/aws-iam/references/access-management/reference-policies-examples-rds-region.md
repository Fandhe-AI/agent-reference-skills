---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_rds_region.html
---

# Amazon RDS: Allows full RDS database access within a specific Region

## Signature / Usage

This example shows how you might create an identity-based policy that allows full RDS database access within a specific Region. This policy grants the permissions necessary to complete this action programmatically from the AWS API or AWS CLI. To use this policy, replace the {{italicized placeholder text}} in the example policy with your own information. Then, follow the directions in [create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "rds:*",
            "Resource": ["arn:aws:rds:{{us-east-1}}:*:*"]
        },
        {
            "Effect": "Allow",
            "Action": ["rds:Describe*"],
            "Resource": ["*"]
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_rds_region.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_rds_region.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: the policy uses wildcard actions (`rds:*`, `rds:Describe*`); it is an intentionally broad official example, so review the granted actions before use.
- Caution: the second statement (`rds:Describe*`) uses `"Resource": "*"`; it is an intentionally broad official example. Narrow `Resource` only for actions that support resource-level permissions (check each action in the Service Authorization Reference); keep `"Resource": "*"` for actions that do not, in a separate statement if the rest is narrowed.

## Related

- [access-management](./README.md)
- [Amazon RDS: Allows restoring RDS databases, programmatically and in the console](./reference-policies-examples-rds-db-console.md)
- [Amazon EC2: Allows full EC2 access within a specific Region, programmatically and in the console](./reference-policies-examples-ec2-region.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
