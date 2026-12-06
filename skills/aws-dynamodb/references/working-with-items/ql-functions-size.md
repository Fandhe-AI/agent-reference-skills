---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.size.html
---

# Using the SIZE function with PartiQL for Amazon DynamoDB

## Signature / Usage

Returns a number representing an attribute's size. For a String it is the length of the string, for Binary the number of bytes, for a Set the number of elements, and for a List or Map the number of child elements. The following are valid data types for use with size. For more information, see the DynamoDB [size](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.OperatorsAndFunctions.html#Expressions.OperatorsAndFunctions.Functions) function.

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

- Source inconsistency: the source says that `size` "returns a number representing an attribute's size" with type-specific rules (String length, Binary bytes, Set element count, List/Map child count) and then "The following are valid data types for use with size" without listing them; the PartiQL page for the same function describes the result as a size in bytes (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.size.html, retrieved 2026-12-02), while the type rules come from the `size` condition expression function (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.OperatorsAndFunctions.html#Expressions.OperatorsAndFunctions.Functions, retrieved 2026-12-02). The body keeps the condition-expression rules; refer to that page for the supported types.
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.size.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.size.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)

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
