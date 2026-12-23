# @Transaction

Ensures a DAO method that requires Room to run multiple queries executes atomically.

## Signature / Usage

```kotlin
@Transaction
@Query("SELECT * FROM User")
suspend fun getUsersWithPlaylists(): List<UserWithPlaylists>
```

## Notes

- This is the Android Room persistence library (Kotlin, `androidx.room3`, Room 3.0+) — distinct from the same-named concept in other skills.
- Required on DAO methods returning `@Relation`-based result classes (one-to-one, one-to-many, many-to-many, nested), since Room executes a separate query per relationship.
- Ensures consistent results when a method needs to run several queries together.
- Source: https://developer.android.com/training/data-storage/room/relationships/one-to-many (retrieved 2026-12-23)

## Related

- [Query](./query.md)
- [Relation](./relation.md)
- [Dao](./dao.md)
