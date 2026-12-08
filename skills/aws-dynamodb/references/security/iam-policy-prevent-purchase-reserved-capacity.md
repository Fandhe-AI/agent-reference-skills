---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-prevent-purchase-reserved-capacity.html
---

# IAM policy to prevent the purchase of DynamoDB reserved capacity

## Signature / Usage

With Amazon DynamoDB reserved capacity, you pay a one-time, upfront fee and commit to paying for a minimum usage level at significant savings over a period of time. You can use the AWS Management Console to view and purchase reserved capacity. However, you might not want all of the users in your organization to be able to purchase reserved capacity. For more information about reserved capacity, see [Amazon DynamoDB pricing](https://aws.amazon.com/dynamodb/pricing).

DynamoDB provides the following API operations for controlling access to reserved capacity management:
- `dynamodb:DescribeReservedCapacity` – Returns the reserved capacity purchases that are currently in effect.
- `dynamodb:DescribeReservedCapacityOfferings` – Returns details about the reserved capacity plans that are currently offered by AWS.
- `dynamodb:PurchaseReservedCapacityOfferings` – Performs an actual purchase of reserved capacity.

The AWS Management Console uses these API actions to display reserved capacity information and make purchases. You cannot call these operations from an application program because they can be accessed only from the console. However, you can allow or deny access to these operations in an IAM permissions policy.

The following policy allows users to view reserved capacity purchases and offerings by using the AWS Management Console — but new purchases are denied.

### JSON

Adapted (not in the official docs): `Resource` is `"*"` and the Region restriction is expressed with the `aws:RequestedRegion` condition key, because the reserved capacity actions do not support resource-level permissions.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowReservedCapacityDescriptions",
            "Effect": "Allow",
            "Action": [
                "dynamodb:DescribeReservedCapacity",
                "dynamodb:DescribeReservedCapacityOfferings"
            ],
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "aws:RequestedRegion": "us-west-2"
                }
            }
        },
        {
            "Sid": "DenyReservedCapacityPurchases",
            "Effect": "Deny",
            "Action": "dynamodb:PurchaseReservedCapacityOfferings",
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "aws:RequestedRegion": "us-west-2"
                }
            }
        }
    ]
}
```

Note that this policy uses the wildcard character (\*) to allow describe permissions for all, and to deny the purchase of DynamoDB reserved capacity for all.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-prevent-purchase-reserved-capacity.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-prevent-purchase-reserved-capacity.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- The same content is published as https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-prevent-purchase-reserved-capacity.html; see ./iam-prevent-purchase-reserved-capacity.md.
- Adapted from the official docs: the source writes `"Resource": "arn:aws:dynamodb:us-west-2:123456789012:*"` in both statements; the reserved capacity actions (`DescribeReservedCapacity`, `DescribeReservedCapacityOfferings`, `PurchaseReservedCapacityOfferings`) support no resource types (see ../iam-actions/dynamodb.md), so an ARN `Resource` never matches and the Deny would not take effect. The example uses `"Resource": "*"` with an `aws:RequestedRegion` condition. Narrow the `Principal` and `Action` values before you use it.

## Related

- [IAM policy to prevent the purchase of DynamoDB reserved capacity](./iam-prevent-purchase-reserved-capacity.md)
- [Using identity-based policies with Amazon DynamoDB](./using-identity-based-policies.md)
- [IAM policy to grant read access for a DynamoDB stream only (not for the table)](./iam-policy-read-stream-only.md)
- [security](./README.md)
