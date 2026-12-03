---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_dynamodb_items.html
---

# Amazon DynamoDB: Allows item-level access to DynamoDB based on an Amazon Cognito ID

## Signature / Usage

This example shows how you might create an identity-based policy that allows item-level access to the `MyTable` DynamoDB table based on an Amazon Cognito identity pool user ID. This policy grants the permissions necessary to complete this action programmatically from the AWS API or AWS CLI. To use this policy, replace the {{italicized placeholder text}} in the example policy with your own information. Then, follow the directions in [create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

To use this policy, you must structure your DynamoDB table so the Amazon Cognito identity pool user ID is the partition key. For more information, see [Creating a Table](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithTables.Basics.html#WorkingWithTables.Basics.CreateTable) in the *Amazon DynamoDB Developer Guide*.

To learn more about DynamoDB condition keys, see [Specifying Conditions: Using Condition Keys](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/specifying-conditions.html#FGAC_DDB.ConditionKeys) in the *Amazon DynamoDB Developer Guide*.

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "dynamodb:DeleteItem",
                "dynamodb:GetItem",
                "dynamodb:PutItem",
                "dynamodb:Query",
                "dynamodb:UpdateItem"
            ],
            "Resource": ["arn:aws:dynamodb:*:*:table/{{MyTable}}"],
            "Condition": {
                "ForAllValues:StringEquals": {
                    "dynamodb:LeadingKeys": ["${cognito-identity.amazonaws.com:sub}"]
                }
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_dynamodb_items.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_dynamodb_items.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
<!-- markdownlint-disable-next-line MD037 -->
- Corrected from the official docs: the source says "in the* Amazon DynamoDB Developer Guide*"; the space just inside the emphasis markers was moved outside (MD037).

## Related

- [access-management](./README.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
- [Amazon DynamoDB: Allows access to specific attributes](./reference-policies-examples-dynamodb-attributes.md)
- [Amazon EC2: Attach or detach Amazon EBS volumes to EC2 instances based on tags](./reference-policies-examples-ec2-ebs-owner.md)
