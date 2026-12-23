# @Relation

Defines a one-to-one, one-to-many, or (combined with `@Junction`) many-to-many relationship, resolved by Room through separate queries rather than object references.

## Signature / Usage

One-to-many:

```kotlin
data class UserWithPlaylists(
    @Embedded val user: User,
    @Relation(
        parentColumns = ["userId"],
        entityColumns = ["userCreatorId"]
    )
    val playlists: List<Playlist>
)
```

DAO function:

```kotlin
@Transaction
@Query("SELECT * FROM User")
suspend fun getUsersWithPlaylists(): List<UserWithPlaylists>
```

Many-to-many via `@Junction`:

```kotlin
@Entity(primaryKeys = ["playlistId", "songId"], indices = [Index("playlistId", "songId")])
data class PlaylistSongCrossRef(
    val playlistId: Long,
    val songId: Long
)
```

```kotlin
data class PlaylistWithSongs(
    @Embedded val playlist: Playlist,
    @Relation(
        parentColumns = ["playlistId"],
        entityColumns = ["songId"],
        associateBy = Junction(PlaylistSongCrossRef::class)
    )
    val songs: List<Song>
)
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `parentColumns` | `Array<String>` | — | Columns in the parent data class, matched against `entityColumns` (with `@Junction`, against `Junction.parentColumns`). |
| `entityColumns` | `Array<String>` | — | Columns in the child entity, matched against `parentColumns` (with `@Junction`, against `Junction.entityColumns`). |
| `entity` | `KClass<*>` | inferred | Child entity class, if not inferable from the field type. |
| `projection` | `Array<String>` | `[]` | Subset of child entity columns to fetch. |
| `associateBy` | `Junction` | — | `Junction(crossRefEntity::class)` identifying the cross-reference table for many-to-many relationships. `Junction` also takes `parentColumns` / `entityColumns`, which default to the `@Relation` values. |

## Notes

- Always pair with `@Embedded` on the parent field and `@Transaction` on the DAO query method, since Room runs one query per relationship and needs atomicity.
- For composite keys, list several columns in `parentColumns` and `entityColumns`; the order of the two lists must match.
- Room 3.0 changed these properties to arrays. Room 2.x (`androidx.room`) used single-value `parentColumn` / `entityColumn`.
- Room doesn't support lazy-loaded object references; `@Relation` results are fully loaded when the query runs.
- If `@Relation` doesn't fit the need, write an explicit `JOIN` in a `@Query` and return a multimap (Room 2.4+) instead.
- Source: https://developer.android.com/training/data-storage/room/relationships/one-to-many (retrieved 2026-12-23)
- Source: https://developer.android.com/training/data-storage/room/relationships/many-to-many (retrieved 2026-12-23)
- Source: https://developer.android.com/jetpack/androidx/releases/room3 (retrieved 2026-12-23)

## Related

- [Embedded](./embedded.md)
- [Transaction](./transaction.md)
- [Query](./query.md)
