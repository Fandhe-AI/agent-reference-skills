---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.attribute_type.html
---

# Using the ATTRIBUTE\_TYPE function with PartiQL for DynamoDB

## Signature / Usage

Returns `TRUE` if the attribute at the specified path is of a particular data type.

### Syntax

```
attribute_type( {{attributename}}, {{type}} )
```

### Arguments

{{attributename}}  
(Required) The attribute name to use.

{{type}}  
(Required) The attribute type to check for. For a list of valid values, see DynamoDB [attribute\_type](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.OperatorsAndFunctions.html#Expressions.OperatorsAndFunctions.Functions).

### Return type

`bool`

### Examples

```sql
SELECT * FROM "Music" WHERE attribute_type("Artist", 'S')
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.attribute_type.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.attribute_type.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)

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
- [ql-functions-contains](./ql-functions-contains.md)
- [ql-functions-size](./ql-functions-size.md)
- [ql-operators](./ql-operators.md)
- [ql-reference-multiplestatements-transactions](./ql-reference-multiplestatements-transactions.md)
- [ql-reference-multiplestatements-batching](./ql-reference-multiplestatements-batching.md)
