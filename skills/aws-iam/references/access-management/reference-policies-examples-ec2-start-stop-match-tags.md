---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2-start-stop-match-tags.html
---

# EC2: Start or stop instances based on matching principal and resource tags

## Signature / Usage

This example shows how you might create an identity-based policy that allows a principal to start or stop an Amazon EC2 instance when the instance's resource tag and the principal's tag have the same value for the tag key `CostCenter`. This policy grants the permissions necessary to complete this action programmatically from the AWS API or AWS CLI. To use this policy, replace the {{italicized placeholder text}} in the example policy with your own information. Then, follow the directions in [create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

> [!NOTE]
> As a best practice, attach policies with the `aws:PrincipalTag` condition key to IAM groups, for the case where some users might have the specified tag and some might not.

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": {
        "Effect": "Allow",
        "Action": [
            "ec2:startInstances",
            "ec2:stopInstances"
        ],
        "Resource": "*",
        "Condition": {"StringEquals": 
            {"aws:ResourceTag/CostCenter": "${aws:PrincipalTag/{{CostCenter}}}"}}
    }
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2-start-stop-match-tags.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2-start-stop-match-tags.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: a statement uses `"Resource": "*"`; it is an intentionally broad official example. Narrow `Resource` only for actions that support resource-level permissions (see the `iam-actions` pages); keep `"Resource": "*"` for actions that do not (for example `iam:GenerateCredentialReport`, `iam:GetCredentialReport`, `iam:ListUsers`), in a separate statement if the rest is narrowed.

## Related

- [access-management](./README.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
- [EC2: Start or stop instances based on tags](./reference-policies-examples-ec2-start-stop-tags.md)
- [Amazon EC2: Allows full EC2 access within a specific Region, programmatically and in the console](./reference-policies-examples-ec2-region.md)
