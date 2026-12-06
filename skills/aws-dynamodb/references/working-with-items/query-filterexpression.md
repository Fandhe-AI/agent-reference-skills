---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Query.FilterExpression.html
---

# Filter expressions for the Query operation in DynamoDB

## Signature / Usage

If you need to further refine the `Query` results, you can optionally provide a filter expression. A *filter expression* determines which items within the `Query` results should be returned to you. All of the other results are discarded.

A filter expression is applied after a `Query` finishes, but before the results are returned. Therefore, a `Query` consumes the same amount of read capacity, regardless of whether a filter expression is present.

A `Query` operation can retrieve a maximum of 1 MB of data. This limit applies before the filter expression is evaluated.

A filter expression cannot contain partition key or sort key attributes. You need to specify those attributes in the key condition expression, not the filter expression.

The syntax for a filter expression is similar to that of a key condition expression. Filter expressions can use the same comparators, functions, and logical operators as a key condition expression. In addition, filter expressions can use the not-equals operator (`<>`), the `OR` operator, the `contains` function, the `IN` operator, the `begins_with` function, the `BETWEEN` operator, the `attribute_exists` function, and the `size` function. For more information, see [Key condition expressions for the Query operation in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Query.KeyConditionExpressions.html) and [Syntax for filter and condition expressions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.OperatorsAndFunctions.html#Expressions.OperatorsAndFunctions.Syntax).

**Example**
The following AWS CLI example queries the `Thread` table for a particular `ForumName` (partition key) and `Subject` (sort key). Of the items that are found, only the most popular discussion threads are returned—in other words, only those threads with more than a certain number of `Views`.

Adapted (not in the official docs): the key condition expression uses the function form `begins_with(Subject, :sub)` instead of the invalid infix form.

```
aws dynamodb query \
    --table-name Thread \
    --key-condition-expression "ForumName = :fn and begins_with(Subject, :sub)" \
    --filter-expression "#v >= :num" \
    --expression-attribute-names '{"#v": "Views"}' \
    --expression-attribute-values file://values.json
```
The arguments for `--expression-attribute-values` are stored in the `values.json` file.

```json
{
    ":fn":{"S":"Amazon DynamoDB"},
    ":sub":{"S":"DynamoDB Thread 1"},
    ":num":{"N":"3"}
}
```
Note that `Views` is a reserved word in DynamoDB (see [Reserved words in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ReservedWords.html)), so this example uses `#v` as a placeholder. For more information, see [Expression attribute names (aliases) in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ExpressionAttributeNames.html).

> [!NOTE]
> A filter expression removes items from the `Query` result set. If possible, avoid using `Query` where you expect to retrieve a large number of items but also need to discard most of those items.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Query.FilterExpression.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Query.FilterExpression.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Corrected from the official docs: the source says "the `CONTAINS` operator, the `IN` operator, the `BEGINS_WITH` operator, the `BETWEEN` operator, the `EXISTS` operator, and the `SIZE` operator"; https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.OperatorsAndFunctions.html (retrieved 2026-12-02) lists `contains`, `begins_with`, `attribute_exists` and `size` as functions in its `function ::=` syntax, has no `EXISTS` operator, and says "These function names are case sensitive."
- Adapted (not in the official docs): the AWS CLI example uses `begins_with(Subject, :sub)` (source: `Subject begins_with :sub`), the function syntax that DynamoDB expressions require.

## Related

- [working-with-items](./README.md)
- [query-keyconditionexpressions](./query-keyconditionexpressions.md)
- [query-pagination](./query-pagination.md)
- [query-other](./query-other.md)
- [scan](./scan.md)
