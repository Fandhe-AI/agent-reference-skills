---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/transaction-example.html
---

# DynamoDB transactions example

## Signature / Usage

As an example of a situation in which Amazon DynamoDB transactions can be useful, consider this sample Java application for an online marketplace.

The application has three DynamoDB tables in the backend:

- `Customers` — This table stores details about the marketplace customers. Its primary key is a `CustomerId` unique identifier.
- `ProductCatalog` — This table stores details such as price and availability about the products for sale in the marketplace. Its primary key is a `ProductId` unique identifier.
- `Orders` — This table stores details about orders from the marketplace. Its primary key is an `OrderId` unique identifier.

### Making an order

The following code snippets illustrate how to use DynamoDB transactions to coordinate the multiple steps that are required to create and process an order. Using a single all-or-nothing operation ensures that if any part of the transaction fails, no actions in the transaction are run and no changes are made.

In this example, you set up an order from a customer whose `customerId` is `09e8e9c8-ec48`. You then run it as a single transaction using the following simple order-processing workflow:

1. Determine that the customer ID is valid.

1. Make sure that the product is `IN_STOCK`, and update the product status to `SOLD`.

1. Make sure that the order does not already exist, and create the order.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/transaction-apis-iam.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "dynamodb:ConditionCheckItem",
                "dynamodb:PutItem",
                "dynamodb:UpdateItem",
                "dynamodb:DeleteItem",
                "dynamodb:GetItem"
            ],
            "Resource": [
                "arn:aws:dynamodb:*:*:table/table04"
            ],
            "Condition": {
                "ForAnyValue:StringEquals": {
                    "dynamodb:EnclosingOperation": [
                        "TransactWriteItems",
                        "TransactGetItems"
                    ]
                }
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/transaction-example.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/transaction-example.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/transaction-apis-iam.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; relevant because the example workflow runs `TransactWriteItems` and `TransactGetItems`, and the borrowed IAM policy allows the underlying item actions only when the enclosing operation is one of those two.
- Omitted: the subsection "Reading the order details", whose only content is the sentence introducing a Java example ("The following example shows how to read the completed order transactionally across the `Orders` and `ProductCatalog` tables."); the Java code is dropped (see Dropped languages), so the sentence would refer to nothing. The borrowed IAM policy above is a permissions example for the transactional operations, not code that reads the order.

## Related

- [working-with-vector-indexes](./README.md)
- [transaction-apis](./transaction-apis.md)
- [transaction-apis-iam](./transaction-apis-iam.md)
