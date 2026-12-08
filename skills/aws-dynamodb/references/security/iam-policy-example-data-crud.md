---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-example-data-crud.html
---

# IAM policy to read, write, update, and delete access on a DynamoDB table

## Signature / Usage

Use this policy if you need to allow your application to create, read, update, and delete data in Amazon DynamoDB tables, indexes, and streams. Substitute the AWS Region name, your account ID, and the table name or wildcard character (\*) where appropriate.

### JSON

Adapted (not in the official docs): `dynamodb:DescribeLimits` and `dynamodb:ListStreams` do not support resource-level permissions, so they are in one statement with `"Resource": "*"`.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "DynamoDBIndexAndStreamAccess",
            "Effect": "Allow",
            "Action": [
                "dynamodb:GetShardIterator",
                "dynamodb:Scan",
                "dynamodb:Query",
                "dynamodb:DescribeStream",
                "dynamodb:GetRecords"
            ],
            "Resource": [
                "arn:aws:dynamodb:us-west-2:123456789012:table/Books/index/*",
                "arn:aws:dynamodb:us-west-2:123456789012:table/Books/stream/*"
            ]
        },
        {
            "Sid": "DynamoDBTableAccess",
            "Effect": "Allow",
            "Action": [
                "dynamodb:BatchGetItem",
                "dynamodb:BatchWriteItem",
                "dynamodb:ConditionCheckItem",
                "dynamodb:PutItem",
                "dynamodb:DescribeTable",
                "dynamodb:DeleteItem",
                "dynamodb:GetItem",
                "dynamodb:Scan",
                "dynamodb:Query",
                "dynamodb:UpdateItem"
            ],
            "Resource": "arn:aws:dynamodb:us-west-2:123456789012:table/Books"
        },
        {
            "Sid": "DynamoDBAccountLevelActionsAccess",
            "Effect": "Allow",
            "Action": [
                "dynamodb:DescribeLimits",
                "dynamodb:ListStreams"
            ],
            "Resource": "*"
        }
    ]
}
```

To expand this policy to cover all DynamoDB tables in all AWS Regions for this account, use a wildcard (\*) for the Region and table name. For example:

```json
"Resource":[
                "arn:aws:dynamodb:*:123456789012:table/*",
                "arn:aws:dynamodb:*:123456789012:table/*/index/*"
                ]
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-example-data-crud.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-example-data-crud.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Caution: the policy in this page uses a wildcard Region and `table/*` in the second `Resource` example; the source gives it as an intentionally broad example. Narrow the `Resource`, `Principal` and `Action` values before you use it.
- Adapted from the official docs: the source lists `dynamodb:ListStreams` in the index/stream statement and scopes `dynamodb:DescribeLimits` to the table and index ARNs; neither action supports resource types (see ../iam-actions/dynamodb.md), so a resource-scoped statement never matches them. Both are in a separate `"Resource": "*"` statement.

## Related

- [Using identity-based policies with Amazon DynamoDB](./using-identity-based-policies.md)
- [IAM policy to grant access to a specific DynamoDB table and its indexes](./iam-policy-specific-table-indexes.md)
- [IAM policy to separate DynamoDB environments in the same AWS account](./iam-policy-separate-environments.md)
- [security](./README.md)
