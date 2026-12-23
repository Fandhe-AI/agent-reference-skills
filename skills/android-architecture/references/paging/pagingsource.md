# PagingSource

Core, abstract API class for defining how to retrieve paged data from a single source (network or local database). Override `load()` to fetch data and `getRefreshKey()` to determine the key used on refresh/invalidation.

## Signature / Usage

```kotlin
public abstract class PagingSource<Key : Any, Value : Any> {
    public abstract suspend fun load(params: LoadParams<Key>): LoadResult<Key, Value>
    public abstract fun getRefreshKey(state: PagingState<Key, Value>): Key?

    public open val jumpingSupported: Boolean = false
    public open val keyReuseSupported: Boolean = false

    public fun invalidate()
    public fun registerInvalidatedCallback(onInvalidatedCallback: () -> Unit)
    public fun unregisterInvalidatedCallback(onInvalidatedCallback: () -> Unit)
}
```

Adapted (not in the official docs): the guide's `catch (e: Exception)` block returns no `LoadResult`, so it is replaced with the `catch` clauses from the same page's "Handle errors" section.

```kotlin
class ExamplePagingSource(
    val backend: ExampleBackendService,
    val query: String
) : PagingSource<Int, User>() {
    init {
        // The data source is expected to be immutable.
        // Invalidate PagingSource if data source
        // has updated.
        backend.addDatabaseOnChangedListener {
            invalidate()
        }
    }

    override suspend fun load(
        params: LoadParams<Int>
    ): LoadResult<Int, User> {
        try {
            // Start refresh at page 1 if undefined.
            val nextPageNumber = params.key ?: 1
            val response = backend.searchUsers(query, nextPageNumber)
            return LoadResult.Page(
                data = response.users,
                prevKey = null, // Only paging forward.
                nextKey = nextPageNumber + 1
            )
        } catch (e: IOException) {
            // IOException for network failures.
            return LoadResult.Error(e)
        } catch (e: HttpException) {
            // HttpException for any non-2xx HTTP status codes.
            return LoadResult.Error(e)
        }
    }

    override fun getRefreshKey(state: PagingState<Int, User>): Int? {
        // Try to find the page key of the closest page to anchorPosition from
        // either the prevKey or the nextKey; you need to handle nullability
        // here.
        //  * prevKey == null -> anchorPage is the first page.
        //  * nextKey == null -> anchorPage is the last page.
        //  * both prevKey and nextKey are null -> anchorPage is the
        //    initial page, so return null.
        return state.anchorPosition?.let { anchorPosition ->
            val anchorPage = state.closestPageToPosition(anchorPosition)
            anchorPage?.prevKey?.plus(1) ?: anchorPage?.nextKey?.minus(1)
        }
    }
}
```

Only when `Key` is a 0-based item index (positional or offset paging), the guide computes the refresh key from `anchorPosition`:

```kotlin
// Only for positional or offset PagingSources where Key is a 0-based item index
// rather than a page number.
override fun getRefreshKey(state: PagingState<Int, User>): Int? {
    // Center the refreshed load around the user's current viewport so the list
    // does not jump back to the top on invalidation.
    return state.anchorPosition?.let { anchorPosition ->
        (anchorPosition - state.config.initialLoadSize / 2).coerceAtLeast(0)
    }
}
```

## Options / Props

### LoadParams (sealed, subtypes: Refresh / Append / Prepend)

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `key` | `Key?` (Refresh) / `Key` (Append, Prepend) | — | Key to load. Nullable only for `Refresh`, since the initial load may have no key. |
| `loadSize` | `Int` | — | Requested number of items to load. |
| `placeholdersEnabled` | `Boolean` | — | Whether placeholders are enabled, mirrors `PagingConfig.enablePlaceholders`. |

### LoadResult.Page

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `data` | `List<Value>` | — | Loaded items. |
| `prevKey` | `Key?` | — | Key for the page before this one, or `null` if none. |
| `nextKey` | `Key?` | — | Key for the page after this one, or `null` if none. |
| `itemsBefore` | `Int` | `COUNT_UNDEFINED` | Number of placeholder items before this page. Required for jumping support. |
| `itemsAfter` | `Int` | `COUNT_UNDEFINED` | Number of placeholder items after this page. Required for jumping support. |

### LoadResult.Error / LoadResult.Invalid

| Name | Type | Description |
|------|------|-------------|
| `throwable` (Error) | `Throwable` | Recoverable error, surfaced as `LoadState.Error`; may be retried. |
| `Invalid` | — (no fields) | Signals the `PagingSource` is stale (underlying dataset changed) and must be replaced; terminates future loads and triggers automatic invalidation. |

## Notes

- `PagingSource<Key, Value>` has two type parameters: `Key`, the identifier used to load data (e.g. `Int` page number), and `Value`, the item type.
- `getRefreshKey()` is called automatically by the library on invalidation/refresh to determine which page to reload around the last accessed position.
- Return `null` for `prevKey` / `nextKey` when no more data can be loaded in that direction.
- To differentiate load types in `load()`, check which `LoadParams` subclass was passed in: `Refresh`, `Append` or `Prepend`.
- The first example is adapted: the guide's snippet ends with a `catch (e: Exception)` that only holds comments.
- Source: https://developer.android.com/topic/libraries/architecture/paging/v3-paged-data (fetched 2026-12-23).
- Package: `androidx.paging`.

## Related

- [Pager](./pager.md)
- [RemoteMediator](./remotemediator.md)
- [PagingState.closestItemAroundPosition](./closestitemaroundposition.md)
