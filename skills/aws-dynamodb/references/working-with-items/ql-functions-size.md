---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.size.html
---

# Using the SIZE function with PartiQL for Amazon DynamoDB

## Signature / Usage

Returns a number representing an attribute's size. The following are valid data types for use with size. For more information, see the DynamoDB [size](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.OperatorsAndFunctions.html#Expressions.OperatorsAndFunctions.Functions) function.

### Syntax

```
size( {{path}})
```

### Arguments

{{path}}  
(Required) The attribute name or document path.  
For supported types, see DynamoDB [size](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.OperatorsAndFunctions.html#Expressions.OperatorsAndFunctions.Functions) function.

### Return type

`int`

### Examples

```sql
 SELECT * FROM "Orders" WHERE "OrderID"=1 AND size("Image") >300
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.size.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.size.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Corrected from the official docs: the source says "size in bytes"; the page it refers to for the `size` function, https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.OperatorsAndFunctions.html (retrieved 2026-12-02), states that "If the attribute is of type `String`, `size` returns the length of the string", "If the attribute is of type `Binary`, `size` returns the number of bytes in the attribute value", "If the attribute is a `Set` data type, `size` returns the number of elements in the set" and "If the attribute is of type `List` or `Map`, `size` returns the number of child elements", so "in bytes" is removed.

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
- [ql-operators](./ql-operators.md)
- [ql-reference-multiplestatements-transactions](./ql-reference-multiplestatements-transactions.md)
- [ql-reference-multiplestatements-batching](./ql-reference-multiplestatements-batching.md)
