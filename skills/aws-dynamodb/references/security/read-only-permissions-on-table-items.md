---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/read-only-permissions-on-table-items.html
---

# IAM policy to grant read-only permissions on items in a DynamoDB table

## Signature / Usage

The following permissions policy grants permissions for the `GetItem`, `BatchGetItem`, `Scan`, `Query`, and `ConditionCheckItem` DynamoDB actions only, and as a result, sets read-only access on the `Books` table.

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ReadOnlyAPIActionsOnBooks",
            "Effect": "Allow",
            "Action": [
                "dynamodb:GetItem",
                "dynamodb:BatchGetItem",
                "dynamodb:Scan",
                "dynamodb:Query",
                "dynamodb:ConditionCheckItem"
            ],
            "Resource": "arn:aws:dynamodb:us-west-2:123456789012:table/Books"
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/read-only-permissions-on-table-items.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/read-only-permissions-on-table-items.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)

## Related

- [Using identity-based policies with Amazon DynamoDB](./using-identity-based-policies.md)
- [IAM policy to grant permissions to all DynamoDB actions on a table](./grant-permissions-to-any-action-on-table.md)
- [IAM policy to grant access to a specific DynamoDB table and its indexes](./iam-policy-specific-table-indexes.md)
- [security](./README.md)
