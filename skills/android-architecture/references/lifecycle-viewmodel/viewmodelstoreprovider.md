# ViewModelStoreProvider

Compose APIs for creating `ViewModelStore` instances scoped to an arbitrary UI position (e.g. a `HorizontalPager` page or a `LazyList` item) rather than the ambient `LocalViewModelStoreOwner`, so per-item ViewModels survive configuration changes. `rememberViewModelStoreOwner()` without a `provider` clears its store when the composable leaves the composition; owners keyed on a hoisted provider are cleared per key via `clearKey` / `clearAllKeys`.

## Signature / Usage

```kotlin
// androidx.lifecycle.viewmodel (module lifecycle-viewmodel-savedstate)
public class ViewModelStoreProvider(
    parentOwner: ViewModelStoreOwner?,
    parentKey: Any? = null,
    defaultArgs: SavedState = savedState(),
    defaultCreationExtras: CreationExtras = parentOwner.defaultViewModelCreationExtras,
    defaultFactory: ViewModelProvider.Factory = parentOwner.defaultViewModelProviderFactory,
)

// androidx.lifecycle.viewmodel.compose (module lifecycle-viewmodel-compose)
@Composable
public fun rememberViewModelStoreProvider(
    parent: ViewModelStoreOwner? = checkNotNull(LocalViewModelStoreOwner.current),
    defaultArgs: SavedState = savedState(),
    defaultCreationExtras: CreationExtras = parent.defaultViewModelCreationExtras,
    defaultFactory: ViewModelProvider.Factory = parent.defaultViewModelProviderFactory,
): ViewModelStoreProvider

@Composable
public fun rememberViewModelStoreProvider(
    key: Any?,
    parent: ViewModelStoreOwner? = checkNotNull(LocalViewModelStoreOwner.current),
    defaultArgs: SavedState = savedState(),
    defaultCreationExtras: CreationExtras = parent.defaultViewModelCreationExtras,
    defaultFactory: ViewModelProvider.Factory = parent.defaultViewModelProviderFactory,
): ViewModelStoreProvider

@Composable
public fun rememberViewModelStoreOwner(
    parent: ViewModelStoreOwner? = checkNotNull(LocalViewModelStoreOwner.current),
    savedStateRegistryOwner: SavedStateRegistryOwner? = LocalSavedStateRegistryOwner.current,
    defaultArgs: SavedState = savedState(),
    defaultCreationExtras: CreationExtras = parent.defaultViewModelCreationExtras,
    defaultFactory: ViewModelProvider.Factory = parent.defaultViewModelProviderFactory,
): ViewModelStoreOwner

@Composable
public fun rememberViewModelStoreOwner(
    provider: ViewModelStoreProvider,
    savedStateRegistryOwner: SavedStateRegistryOwner? = LocalSavedStateRegistryOwner.current,
): ViewModelStoreOwner

@Composable
public fun rememberViewModelStoreOwner(
    key: Any?,
    provider: ViewModelStoreProvider,
    savedStateRegistryOwner: SavedStateRegistryOwner? = LocalSavedStateRegistryOwner.current,
): ViewModelStoreOwner
```

```kotlin
@Composable
fun RememberViewModelStoreOwnerSample() {
    // Create a ViewModelStoreOwner scoped to this specific call site.
    // When this composable leaves the composition,
    // the associated ViewModelStore will be cleared.
    val scopedOwner = rememberViewModelStoreOwner()

    CompositionLocalProvider(LocalViewModelStoreOwner provides scopedOwner) {
        // This ViewModel is scoped to `scopedOwner`.
        // It will survive configuration changes but will be cleared when
        // the composable is removed from the UI tree.
        val viewModel = viewModel { TestViewModel("scoped_data") }
        // Use the ViewModel.
    }
}
```

