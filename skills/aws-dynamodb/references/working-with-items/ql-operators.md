---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-operators.html
---

# PartiQL arithmetic, comparison, and logical operators for DynamoDB

## Signature / Usage

PartiQL in Amazon DynamoDB supports the following [SQL standard operators](https://www.w3schools.com/sql/sql_operators.asp).

> [!NOTE]
> Any SQL operators that are not included in this list are not currently supported in DynamoDB.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.select.html

```sql
SELECT OrderID, Total
FROM "Orders"
WHERE OrderID = 1 OR OrderID = 2
```

## Options / Props

### Arithmetic operators

| Operator | Description |
| --- | --- |
| \+ | Add |
| - | Subtract |

### Comparison operators

| Operator | Description |
| --- | --- |
| = | Equal to |
| <> | Not Equal to |
| \!= | Not Equal to |
| > | Greater than |
| < | Less than |
| >= | Greater than or equal to |
| <= | Less than or equal to |

### Logical operators

| Operator | Description |
| --- | --- |
| AND | TRUE if all the conditions separated by AND are TRUE |
| BETWEEN | `TRUE` if the operand is within the range of comparisons.<br />This operator is inclusive of the lower and upper bound of the operands on which you apply it. |
| IN | `TRUE` if the operand is equal to one of a list of expressions (at max 50 hash attribute values or at max 100 non-key attribute values).<br />Results are returned in pages of up to 10 items. If the `IN` list contains more values, you must use the `NextToken` returned in the response to retrieve subsequent pages. |
| IS | TRUE if the operand is a given, PartiQL data type, including NULL or MISSING |
| NOT | Reverses the value of a given Boolean expression |
| OR | TRUE if any of the conditions separated by OR are TRUE |

For more information about using logical operators, see [Making comparisons](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.OperatorsAndFunctions.html#Expressions.OperatorsAndFunctions.Comparators) and [Logical evaluations](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.OperatorsAndFunctions.html#Expressions.OperatorsAndFunctions.LogicalEvaluations).

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-operators.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-operators.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.select.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because it is a PartiQL SELECT statement with a comparison in its WHERE clause, the kind of statement the operators on this page are used in.

## Related

- [working-with-items](./README.md)
- [ql-reference](./ql-reference.md)
- [ql-gettingstarted](./ql-gettingstarted.md)
- [ql-reference-select](./ql-reference-select.md)
- [ql-reference-update](./ql-reference-update.md)
- [ql-reference-delete](./ql-reference-delete.md)
- [ql-reference-insert](./ql-reference-insert.md)
- [ql-functions-exists](./ql-functions-exists.md)
- [ql-functions-beginswith](./ql-functions-beginswith.md)
- [ql-functions-missing](./ql-functions-missing.md)
- [ql-functions-attribute-type](./ql-functions-attribute-type.md)
- [ql-functions-contains](./ql-functions-contains.md)
- [ql-functions-size](./ql-functions-size.md)
- [ql-reference-multiplestatements-transactions](./ql-reference-multiplestatements-transactions.md)
- [ql-reference-multiplestatements-batching](./ql-reference-multiplestatements-batching.md)
