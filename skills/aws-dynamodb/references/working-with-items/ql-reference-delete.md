---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.delete.html
---

# PartiQL delete statements for DynamoDB

## Signature / Usage

Use the `DELETE` statement to delete an existing item from your Amazon DynamoDB table.

> [!NOTE]
> You can only delete one item at a time. You cannot issue a single DynamoDB PartiQL statement that deletes multiple items. For information on deleting multiple items, see [Performing transactions with PartiQL for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.multiplestatements.transactions.html) or [Running batch operations with PartiQL for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.multiplestatements.batching.html).

### Syntax

```
DELETE FROM {{table}} 
 WHERE {{condition}} [RETURNING {{returnvalues}}]
 <returnvalues>  ::= ALL OLD *
```

### Parameters

**{{table}}**
(Required) The DynamoDB table containing the item to be deleted.

**{{condition}}**
(Required) The selection criteria for the item to be deleted; this condition must resolve to a single primary key value.

**{{returnvalues}}**
(Optional) Use `returnvalues` if you want to get the item attributes as they appeared before they were deleted. The valid values are:
- `ALL OLD *`- The content of the old item is returned.

### Return value

This statement does not return a value unless `returnvalues` parameter is specified.

> [!NOTE]
> If the DynamoDB table does not have any item with the same primary key as that of the item for which the DELETE is issued, SUCCESS is returned with 0 items deleted. If the table has an item with same primary key, but the condition in the WHERE clause of the DELETE statement evaluates to false, `ConditionalCheckFailedException` is returned.

### Examples

The following query deletes an item in the `"Music"` table.

```sql
DELETE FROM "Music" WHERE "Artist" = 'Acme Band' AND "SongTitle" = 'PartiQL Rocks'
```

You can add the parameter `RETURNING ALL OLD *` to return the data that was deleted.

```sql
DELETE FROM "Music" WHERE "Artist" = 'Acme Band' AND "SongTitle" = 'PartiQL Rocks' RETURNING ALL OLD *
```

The `Delete` statement now returns the following:

```json
{
    "Items": [
        {
            "Artist": {
                "S": "Acme Band"
            },
            "SongTitle": {
                "S": "PartiQL Rocks"
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.delete.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.delete.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Caution: the example statements on this page delete items from the table; check the `WHERE` condition before you run them.

## Related

- [working-with-items](./README.md)
- [ql-reference](./ql-reference.md)
- [ql-gettingstarted](./ql-gettingstarted.md)
- [ql-reference-data-types](./ql-reference-data-types.md)
- [ql-reference-select](./ql-reference-select.md)
- [ql-reference-update](./ql-reference-update.md)
- [ql-reference-insert](./ql-reference-insert.md)
- [ql-functions-exists](./ql-functions-exists.md)
- [ql-functions-beginswith](./ql-functions-beginswith.md)
- [ql-functions-missing](./ql-functions-missing.md)
