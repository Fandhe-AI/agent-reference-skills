---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/abac.html
---

# Attribute-based access control

## Signature / Usage

Attribute-based access control (ABAC) is an authorization strategy that defines permissions based on attributes. You can use IAM Identity Center to manage access to your AWS resources across multiple AWS accounts using user attributes that come from any IAM Identity Center identity source. In AWS, these attributes are called tags. Using user attributes as tags in AWS helps you simplify the process of creating fine-grained permissions in AWS and ensures that your workforce gets access only to the AWS resources with matching tags.

For example, you can assign developers Bob and Sally, who are from two different teams, to the same permission set in IAM Identity Center (or the same IAM role in account access manager) and then select the team name attribute for access control. When Bob and Sally sign in to their AWS accounts, IAM Identity Center sends their team name attribute in the AWS session so Bob and Sally can access AWS project resources only if their team name attribute matches the team name tag on the project resource. If Bob moves to Sally’s team in the future, you can modify his access by simply updating his team name attribute in the corporate directory. When Bob signs in next time, he will automatically get access to the project resources of his new team without requiring any permissions updates in AWS.

This approach also helps in reducing the number of distinct permissions you need to create and manage in IAM Identity Center as users associated with the same permission sets (or in account access manager as users associated with the same IAM role) can now have unique permissions based on their attributes. You can use these user attributes in IAM Identity Center permission sets (or IAM roles when using account access manager role assignments) and resource-based policies to implement ABAC to AWS resources and simplify permissions management at scale.

### Benefits

The following are additional benefits of using ABAC in IAM Identity Center.
- **ABAC requires fewer permission sets **– Because you do not have to create different policies for different job functions, you create fewer permission sets (or IAM roles when using account access manager). This reduces your permissions management complexity.
- **Using ABAC, teams can change and grow quickly **– Permissions for new resources are automatically granted based on attributes when resources are appropriately tagged upon creation.
- **Use employee attributes from your corporate directory with ABAC **– You can use existing employee attributes from any identity source configured in IAM Identity Center to make access control decisions in AWS.
- **Track who is accessing resources **– Security administrators can easily determine the identity of a session by reviewing the user attributes in AWS CloudTrail to track user activity in AWS.

For information about how to configure ABAC using the IAM Identity Center console, see [Attributes for access control](https://docs.aws.amazon.com/singlesignon/latest/userguide/attributesforaccesscontrol.html). For information about how to enable and configure ABAC using the IAM Identity Center APIs, see [CreateInstanceAccessControlAttributeConfiguration](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_CreateInstanceAccessControlAttributeConfiguration.html) in the *IAM Identity Center API Reference Guide*.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-abac-policies.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "ec2:DescribeInstances"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "ec2:StartInstances",
                "ec2:StopInstances"
            ],
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "ec2:ResourceTag/CostCenter": "${aws:PrincipalTag/CostCenter}"
                }
            }
        }
    ]
}
```

## Notes

<!-- markdownlint-disable-file MD037 -->

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/abac.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/abac.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-abac-policies.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed policy uses the `aws:PrincipalTag` condition key with an access control attribute, which relates to ABAC in IAM Identity Center.
- Caution: the borrowed policy allows `ec2:DescribeInstances` on `"Resource": "*"` and limits `ec2:StartInstances` and `ec2:StopInstances` through a tag condition; review the resources it applies to before real use.

## Related

- [identity-center-aws-account-access](./README.md)
- [Checklist: Configuring ABAC in AWS using IAM Identity Center](./abac-checklist.md)
- [Attributes for access control](./attributesforaccesscontrol.md)
