---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_dynamodb_specific-table.html
---

# Amazon DynamoDB: Allows access to a specific table

## Signature / Usage

This example shows how you might create an identity-based policy that allows the actions listed below on the `MyTable` DynamoDB table. This policy grants the permissions necessary to complete this action programmatically from the AWS API or AWS CLI. To use this policy, replace the {{italicized placeholder text}} in the example policy with your own information. Then, follow the directions in [create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

> [!IMPORTANT]
> This policy allows the DynamoDB actions listed in the policy on the specified table. To review these actions, see [DynamoDB API Permissions: Actions, Resources, and Conditions Reference](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/api-permissions-reference.html) in the *Amazon DynamoDB Developer Guide*. You could provide the same permissions by listing each individual action. However, if you use the wildcard (`*`) in the `Action` element, such as `"dynamodb:List*"`, then you don't have to update your policy if DynamoDB adds a new List action. 

The `SpecificTable` statement allows its actions only on the DynamoDB table with the specified name; the `ListAndDescribe` statement uses `"Resource": "*"` and is not limited to that table (see Notes). To allow your users `Read` access to everything in DynamoDB, you can also attach the [AmazonDynamoDBReadOnlyAccess](https://console.aws.amazon.com/iam/home#policies/arn:aws:iam::aws:policy/AmazonDynamoDBReadOnlyAccess) AWS managed policy.

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ListAndDescribe",
            "Effect": "Allow",
            "Action": [
                "dynamodb:List*",
                "dynamodb:DescribeReservedCapacity*",
                "dynamodb:DescribeLimits",
                "dynamodb:DescribeTimeToLive"
            ],
            "Resource": "*"
        },
        {
            "Sid": "SpecificTable",
            "Effect": "Allow",
            "Action": [
                "dynamodb:BatchGet*",
                "dynamodb:DescribeStream",
                "dynamodb:DescribeTable",
                "dynamodb:Get*",
                "dynamodb:Query",
                "dynamodb:Scan",
                "dynamodb:BatchWrite*",
                "dynamodb:CreateTable",
                "dynamodb:Delete*",
                "dynamodb:Update*",
                "dynamodb:PutItem"
            ],
            "Resource": "arn:aws:dynamodb:*:*:table/{{MyTable}}"
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_dynamodb_specific-table.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_dynamodb_specific-table.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
<!-- markdownlint-disable-next-line MD037 -->
- Corrected from the official docs: the source says "all actions that can be performed on a DynamoDB table. To review these actions, see [DynamoDB API Permissions: Actions, Resources, and Conditions Reference](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/api-permissions-reference.html) in the* Amazon"; the policy allows only the DynamoDB actions listed in it (see the lines below), and the space just inside the emphasis markers was moved outside (MD037).
- Corrected from the official docs: `"Resource": "*"` in `ListAndDescribe` is kept, but not every action there lacks resource-level permissions. `ListTables`, `DescribeReservedCapacity*` and `DescribeLimits` do not support resource-level permissions, whereas `DescribeTimeToLive` supports table resources and `ListTagsOfResource` (matched by `List*`) supports table and stream resources. Because the statement uses `*`, those two actions are allowed on all tables (and streams), not only `MyTable`; to restrict them, move them to a statement whose `Resource` is the table ARN. Check the `aws-dynamodb` skill's `references/iam-actions/dynamodb.md`.
- Corrected from the official docs: the source says "This policy allows actions only on DynamoDB tables that exist with the specified name"; only the `SpecificTable` statement is limited to that table, and the `ListAndDescribe` statement uses `"Resource": "*"` (see the previous line).
- The `SpecificTable` statement limits its actions to `MyTable`; the `ListAndDescribe` statement is not limited to it.
- Corrected from the official docs: the source says "full access to"; the policy does not allow every table action. The listed actions do not include `dynamodb:TagResource` / `dynamodb:UntagResource` and similar; and `dynamodb:DescribeStream` / `dynamodb:Get*` (`GetRecords`, `GetShardIterator`) act on stream ARNs (`arn:aws:dynamodb:*:*:table/{{MyTable}}/stream/*`), so the table ARN alone does not grant them. Check the DynamoDB actions table in the Service Authorization Reference (see the `aws-dynamodb` skill).

## Related

- [access-management](./README.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
- [AWS Data Pipeline: Denies access to DataPipeline pipelines that a user did not create](./reference-policies-examples-datapipeline-not-owned.md)
- [Amazon DynamoDB: Allows access to specific attributes](./reference-policies-examples-dynamodb-attributes.md)
