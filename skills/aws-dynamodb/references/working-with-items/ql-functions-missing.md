---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.missing.html
---

# Using the MISSING function with PartiQL for DynamoDB

## Signature / Usage

Returns `TRUE` if the item does not contain the attribute specified. Only equality and inequality operators can be used with this function.

### Syntax

```
 {{attributename}} IS | IS NOT  MISSING 
```

### Arguments

{{attributename}}
(Required) The attribute name to look for.

### Return type

`bool`

### Examples

```sql
SELECT * FROM Music WHERE "Awards" is MISSING
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.missing.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.missing.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)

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
- [ql-functions-beginswith](./ql-functions-beginswith.md)