```kotlin
@Composable
fun RememberViewModelStoreProviderSample() {
    val storeProvider = rememberViewModelStoreProvider()
    val pages = listOf("Page 1", "Page 2", "Page 3")

    HorizontalPager(state = rememberPagerState { pages.size }) { page ->
        // Create a ViewModelStoreOwner for the specific page using the provider.
        val pageOwner = rememberViewModelStoreOwner(provider = storeProvider, key = page)

        CompositionLocalProvider(LocalViewModelStoreOwner provides pageOwner) {
            val pageViewModel = viewModel { TestViewModel(pages[page]) }
            // Use pageViewModel.
        }
    }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `parent` (Composable `rememberViewModelStoreProvider` / `rememberViewModelStoreOwner`) | `ViewModelStoreOwner?` | `checkNotNull(LocalViewModelStoreOwner.current)` | Parent whose store retains the child across configuration changes. |
| `parentOwner` (`ViewModelStoreProvider` constructor) | `ViewModelStoreOwner?` | none — must always be passed explicitly | Parent whose store retains the child across configuration changes; an explicit `null` creates an independent root provider that must be cleared manually via `clearAllKeys()`. |
| `parentKey` | `Any?` | `null` | Identifier scoping the provider's own state within `parentOwner`; providers sharing the same key share state. |
| `key` (on `rememberViewModelStoreProvider`) | `Any?` | call-site composite key (overload without `key`) | Identifier isolating the provider; calls with the same `key` and `parent` share the same internal state. A change recreates the provider. |
| `key` (on `rememberViewModelStoreOwner`) | `Any?` | call-site composite key | Identifier for the child store within the provider; the same `key` + `provider` pair yields the same owner and shared ViewModels (e.g. across recompositions of the same Pager page). |
| `savedStateRegistryOwner` | `SavedStateRegistryOwner?` | `LocalSavedStateRegistryOwner.current` | Delegate for saved-state support in the scope; `null` disables it for ViewModels created there. |
| `defaultArgs` | `SavedState` | `savedState()` | Default arguments merged into `defaultCreationExtras` for ViewModels created in this scope; on Android, `SavedState` is a `Bundle` typealias. |
| `defaultCreationExtras` | `CreationExtras` | parent's default extras | Extra creation parameters made available to `defaultFactory`. |
| `defaultFactory` | `ViewModelProvider.Factory` | parent's default factory | Factory used to instantiate ViewModels created in this scope. |

## Notes

- Two artifacts: `ViewModelStoreProvider` itself lives in `androidx.lifecycle.viewmodel` (module `lifecycle-viewmodel-savedstate`); `rememberViewModelStoreProvider` / `rememberViewModelStoreOwner` are Composable wrappers in `androidx.lifecycle.viewmodel.compose` (module `lifecycle-viewmodel-compose`).
- Added in Lifecycle 2.11.0 (June 2026) as "Scoped ViewModels in Compose".
- Lifecycle 2.11.0 also adds `ViewModelStoreOwner(...)` factory overloads in `lifecycle-viewmodel-savedstate` (package `androidx.lifecycle.viewmodel`, `@JvmName("create") @JvmOverloads`), three overloads: `ViewModelStoreOwner(viewModelStore: ViewModelStore, defaultArgs: SavedState = savedState(), defaultCreationExtras: CreationExtras = CreationExtras.Empty, defaultFactory: Factory = SavedStateViewModelFactory())`; a variant that adds `savedStateRegistryOwner: SavedStateRegistryOwner` after `viewModelStore`; and a variant that adds `savedStateRegistry: SavedStateRegistry, lifecycle: Lifecycle` after `viewModelStore`. The latter two return an owner that also acts as a `SavedStateRegistryOwner`, for ViewModels that use `SavedStateHandle`.
- The `defaultViewModelCreationExtras` / `defaultViewModelProviderFactory` extensions used in the defaults above are described in viewmodelprovider-factory.md.
- `rememberViewModelStoreOwner(parent, ...)` (no `provider`) is scoped to its call site: ViewModels are cleared when the composable leaves the composition, and survive configuration changes if `parent` does.
- `rememberViewModelStoreOwner(provider)` (no `key`) delegates to the keyed overload with a call-site key, so the clearing behavior below applies to it too.
- With `rememberViewModelStoreOwner(key, provider)`, the `ViewModelStore` is **not** automatically cleared just because that call site leaves the composition — call `ViewModelStoreProvider.clearKey` (or `clearAllKeys`) for it. A provider created by `rememberViewModelStoreProvider` also calls `clearAllKeys()` when the provider itself leaves the composition while the current `Lifecycle` is at least `CREATED` (so rotation, which passes through `DESTROYED`, does not clear it).
- Must explicitly re-provide the returned owner via `CompositionLocalProvider(LocalViewModelStoreOwner provides storeOwner) { ... }` for `viewModel()` / `hiltViewModel()` to pick it up in descendants.
- Source (primary, signatures and KDoc): Google Maven sources jar https://dl.google.com/android/maven2/androidx/lifecycle/lifecycle-viewmodel-savedstate/2.11.1/lifecycle-viewmodel-savedstate-2.11.1-sources.jar (`commonMain/androidx/lifecycle/viewmodel/ViewModelStoreProvider.kt`, `ViewModelStoreOwnerFactory.kt`).
- Source (examples): https://developer.android.com/topic/libraries/architecture/viewmodel/viewmodel-apis (fetched 2026-12-23).
- Source (Compose signatures and KDoc): Google Maven sources jar https://dl.google.com/android/maven2/androidx/lifecycle/lifecycle-viewmodel-compose/2.11.1/lifecycle-viewmodel-compose-2.11.1-sources.jar (`RememberViewModelStoreOwner.kt`, `RememberViewModelStoreProvider.kt`).
- Release notes: https://developer.android.com/jetpack/androidx/releases/lifecycle (2.11.0). The API reference pages on developer.android.com are not fetchable, so the sources jar above is the basis for this page.

## Related

- [viewModel() (Compose)](./viewmodel-compose.md)
- [ViewModel Scoping APIs](./viewmodel-scoping-apis.md)
- [LocalLifecycleOwner](./locallifecycleowner.md)
