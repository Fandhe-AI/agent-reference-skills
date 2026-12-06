---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.exists.html
---

# Using the EXISTS function with PartiQL for DynamoDB

## Signature / Usage

You can use EXISTS to perform the same function as `ConditionCheck` does in the [TransactWriteItems](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/transaction-apis.html#transaction-apis-txwriteitems) API. The EXISTS function can only be used in transactions.

Given a value, returns `TRUE` if the value is a non-empty collection. Otherwise, returns `FALSE`.

> [!NOTE]
> This function can only be used in transactional operations.

### Syntax

```
EXISTS ( {{statement}} )
```

### Arguments

{{statement}}
(Required) The SELECT statement that the function evaluates.
The SELECT statement must specify a full primary key and one other condition.

### Return type

`bool`

### Examples

```
EXISTS(
    SELECT * FROM "Music" 
    WHERE "Artist" = 'Acme Band' AND "SongTitle" = 'PartiQL Rocks')
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.exists.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-functions.exists.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)

## Related

- [working-with-items](./README.md)
- [ql-reference](./ql-reference.md)
- [ql-gettingstarted](./ql-gettingstarted.md)
- [ql-reference-data-types](./ql-reference-data-types.md)
- [ql-reference-select](./ql-reference-select.md)
- [ql-reference-update](./ql-reference-update.md)
- [ql-reference-delete](./ql-reference-delete.md)
- [ql-reference-insert](./ql-reference-insert.md)
- [ql-functions-beginswith](./ql-functions-beginswith.md)
- [ql-functions-missing](./ql-functions-missing.md)
