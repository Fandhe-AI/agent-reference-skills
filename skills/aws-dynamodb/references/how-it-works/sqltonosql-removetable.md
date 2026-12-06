---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SQLtoNoSQL.RemoveTable.html
---

# Differences between a relational (SQL) database and DynamoDB when removing a table

## Signature / Usage

In SQL, you use the `DROP TABLE` statement to remove a table. In Amazon DynamoDB, you use the `DeleteTable` operation.

### Removing a table with SQL

When you no longer need a table and want to discard it permanently, you would use the `DROP TABLE` statement in SQL.

```sql
DROP TABLE Music;
```

After a table is dropped, it cannot be recovered. (Some relational databases do allow you to undo a `DROP TABLE` operation, but this is vendor-specific functionality and it is not widely implemented.)

### Removing a table in DynamoDB

In DynamoDB, `DeleteTable` is a similar operation. In the following example, the table is permanently deleted. 

```
{
    TableName: "Music"
}
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SQLtoNoSQL.RemoveTable.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SQLtoNoSQL.RemoveTable.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- The `DROP TABLE` statement and the `DeleteTable` example permanently delete the table; the table name is kept as in the source.

## Related

- [how-it-works](./README.md)
- [sqltonosql](./sqltonosql.md)
- [sqltonosql-deletedata](./sqltonosql-deletedata.md)
