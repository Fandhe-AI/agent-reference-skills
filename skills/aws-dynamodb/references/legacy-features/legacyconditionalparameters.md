---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.html
---

# Legacy DynamoDB conditional parameters

## Signature / Usage

This document provides an overview of legacy conditional parameters in DynamoDB and recommends using the new expression parameters instead. It covers details on parameters like AttributesToGet, AttributeUpdates, ConditionalOperator, Expected, KeyConditions, QueryFilter, and ScanFilter, and provides examples of how to use the new expression parameters as replacements.

> [!IMPORTANT]
> We recommend that you use the new expression parameters instead of these legacy parameters whenever possible. For more information, see [Using expressions in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.html).
> Additionally, DynamoDB does not allow mixing legacy conditional parameters and expression parameters in a single call. For example, calling the `Query` operation with `AttributesToGet` and `KeyConditionExpression` will result in an error.

The following table shows the DynamoDB API operations that still support these legacy parameters, and which expression parameter to use instead. This table can be helpful if you are considering updating your applications so that they use expression parameters instead.

- **`BatchGetItem`**
  - **With these legacy parameters...:**  AttributesToGet
  - **Use this expression parameter instead:**  ProjectionExpression

- **`DeleteItem`**
  - **With these legacy parameters...:**  Expected
  - **Use this expression parameter instead:**  ConditionExpression

- **`GetItem`**
  - **With these legacy parameters...:**  AttributesToGet
  - **Use this expression parameter instead:**  ProjectionExpression

- **`PutItem`**
  - **With these legacy parameters...:**  Expected
  - **Use this expression parameter instead:**  ConditionExpression

- **`Query`**
  - **With these legacy parameters...:**  AttributesToGet  / **Use this expression parameter instead:**  ProjectionExpression
  - **With these legacy parameters...:**  KeyConditions  / **Use this expression parameter instead:**  KeyConditionExpression
  - **With these legacy parameters...:**  QueryFilter  / **Use this expression parameter instead:**  FilterExpression

- **`Scan`**
  - **With these legacy parameters...:**  AttributesToGet  / **Use this expression parameter instead:**  ProjectionExpression
  - **With these legacy parameters...:**  ScanFilter  / **Use this expression parameter instead:**  FilterExpression

- **`UpdateItem`**
  - **With these legacy parameters...:**  AttributeUpdates  / **Use this expression parameter instead:**  UpdateExpression
  - **With these legacy parameters...:**  Expected / **Use this expression parameter instead:**  ConditionExpression

The following sections provide more information about legacy conditional parameters.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.Expected.html

```
aws dynamodb update-item \
    --table-name Music \
    --key '{
        "Artist": {"S":"No One You Know"},
        "SongTitle": {"S":"Call Me Today"} 
    }' \
    --attribute-updates '{
        "Price": {
            "Action": "PUT", 
            "Value": {"N":"1.98"}
        }
    }' \
    --expected '{
        "Price": {
            "ComparisonOperator": "LE", 
            "AttributeValueList": [ {"N":"2.00"} ]
        }
    }'
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.Expected.html (retrieved 2026-12-02): the source page has no code; the example shows only the legacy `Expected` parameter in an `UpdateItem` call (the `ConditionExpression` replacement is shown on the Expected page of this category).
- Omitted: the "Topics" link list of the source page; the sibling pages are listed in this category's README.
<!-- markdownlint-disable-next-line MD037 -->
- Corrected from the official docs: the source says "**`UpdateItem` **"; the space inside the closing emphasis marker is removed because Markdown does not render the text as bold (MD037).
- Corrected from the official docs: the source example uses `ConditionExpression` with `Query`, which `Query` does not accept; this page uses `KeyConditionExpression`.

## Related

- [Expected (legacy)](./legacyconditionalparameters-expected.md)
- [Writing conditions with legacy parameters](./legacyconditionalparameters-conditions.md)
- [legacy-features](./README.md)
