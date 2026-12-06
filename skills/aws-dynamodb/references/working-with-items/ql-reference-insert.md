---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.insert.html
---

# PartiQL insert statements for DynamoDB

## Signature / Usage

Use the `INSERT` statement to add an item to a table in Amazon DynamoDB.

> [!NOTE]
> You can only insert one item at a time; you cannot issue a single DynamoDB PartiQL statement that inserts multiple items. For information on inserting multiple items, see [Performing transactions with PartiQL for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.multiplestatements.transactions.html) or [Running batch operations with PartiQL for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.multiplestatements.batching.html).

### Syntax

Insert a single item.

```
INSERT INTO {{table}} VALUE {{item}}
```

### Parameters

**{{table}}**
(Required) The table where you want to insert the data. The table must already exist.

**{{item}}**
(Required) A valid DynamoDB item represented as a [PartiQL tuple](https://partiql.org/docs.html). You must specify only *one* item and each attribute name in the item is case-sensitive and can be denoted with *single* quotation marks (`'...'`) in PartiQL.
String values are also denoted with *single* quotation marks (`'...'`) in PartiQL.

### Return value

This statement does not return any values.

> [!NOTE]
> If the DynamoDB table already has an item with the same primary key as the primary key of the item being inserted, `DuplicateItemException` is returned.

### Examples

```sql
INSERT INTO "Music" value {'Artist' : 'Acme Band','SongTitle' : 'PartiQL Rocks'}
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.insert.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.insert.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)

## Related

- [working-with-items](./README.md)
- [ql-reference](./ql-reference.md)
- [ql-gettingstarted](./ql-gettingstarted.md)
- [ql-reference-data-types](./ql-reference-data-types.md)
- [ql-reference-select](./ql-reference-select.md)
- [ql-reference-update](./ql-reference-update.md)
- [ql-reference-delete](./ql-reference-delete.md)
- [ql-functions-exists](./ql-functions-exists.md)
- [ql-functions-beginswith](./ql-functions-beginswith.md)
- [ql-functions-missing](./ql-functions-missing.md)
