# @Ignore

Excludes a specific field (or, via `@Entity(ignoredColumns = [...])`, an inherited field) from being persisted.

## Signature / Usage

```kotlin
@Entity
data class User(
    @PrimaryKey val id: Int,
    val firstName: String,
    val lastName: String,
    @Ignore val picture: Bitmap? = null
)
```

Inheritance-based exclusion:

```kotlin
open class User {
    var picture: Bitmap? = null
}

@Entity(ignoredColumns = ["picture"])
data class RemoteUser(
    @PrimaryKey val id: Int,
    val hasVpn: Boolean
) : User()
```

## Notes

- This is the Android Room persistence library (Kotlin, `androidx.room3`, Room 3.0+) — distinct from the same-named concept in other skills.
- An ignored property declared in the primary constructor must have a default value such as `null`, because Room still calls the constructor when it instantiates the class from query results.
- Use `@Ignore` on a field to skip it directly; use `@Entity(ignoredColumns = [...])` when the field comes from a superclass.
- Source: https://developer.android.com/training/data-storage/room/defining-data (retrieved 2026-12-23)

## Related

- [Entity](./entity.md)
