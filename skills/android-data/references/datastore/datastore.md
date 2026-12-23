# DataStore

Interface providing type-safe, asynchronous, transactional access to persisted data. Backed by a `Flow<T>` and a coroutine-based transactional update.

## Signature / Usage

```kotlin
package androidx.datastore.core

public interface DataStore<T> {
    public val data: Flow<T>
    public suspend fun updateData(transform: suspend (t: T) -> T): T
}
```

```kotlin
fun counterFlow(dataStore: DataStore<Preferences>): Flow<Int> =
    dataStore.data.map { preferences -> preferences[EXAMPLE_COUNTER] ?: 0 }

suspend fun incrementCounter(dataStore: DataStore<Preferences>) {
    dataStore.updateData {
        it.toMutablePreferences().also { preferences ->
            preferences[EXAMPLE_COUNTER] = (preferences[EXAMPLE_COUNTER] ?: 0) + 1
        }
    }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `data` | `Flow<T>` | — | Efficient, cached access to the latest durably persisted state. Always emits a value or throws on read failure; collecting again after an exception retries the read. |
| `updateData` | `suspend (t: T) -> T` | — | Transactionally updates the data in an atomic read-modify-write operation. All operations are serialized; completes only after the data is durably persisted. |

## Notes

- Do not layer a cache on top of `data`; use `data.first()` for a single snapshot instead.
- If `transform` or the disk write fails, the transaction is aborted and the exception propagates.
- Generic type `T` must be immutable, or DataStore's guarantees break.
- Never create more than one `DataStore` instance for the same file within a process.
- `DataStore.Builder<T>` (not part of the Signature above) was introduced in 1.3.0-alpha07 and became public in stable 1.3.0 (2026-10-21). The release notes recommend it as the replacement for `DataStoreFactory`. It takes a `CoroutineContext` instead of a `CoroutineScope`. See [DataStore.Builder](./datastore-builder.md). On DataStore 1.2.x (the previous stable line) it does not exist and you use `DataStoreFactory` / `PreferenceDataStoreFactory`.
- 1.4.0-alpha01 (prerelease, 2026-12-16; not in stable 1.3.0): adds `DataStore.fetchCurrentData` for faster data access without Kotlin `Flow`.
- 1.4.0-alpha01 (prerelease, 2026-12-16; not in stable 1.3.0): fixes files written by serializers that do not explicitly flush their sink being left zero-filled (under 8 KiB) or missing trailing bytes (up to 8 KiB on larger files), which causes `CorruptionException` after an abrupt power loss.
- Source: https://developer.android.com/jetpack/androidx/releases/datastore (retrieved 2026-12-23)
- Multiple active DataStores for the same file in one process make read / update throw `IllegalStateException`. Do not mix `SingleProcessDataStore` and `MultiProcessDataStore` for the same file.
- In a Compose app, keep DataStore in the data layer (repository), expose it from the ViewModel as a `StateFlow` via `stateIn(...)`, and read it in composables with `collectAsStateWithLifecycle`. Do not read or write DataStore directly from a composable.
- Package: `androidx.datastore.core`.

## Related

- [preferencesDataStore / PreferenceDataStoreFactory](./preferences-datastore.md)
- [DataStoreFactory / MultiProcessDataStoreFactory](./datastore-factory.md)
- [Preferences / MutablePreferences](./preferences.md)
- [Proto/Typed DataStore (Serializer)](./proto-datastore.md)
- [DataMigration](./data-migration.md)
- [CorruptionHandler](./corruption-handler.md)
