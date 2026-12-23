# @Query

Writes a custom SQL statement and exposes it as a DAO method. The SQL is validated at compile time.

## Signature / Usage

```kotlin
@Query("SELECT * FROM user WHERE age > :minAge")
suspend fun loadAllUsersOlderThan(minAge: Int): Array<User>
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `value` | `String` | — | The SQL statement to run. Bind parameters with `:paramName`, matched to method parameters. |

## Notes

- This is the Android Room persistence library (Kotlin, `androidx.room3`, Room 3.0+) — distinct from the same-named concept in other skills.
- Supports collection parameters (`WHERE region IN (:regions)`) and multi-table joins.
- Can return a projection POJO/data class for a subset of columns, or a `Map`/multimap (Room 2.4+) for joined results. To map specific columns, annotate the type arguments, e.g. `Map<@MapColumn(columnName = "username") String, List<@MapColumn(columnName = "bookname") String>>`. `@MapColumn` replaced the older `@MapInfo`.
- Can return a `PagingSource<Int, T>` for use with the Paging library. In Room 3.0, add the `androidx.room3:room3-paging` artifact and register `@DaoReturnTypeConverters(PagingSourceDaoReturnTypeConverter::class)` on the `@Database` or `@Dao`. See the `paging` category of the `android-architecture` skill for `Pager`/`PagingSource` usage.
- `Cursor` return types are not supported by default in Room 3.0; use `SQLiteConnection` / `SQLiteStatement`, or `room3-sqlite-wrapper` for incremental migration.
- Combine with `@Transaction` when the method must run as part of a multi-query atomic operation.
- Source: https://developer.android.com/training/data-storage/room/accessing-data (retrieved 2026-12-23)

## Related

- [Dao](./dao.md)
- [Transaction](./transaction.md)
- [Async Queries](./async-queries.md)
