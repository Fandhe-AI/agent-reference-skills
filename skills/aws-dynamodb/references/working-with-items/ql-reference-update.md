---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.update.html
---

# PartiQL update statements for DynamoDB

## Signature / Usage

Use the `UPDATE` statement to modify the value of one or more attributes within an item in an Amazon DynamoDB table.

> [!NOTE]
> You can only update one item at a time; you cannot issue a single DynamoDB PartiQL statement that updates multiple items. For information on updating multiple items, see [Performing transactions with PartiQL for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.multiplestatements.transactions.html) or [Running batch operations with PartiQL for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.multiplestatements.batching.html).

### Syntax

```
UPDATE  {{table }} 
[SET | REMOVE]  {{path }} [=  {{data}}] […]
WHERE {{condition}} [RETURNING {{returnvalues}}]
<returnvalues>  ::= [ALL OLD | MODIFIED OLD | ALL NEW | MODIFIED NEW] *
```

### Parameters

**{{table}}**
(Required) The table containing the data to be modified.

**{{path}}**
(Required) An attribute name or document path to be created or modified.

**{{data}}**
(Required) An attribute value or the result of an operation.
The supported operations to use with SET:
- LIST\_APPEND: adds a value to a list type.
- SET\_ADD: adds a value to a number or string set.
- SET\_DELETE: removes a value from a number or string set.

**{{condition}}**
(Required) The selection criteria for the item to be modified. This condition must resolve to a single primary key value.

**{{returnvalues}}**
(Optional) Use `returnvalues` if you want to get the item attributes as they appear before or after they are updated. The valid values are:
- `ALL OLD *`- Returns all of the attributes of the item, as they appeared before the update operation.
- `MODIFIED OLD *`- Returns only the updated attributes, as they appeared before the update operation.
- `ALL NEW *`- Returns all of the attributes of the item, as they appear after the update operation.
- `MODIFIED NEW *`- Returns only the updated attributes, as they appear after the `UpdateItem` operation.

### Return value

This statement does not return a value unless `returnvalues` parameter is specified.

> [!NOTE]
> If the WHERE clause of the UPDATE statement does not evaluate to true for any item in the DynamoDB table, `ConditionalCheckFailedException` is returned.

### Examples

Update an attribute value in an existing item. If the attribute does not exist, it is created.

The following query updates an item in the `"Music"` table by adding an attribute of type number (`AwardsWon`) and an attribute of type map (`AwardDetail`).

```sql
UPDATE "Music" 
SET AwardsWon=1 
SET AwardDetail={'Grammys':[2020, 2018]}  
WHERE Artist='Acme Band' AND SongTitle='PartiQL Rocks'
```

You can add `RETURNING ALL OLD *` to return the attributes as they appeared before the `Update` operation.

```sql
UPDATE "Music" 
SET AwardsWon=1 
SET AwardDetail={'Grammys':[2020, 2018]}  
WHERE Artist='Acme Band' AND SongTitle='PartiQL Rocks'
RETURNING ALL OLD *
```

This returns the following:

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

You can add `RETURNING ALL NEW *` to return the attributes as they appeared after the `Update` operation.

```sql
UPDATE "Music" 
SET AwardsWon=1 
SET AwardDetail={'Grammys':[2020, 2018]}  
WHERE Artist='Acme Band' AND SongTitle='PartiQL Rocks'
RETURNING ALL NEW *
```

This returns the following:

Adapted (not in the official docs): the response now also lists the primary key attributes `Artist` and `SongTitle`, because `ALL NEW` returns all attributes of the item.

```json
{
    "Items": [
        {
            "Artist": {
                "S": "Acme Band"
            },
            "SongTitle": {
                "S": "PartiQL Rocks"
            },
            "AwardDetail": {
                "M": {
                    "Grammys": {
                        "L": [
                            {
                                "N": "2020"
                            },
                            {
                                "N": "2018"
                            }
                        ]
                    }
                }
            },
            "AwardsWon": {
                "N": "1"
            }
        }
    ]
}
```

The following query updates an item in the `"Music"` table by appending to a list `AwardDetail.Grammys`.

```sql
UPDATE "Music" 
SET AwardDetail.Grammys =list_append(AwardDetail.Grammys,[2016])  
WHERE Artist='Acme Band' AND SongTitle='PartiQL Rocks'
```

The following query updates an item in the `"Music"` table by removing from a list `AwardDetail.Grammys`.

```sql
UPDATE "Music" 
REMOVE AwardDetail.Grammys[2]   
WHERE Artist='Acme Band' AND SongTitle='PartiQL Rocks'
```

The following query updates an item in the `"Music"` table by adding `BillBoard` to the map `AwardDetail`.

```sql
UPDATE "Music" 
SET AwardDetail.BillBoard=[2020] 
WHERE Artist='Acme Band' AND SongTitle='PartiQL Rocks'
```

The following query updates an item in the `"Music"` table by adding the string set attribute `BandMembers`.

```sql
UPDATE "Music" 
SET BandMembers =<<'member1', 'member2'>> 
WHERE Artist='Acme Band' AND SongTitle='PartiQL Rocks'
```

The following query updates an item in the `"Music"` table by adding `newbandmember` to the string set `BandMembers`.

```sql
UPDATE "Music" 
SET BandMembers =set_add(BandMembers, <<'newbandmember'>>) 
WHERE Artist='Acme Band' AND SongTitle='PartiQL Rocks'
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.update.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.update.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted (not in the official docs): the `RETURNING ALL NEW *` response example now includes `Artist` and `SongTitle`; the same page says `ALL NEW *` "Returns all of the attributes of the item, as they appear after the update operation."

## Related

- [working-with-items](./README.md)
- [ql-reference](./ql-reference.md)
- [ql-gettingstarted](./ql-gettingstarted.md)
- [ql-reference-data-types](./ql-reference-data-types.md)
- [ql-reference-select](./ql-reference-select.md)
- [ql-reference-delete](./ql-reference-delete.md)
- [ql-reference-insert](./ql-reference-insert.md)
- [ql-functions-exists](./ql-functions-exists.md)
- [ql-functions-beginswith](./ql-functions-beginswith.md)
- [ql-functions-missing](./ql-functions-missing.md)
