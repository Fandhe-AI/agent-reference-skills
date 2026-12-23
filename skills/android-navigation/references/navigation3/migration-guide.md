# Migrate from Navigation 2 to Navigation 3

A single, atomic migration path from `NavController`/`NavHost` (Navigation Compose 2.x) to Navigation 3's state-based back stack. It assumes one or more top-level routes (e.g. bottom-nav destinations), each owning its own back stack, and does not support incremental (partial) migration.

## Signature / Usage

Routes implement `NavKey` instead of being plain `@Serializable` classes, and the `NavGraphBuilder` DSL (`composable<T>` / `navigation<T>` / `dialog<T>`) becomes `entryProvider` / `entry`; a `dialog<RouteD>` destination becomes `entry<RouteD>` with `DialogSceneStrategy` metadata:

```kotlin
// ...
import androidx.navigation3.runtime.EntryProviderScope
import androidx.navigation3.runtime.NavKey
import androidx.navigation3.runtime.entryProvider
import androidx.navigation3.scene.DialogSceneStrategy
// ...

@Serializable data class RouteA(val id: String) : NavKey
@Serializable data object RouteB : NavKey
@Serializable data object RouteD : NavKey

val entryProvider = entryProvider {
    entry<RouteA>{ key -> ScreenA(title = "Screen has ID: ${key.id}") }
    featureBSection()
    entry<RouteD>(metadata = DialogSceneStrategy.dialog()){ ScreenD() }
}

fun EntryProviderScope<NavKey>.featureBSection() {
    entry<RouteB> { ScreenB() }
}
```

Replace `NavHost` with `NavDisplay`, driven by the app-owned `NavigationState` / `Navigator` instead of `NavController`:

```kotlin
NavDisplay(
    entries = navigationState.toEntries(entryProvider),
    onBack = { navigator.goBack() },
    sceneStrategies = remember { listOf(DialogSceneStrategy()) }
)
```

Deep links move out of the navigation graph. Before (Navigation 2):

```kotlin
composable<RouteA>(
    deepLinks = listOf(
        navDeepLink { uriPattern = "www.example.com/user/{id}" }
    )
) {
    // ...
}
```

After (Navigation 3), define a `UriDeepLinkMatcher` for the route:

```kotlin
val userMatcher = UriDeepLinkMatcher(
    DeepLinkUri("www.example.com/user/{id}"),
    serializer<RouteA>()
)
```

Then match the incoming intent in the Activity's `onCreate` (and `onNewIntent`) and initialize the back stack:

```kotlin
val deepLinkMatchers: List<DeepLinkMatcher<*, *>> = listOf(
    userMatcher,
)

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        val request = DeepLinkRequest(intent = intent)
        val matchResult = deepLinkMatchers
            .mapNotNull { it.match(request) }
            .maxOrNull()

        val backStack = when (matchResult) {
            null -> listOf(HomeKey)
            is BackStackMatchResult<*, *> -> {
                @Suppress("UNCHECKED_CAST")
                matchResult.backStack as List<NavKey>
            }
            else -> listOf(matchResult.key)
        }

        // Use backStack with NavDisplay
    }
}
```

## Options / Props

| Navigation 2 (`NavController`) | Navigation 3 equivalent |
|------|-------------|
| `navigate(route)` | `navigator.navigate(route)` (app-owned `Navigator` wrapping `NavigationState`) |
| `popBackStack()` | `navigator.goBack()` |
| `previousBackStackEntry.savedStateHandle.set()` | `ResultEventBus.sendResult()` |
| `currentBackStackEntry.savedStateHandle.getLiveData()` / `getStateFlow()` | `ResultEffect` (event-based) / `ResultEventBus.conflateAsState()` (state-based) |
| `currentBackStack` | `navigationState.backStacks[topLevelRoute]` |
| `currentBackStackEntry` / `currentBackStackEntryAsState()` / `currentBackStackEntryFlow` / `currentDestination` | `navigationState.backStacks[topLevelRoute].last()` |
| `currentBackStackEntryAsState()` + `hierarchy` check for the selected navigation bar item | `key == navigationState.topLevelRoute` |
| `composable<T> { }` | `entry<T> { key -> }` inside `entryProvider { }` |
| `navigation<BaseRoute>(startDestination) { }` | Deleted — no nested graphs; register the child routes directly |
| `dialog<T> { }` | `entry<T>(metadata = DialogSceneStrategy.dialog()) { }` |
| `NavHost(navController, startDestination) { }` | `NavDisplay(entries = ..., onBack = ..., sceneStrategies = ...)` |

## Notes

- Steps, in order: (1) add `androidx.navigation3:navigation3-runtime`/`navigation3-ui` and `androidx.lifecycle:lifecycle-viewmodel-navigation3`, and raise `minSdk` to 23 / `compileSdk` to 36; (2) make every route implement `NavKey`; (3) write app-owned `NavigationState` (one `NavBackStack` per top-level route plus the active `topLevelRoute`) and a `Navigator` wrapping it; (4) replace all `NavController` call sites per the table above; (5) convert the `NavGraphBuilder` DSL to `entryProvider`/`entry`, dropping nested `navigation<T>` graphs; (6) swap `NavHost` for `NavDisplay`; (7) migrate deep links; (8) remove Navigation 2 dependencies and imports.
- Migrate string-based routes to strongly-typed (`@Serializable`) routes *before* starting this migration if the app hasn't already.
- Supported out of the box: composable destinations, dialog destinations (via `DialogSceneStrategy`). Bottom sheets, Hilt-based modularized navigation, `ViewModel` arguments, and result-passing between screens are listed as features to check against a recipe (the replacement for Navigation 2 result-passing is `ResultEventBus`, see the table above).
- Not supported by this migration path: multiple levels of nested navigation, destinations shared across more than one back stack, custom destination types.
- Runnable end-to-end samples for this migration and related recipes live in the [android/nav3-recipes](https://github.com/android/nav3-recipes) repository.
- Deep links are managed independently of the navigation UI: define `DeepLinkMatcher`s (and a `DeepLinkSerializer` for custom argument types that previously needed a `NavType` / `typeMap`) and build the initial back stack in the Activity. See [Deep Links in Navigation 3](../deep-links/navigation3-deep-links.md).
- Unlike Navigation 2's `SavedStateHandle`, results sent through `ResultEventBus` do not survive process death. See [Return results](./result-event-bus.md).
- Source: https://developer.android.com/guide/navigation/navigation-3/migration-guide (retrieved 2026-12-23; Navigation 3 1.2.2)
- This is the Android Navigation 3 (Kotlin, `androidx.navigation3`) migration guide — Navigation 2 here refers to Navigation Compose (`androidx.navigation.compose`), not any other framework's routing API.

## Related

- [Navigation 3](./navigation-3.md)
- [NavKey](./navkey.md)
- [entryProvider / entry](./entryprovider.md)
- [NavDisplay](./navdisplay.md)
- [DialogSceneStrategy](./dialogscenestrategy.md)
