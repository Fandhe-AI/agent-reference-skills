---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.beginswith.html
---

# Using the BEGINS\_WITH function with PartiQL for DynamoDB

## Signature / Usage

Returns `TRUE` if the attribute specified begins with a particular substring.

### Syntax

```
begins_with({{path}}, {{value}} )
```

### Arguments

{{path}}
(Required) The attribute name or document path to use.

{{value}}
(Required) The string to search for.

### Return type

`bool`

### Examples

```sql
SELECT * FROM "Orders" WHERE "OrderID"=1 AND begins_with("Address", '7834 24th')
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.beginswith.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.beginswith.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)

## Related

- [working-with-items](./README.md)
- [ql-reference](./ql-reference.md)
- [ql-gettingstarted](./ql-gettingstarted.md)
- [ql-reference-data-types](./ql-reference-data-types.md)
- [ql-reference-select](./ql-reference-select.md)
- [ql-reference-update](./ql-reference-update.md)
- [ql-reference-delete](./ql-reference-delete.md)
- [ql-reference-insert](./ql-reference-insert.md)
- [ql-functions-exists](./ql-functions-exists.md)
- [ql-functions-missing](./ql-functions-missing.md)
