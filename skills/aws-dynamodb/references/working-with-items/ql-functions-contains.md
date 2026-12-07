---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.contains.html
---

# Using the CONTAINS function with PartiQL for DynamoDB

## Signature / Usage

Returns `TRUE` if the attribute specified by the path is one of the following:
- A String that contains a particular substring.
- A Set that contains a particular element within the set.

For more information, see the DynamoDB [contains](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.OperatorsAndFunctions.html#Expressions.OperatorsAndFunctions.Functions) function.

### Syntax

```
contains( {{path}}, {{substring}} )
```

### Arguments

{{path}}  
(Required) The attribute name or document path to use.

{{substring}}  
(Required) The attribute substring or set member to check for. For more information, see the DynamoDB [contains](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.OperatorsAndFunctions.html#Expressions.OperatorsAndFunctions.Functions) function.

### Return type

`bool`

### Examples

```sql
SELECT * FROM "Orders" WHERE "OrderID"=1 AND contains("Address", 'Kirkland')
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.contains.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.contains.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)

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
- [ql-functions-size](./ql-functions-size.md)
- [ql-operators](./ql-operators.md)
- [ql-reference-multiplestatements-transactions](./ql-reference-multiplestatements-transactions.md)
- [ql-reference-multiplestatements-batching](./ql-reference-multiplestatements-batching.md)
