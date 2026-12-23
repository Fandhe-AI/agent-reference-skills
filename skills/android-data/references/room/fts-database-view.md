# @Fts4 / @Fts5 / @DatabaseView

`@Fts3`, `@Fts4`, or `@Fts5` backs an entity with a SQLite full-text-search virtual table; `@DatabaseView` backs a class with a read-only SQL view.

## Signature / Usage

```kotlin
// Use `@Fts3` only if your app has strict disk space requirements.
@Fts4
@Entity(tableName = "users")
data class User(
    // Specifying a primary key for an FTS-table-backed entity is optional,
    // but if you include one, it must an INTEGER type and column name "rowid".
    @PrimaryKey @ColumnInfo(name = "rowid") val id: Long,
    @ColumnInfo(name = "first_name") val firstName: String
)
```

```kotlin
@DatabaseView(
    """
    SELECT User.id, User.name, User.departmentId, Department.name AS departmentName
    FROM User INNER JOIN Department ON User.departmentId = Department.id
    """
)
data class UserDetail(
    val id: Long,
    val name: String?,
    val departmentId: Long,
    val departmentName: String?
)
```

```kotlin
@Database(
    entities = [User::class, Department::class],
    views = [UserDetail::class],
    version = 1
)
abstract class AppDatabase : RoomDatabase() {
    abstract fun userDao(): UserDao
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `@Fts4(languageId = ...)` | `String` | — | Optional column name holding the per-row language ID for FTS ranking. |
| `@Fts5(tokenizer = ...)` | `String` | `TOKENIZER_UNICODE61` | FTS5 tokenizer. Built-ins: `TOKENIZER_UNICODE61`, `TOKENIZER_PORTER`, `TOKENIZER_ASCII`, `TOKENIZER_TRIGRAM`. |
| `@DatabaseView(value = ...)` | `String` | — | The `SELECT` statement backing the view. |

## Notes

- This is the Android Room persistence library (Kotlin, `androidx.room3`, Room 3.0+) — distinct from the same-named concept in other skills.
- An FTS entity's primary key is optional; if declared, it must be `INTEGER` and named `rowid`.
- FTS availability depends on the driver. With `BundledSQLiteDriver`, Room supports all FTS versions regardless of the Android SDK version; with `AndroidSQLiteDriver`, some SDK versions lack them (on Android, `@Fts5` is supported by `BundledSQLiteDriver`).
- `@DatabaseView` views only support `SELECT` — no `INSERT`/`UPDATE`/`DELETE`.
- Classes annotated `@DatabaseView` must be listed in `@Database(views = [...])`.
- Source: https://developer.android.com/training/data-storage/room/defining-data (retrieved 2026-12-23)
- Source: https://developer.android.com/training/data-storage/room/creating-views (retrieved 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/room3/room3-common/3.0.3/room3-common-3.0.3-sources.jar (retrieved 2026-12-23)

## Related

- [Entity](./entity.md)
- [Database](./database.md)
