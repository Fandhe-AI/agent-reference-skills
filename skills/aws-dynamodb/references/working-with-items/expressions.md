---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.html
---

# Using expressions in DynamoDB

## Signature / Usage

In Amazon DynamoDB, you can use *expressions* to specify which attributes to read from an item, write data when a condition is met, specify how to update an item, define queries and filter the results of a query.

This table describes the basic expression grammar and the available kinds of expressions.

| Expression type | Description |
| --- | --- |
| Projection expression | A projection expression identifies the attributes that you want to retrieve from an item when you use operations such as GetItem, Query, or Scan. |
| Condition expression | A condition expression determines which items should be modified when you use the PutItem, UpdateItem, and DeleteItem operations. |
| Update expression | An update expression specifies how UpdateItem will modify the attributes of an item— for example, setting a scalar value or removing elements from a list or a map. |
| Key condition expression | A key condition expression determines which items a query will read from a table or index. |
| Filter expression | A filter expression determines which items among the Query results should be returned to you. All the other results are discarded. |

For information about expression syntax and more detailed information about each type of expression, see the following sections.

> [!NOTE]
> For backward compatibility, DynamoDB also supports conditional parameters that do not use expressions. For more information, see [Legacy DynamoDB conditional parameters](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.html).
> New applications should use expressions rather than the legacy parameters.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ProjectionExpressions.html

```
aws dynamodb get-item \
    --table-name ProductCatalog \
    --key '{"Id": { "N": "123" }}' \
    --projection-expression "Description, RelatedItems[0], ProductReviews.FiveStar"
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ProjectionExpressions.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because it shows a projection expression, one of the expression types listed on this page.

## Related

- [working-with-items](./README.md)
- [expressions-attributes](./expressions-attributes.md)
- [expressions-expressionattributenames](./expressions-expressionattributenames.md)
- [expressions-expressionattributevalues](./expressions-expressionattributevalues.md)
- [expressions-projectionexpressions](./expressions-projectionexpressions.md)
- [expressions-updateexpressions](./expressions-updateexpressions.md)
- [expressions-operatorsandfunctions](./expressions-operatorsandfunctions.md)
- [expressions-conditionexpressions](./expressions-conditionexpressions.md)
