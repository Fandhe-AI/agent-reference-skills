# @Dao

Marks an interface or abstract class as a Data Access Object, providing methods to query, insert, update, and delete data.

## Signature / Usage

```kotlin
@Dao
interface UserDao {
    @Insert
    suspend fun insertAll(vararg users: User)

    @Delete
    suspend fun delete(user: User)

    @Query("SELECT * FROM user")
    suspend fun getAll(): List<User>
}
```

## Notes

- Room generates the implementation of the annotated interface/abstract class at compile time.
- In Room 3.0, one-shot DAO functions must be `suspend`; see [Async Queries](./async-queries.md).
- Can be mocked directly in tests since DAOs don't leak database implementation details.
- Source: https://developer.android.com/training/data-storage/room/accessing-data (retrieved 2026-12-23)

## Related

- [Query](./query.md)
- [Insert](./insert.md)
- [Update](./update.md)
- [Delete](./delete.md)
- [Upsert](./upsert.md)
- [Transaction](./transaction.md)
