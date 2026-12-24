# derivedStateOf

Creates a `State` object whose value is the result of `calculation`, recomputed only when one of the state objects read inside `calculation` changes, and only recomposes readers when the computed result itself changes.

## Signature / Usage

```kotlin
fun <T> derivedStateOf(calculation: () -> T): State<T>

fun <T> derivedStateOf(policy: SnapshotMutationPolicy<T>, calculation: () -> T): State<T>
```

```kotlin
val listState = rememberLazyListState()

val showButton by remember {
    derivedStateOf { listState.firstVisibleItemIndex > 0 }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `calculation` | `() -> T` | — | Reads one or more `State` objects and derives a new value from them. |
| `policy` | `SnapshotMutationPolicy<T>` | — | Controls when the derived value is considered changed. Required on the two-argument overload; the overload without `policy` is separate. |

## Notes

- Only use it to reduce recomposition frequency when an input changes more often than the derived UI needs to update (e.g. filtering scroll position against a threshold). Do not use it for a cheap combination like string concatenation — plain computation is enough and `derivedStateOf` adds overhead.
- Must be wrapped in [remember](./remember.md) to avoid recreating the `State` object on every recomposition.
- Package: `androidx.compose.runtime`.
- Source: https://dl.google.com/android/maven2/androidx/compose/runtime/runtime-android/1.13.1/runtime-android-1.13.1-sources.jar (retrieved 2026-12-24)
- Since Compose runtime 1.13.0 there is an alternative, `fun <T> computedStateOf(policy: SnapshotMutationPolicy<T> = structuralEqualityPolicy(), calculation: () -> T): State<T>`. It runs `calculation` on demand each time `value` is read (no caching), invalidating readers only when the result changes; the calculation block must be read-only (writing a state throws `IllegalStateException`). The 1.13.0 release notes recommend it over `derivedStateOf` when the calculation does not benefit from caching (cheap, no large allocations, few states read, not read many times per frame). Signature verified in the runtime-android 1.13.1 sources jar. Source: https://developer.android.com/jetpack/androidx/releases/compose-runtime (retrieved 2026-12-10); https://dl.google.com/android/maven2/androidx/compose/runtime/runtime-android/1.13.1/runtime-android-1.13.1-sources.jar

## Related

- [State](./state.md)
- [snapshotFlow](./snapshotflow.md)
