# @Upsert

Shortcut annotation that inserts an entity when there is no matching row, or updates it if a row already exists with the same primary key.

## Signature / Usage

```kotlin
@Dao
interface UserDao {
    @Upsert
    suspend fun upsertUsers(vararg users: User)
}
```

## Notes

- This is the Android Room persistence library (Kotlin, `androidx.room3`, Room 3.0+) — distinct from the same-named concept in other skills.
- Added in Room 2.5.0-alpha03.
- Behaves like a combination of `@Insert` and `@Update`; the existing row is detected by primary key.
- With a single parameter the return type can be `Long`: the `rowId` of a newly inserted row, or `-1` if an existing row was updated. With an array or collection, return an array or collection of `Long`.
- 3.1.0-rc01 (prerelease, not in stable 3.0.3): on SQLite 3.24.0 and newer, `@Upsert` uses native `INSERT ... ON CONFLICT`, and a conflict on a secondary `UNIQUE` index with a new primary key throws `SQLiteException` instead of being ignored or returning `-1`.
- Source: https://developer.android.com/training/data-storage/room/accessing-data (retrieved 2026-12-23)
- Source: https://developer.android.com/jetpack/androidx/releases/room3 (retrieved 2026-12-23)

## Related

- [Insert](./insert.md)
- [Update](./update.md)
- [Dao](./dao.md)
