# hiltViewModel() Compose artifact/package split

Starting with Hilt 1.3.0, the `hiltViewModel()` APIs for Jetpack Compose moved out of `androidx.hilt:hilt-navigation-compose` into a dedicated artifact so that using `hiltViewModel()` no longer transitively pulls in `androidx.navigation`.

## Signature / Usage

```kotlin
// Before Hilt 1.3.0
// build.gradle.kts: implementation("androidx.hilt:hilt-navigation-compose:<version>")
import androidx.hilt.navigation.compose.hiltViewModel

// Hilt 1.3.0+
// build.gradle.kts: implementation("androidx.hilt:hilt-lifecycle-viewmodel-compose:<version>")
import androidx.hilt.lifecycle.viewmodel.compose.hiltViewModel
```

```kotlin
// androidx.hilt.lifecycle.viewmodel.compose (androidx.hilt 1.4.0+)
@Composable
public fun rememberHiltViewModelFactory(
    delegateFactory: ViewModelProvider.Factory =
        LocalViewModelStoreOwner.current.defaultViewModelProviderFactory
): ViewModelProvider.Factory
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `androidx.hilt:hilt-navigation-compose` | Gradle artifact (pre-1.3.0) | — | Original artifact providing `hiltViewModel()` for Compose (package `androidx.hilt.navigation.compose`); transitively depends on `androidx.navigation`. |
| `androidx.hilt:hilt-lifecycle-viewmodel-compose` | Gradle artifact (1.3.0+) | — | New artifact providing `hiltViewModel()` for Compose (package `androidx.hilt.lifecycle.viewmodel.compose`) without a transitive `androidx.navigation` dependency. |
| `rememberHiltViewModelFactory(delegateFactory)` | `@Composable` function (1.4.0+) | default factory of `LocalViewModelStoreOwner.current` | Remembers a factory that creates `@HiltViewModel` classes; pass it to `viewModel(factory = ...)` or `rememberViewModelStoreOwner(defaultFactory = ...)`. `delegateFactory` is the fallback for other ViewModels. |

## Notes

- Introduced in Hilt `1.3.0-alpha02` (July 2, 2025) and released as stable in `1.3.0` (September 10, 2025).
- Both the Gradle coordinate and the Kotlin package changed; upgrading requires updating the dependency declaration and the `hiltViewModel` import, not just a version bump.
- The `hiltViewModel()` behavior itself (scoping to the current navigation destination, `@HiltViewModel` requirement, Navigation 3 usage) is unchanged — only where it is published from changed. See `@HiltViewModel` / `hiltViewModel()`.
- The `hiltViewModel()` overloads in `androidx.hilt.navigation.compose` are `@Deprecated` ("Moved to package: androidx.hilt.lifecycle.viewmodel.compose"), as of the 1.4.0 sources.
- `rememberHiltViewModelFactory` binds to `LocalContext`, which should normally be an `@AndroidEntryPoint` component.
- `androidx.hilt` 1.4.0 (July 01, 2026) requires KGP 2.2.0+ (1.4.0-alpha01); with Compose it compiles against compileSdk 37, so a minimum AGP 9.2.0 is required (1.4.0-beta01).
- Source (signatures and KDoc): Google Maven sources jars https://dl.google.com/android/maven2/androidx/hilt/hilt-lifecycle-viewmodel-compose/1.4.0/hilt-lifecycle-viewmodel-compose-1.4.0-sources.jar and https://dl.google.com/android/maven2/androidx/hilt/hilt-navigation-compose/1.4.0/hilt-navigation-compose-1.4.0-sources.jar
- Release notes: https://developer.android.com/jetpack/androidx/releases/hilt (1.3.0, 1.4.0; fetched 2026-12-23).

## Related

- [@HiltViewModel / hiltViewModel()](./hilt-view-model.md)
- [Use Hilt with other Jetpack libraries](./hilt-jetpack.md)
