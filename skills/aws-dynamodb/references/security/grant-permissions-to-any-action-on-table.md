---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/grant-permissions-to-any-action-on-table.html
---

# IAM policy to grant permissions to all DynamoDB actions on a table

## Signature / Usage

The following policy grants permissions for *all* DynamoDB actions on a table called `Books`. The resource ARN specified in the `Resource` identifies a table in a specific AWS Region. If you replace the table name `Books` in the `Resource` ARN with a wildcard character (\*), *all* DynamoDB actions are allowed on *all* tables in the account. Carefully consider the possible security implications before using a wildcard character on this or any IAM policy.

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllAPIActionsOnBooks",
            "Effect": "Allow",
            "Action": "dynamodb:*",
            "Resource": "arn:aws:dynamodb:us-west-2:123456789012:table/Books"
        }
    ]
}
```

> [!NOTE]
> This is an example of using a wildcard character (\*) to allow *all* actions, including administration, data operations, and monitoring. Instead, it is a best practice to explicitly specify each action to be granted and only what that user, role, or group needs.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/grant-permissions-to-any-action-on-table.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/grant-permissions-to-any-action-on-table.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Caution: the policy in this page uses `"Action": "dynamodb:*"` on the `Books` table (all actions that apply to the table); the source gives it as an intentionally broad example. Narrow the `Resource`, `Principal` and `Action` values before you use it.
- Corrected from the official docs: the source says "data operations, monitoring, and purchase of DynamoDB reserved capacity"; the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_dynamodb.html, retrieved 2026-12-01; see ../iam-actions/dynamodb.md) lists no resource types for `dynamodb:PurchaseReservedCapacityOfferings`, and https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_policies.html (retrieved 2026-12-02) states that such an action "is not granted" by a statement that names a specific resource, so this table-scoped policy does not allow the purchase of reserved capacity.

## Related

- [Using identity-based policies with Amazon DynamoDB](./using-identity-based-policies.md)
- [IAM policy to grant read-only permissions on items in a DynamoDB table](./read-only-permissions-on-table-items.md)
- [IAM policy to grant access to a specific DynamoDB table and its indexes](./iam-policy-specific-table-indexes.md)
- [security](./README.md)
