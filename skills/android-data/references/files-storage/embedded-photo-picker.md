# Embedded Photo Picker

`androidx.photopicker` API (backed by the platform `android.widget.photopicker` classes) that embeds the system Photo Picker UI directly inside the app's own view or Compose hierarchy via a `SurfaceView`-hosted session, instead of launching it as a separate activity like the classic `PickVisualMedia` contract.

## Signature / Usage

The `androidx.photopicker` embedded artifacts have **no stable release**; the coordinates below are `1.0.0-beta01` (beta).

```kotlin
dependencies {
    // For apps using Jetpack Compose (recommended)
    implementation("androidx.photopicker:photopicker-embedded-compose:1.0.0-beta01")

    // For apps using Views
    implementation("androidx.photopicker:photopicker-embedded:1.0.0-beta01")
}
```

Jetpack Compose:

```kotlin
import androidx.compose.runtime.rememberCoroutineScope
import androidx.photopicker.embedded.compose.EmbeddedPhotoPicker
import androidx.photopicker.embedded.compose.rememberEmbeddedPhotoPickerState

val coroutineScope = rememberCoroutineScope()
val pickerState = rememberEmbeddedPhotoPickerState(
    onUriPermissionGranted = { uris ->
        _attachments.value += uris
    },
    onUriPermissionRevoked = { uris ->
        _attachments.value -= uris
    },
    onSelectionComplete = {
        // Hide the embedded photo picker after the user finishes selecting media.
    },
    onError = { throwable ->
        // Handle session errors.
    },
)

EmbeddedPhotoPicker(
    state = pickerState,
)
```

Deselect from the app's own UI:

```kotlin
coroutineScope.launch {
    // Signal unselected media to the embedded photo picker.
    pickerState.deselectUris(uris)
    // Remove the URIs from your app's selected media state.
    _attachments.value -= uris
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `EmbeddedPhotoPicker(state, modifier, provider, embeddedPhotoPickerFeatureInfo)` | `@Composable` function (`androidx.photopicker.embedded.compose`) | — | Hosts the remote picker `SurfaceView` in the Compose tree and drives its lifecycle from `state`. |
| `rememberEmbeddedPhotoPickerState(initialExpandedValue, initialMediaSelection, onError, onUriPermissionGranted, onUriPermissionRevoked, onSelectionComplete)` | `@Composable` function returning `EmbeddedPhotoPickerState` | — | Creates and remembers the state object, wiring the selection/error callbacks. |
| `EmbeddedPhotoPickerState.isExpanded` | `var Boolean` | `false` | Toggles the picker between collapsed and expanded (album grid, profile selector) presentation. |
| `EmbeddedPhotoPickerState.selectedMedia` | `Set<Uri>` (read-only) | `emptySet()` | Currently selected media Uris, updated internally on grant/revoke. |
| `EmbeddedPhotoPickerState.deselectUri(uri)` / `deselectUris(uris)` | `suspend fun` | — | Requests the picker deselect item(s) previously granted through this session. |
| `EmbeddedPhotoPickerView` (`androidx.photopicker.embedded`, `@ExperimentalPhotoPickerApi`) | `ViewGroup` | — | Non-Compose (Views) equivalent; call `setProvider()` and `setEmbeddedPhotoPickerFeatureInfo()`, and register an `EmbeddedPhotoPickerStateChangeListener` via `addEmbeddedPhotoPickerStateChangeListener()`. |
| `EmbeddedPhotoPickerProviderFactory.create(context)` | static method → `EmbeddedPhotoPickerProvider` | — | Platform (`android.widget.photopicker`) entry point that binds to the picker service; used internally by both the Compose and Views wrappers, or directly for custom integrations. |
| `EmbeddedPhotoPickerProvider.openSession(hostToken, displayId, width, height, featureInfo, clientExecutor, callback)` | method | — | Requests a new session; the resulting `EmbeddedPhotoPickerSession` arrives via `callback.onSessionOpened()`. |
| `EmbeddedPhotoPickerClient` | interface | — | Callback interface: `onSessionOpened(session)`, `onSessionError(throwable)`, `onUriPermissionGranted(uris)`, `onUriPermissionRevoked(uris)`, `onSelectionComplete()`. |
| `EmbeddedPhotoPickerSession` | interface | — | Handle for a running session: `getSurfacePackage()`, `notifyResized(w, h)`, `notifyVisibilityChanged(visible)`, `notifyConfigurationChanged(config)`, `notifyPhotoPickerExpanded(expanded)`, `requestRevokeUriPermission(uris)`, `close()`. |
| `EmbeddedPhotoPickerFeatureInfo.Builder` | builder | mime types `["image/*", "video/*"]`, `maxSelectionLimit=100` | Configures mime-type filter, `setAccentColor`, `setOrderedSelection`, `setMaxSelectionLimit` (≤ 100), `setPreSelectedUris`, `setThemeNightMode`, `setLaunchTab`, `setPickerLaunchedInExpandedState`, `setCollapsedModeScrollingEnabled`, `setRequestLocationMetadata`. Some need newer platform versions; see Notes. |

## Notes

- Requires Android 14 (API level 34, `Build.VERSION_CODES.UPSIDE_DOWN_CAKE`) with SDK Extensions version 15+; the Compose/Views entry points are annotated `@RequiresExtension(extension = UPSIDE_DOWN_CAKE, version = 15)`.
- Some capabilities need more: preselected URIs and ordered selection (API 36, or API 34 with Extensions 15), launching expanded (API 37, or API 34 with Extensions 21), launch tab / collapsed-mode scrolling / expanded selection bar visibility / location metadata (API 37.1, or API 34 with Extensions 23).
- `1.0.0-beta01` removed `@ExperimentalPhotoPickerComposeApi` and promoted `EmbeddedPhotoPicker`, `EmbeddedPhotoPickerState`, and `rememberEmbeddedPhotoPickerState` to stable APIs (the artifact itself is still beta). The Views class `EmbeddedPhotoPickerView` is still `@ExperimentalPhotoPickerApi`; opt in with `@OptIn(ExperimentalPhotoPickerApi::class)`.
- `1.0.0-alpha03` renamed the artifacts: `photopicker` → `photopicker-embedded` (package `androidx.photopicker.embedded`), `photopicker-compose` → `photopicker-embedded-compose` (package `androidx.photopicker.embedded.compose`). It also added the `onError` callback on the Compose state and removed the `inputs` parameter of `rememberEmbeddedPhotoPickerState` (wrap the call in a `key` block instead).
- The `photopicker-embedded` AAR manifest already declares the `<queries>` element for `com.android.photopicker.core.embedded.EmbeddedService.BIND`, so it is merged into the app's manifest. Code that uses the platform `android.widget.photopicker` provider without this library has to declare it itself.
- Calling `deselectUri` / `deselectUris` does not trigger `onUriPermissionRevoked`; update the app's own selection state manually.
- This is distinct from [Photo Picker](./photo-picker.md)'s `PickVisualMedia` / `PickMultipleVisualMedia` `ActivityResultContract`, which launches the picker as a separate activity and returns once via a callback; the embedded API keeps the picker's UI resident in the caller's own window and view hierarchy across a longer-lived, continuous multi-select session.
- Granted `Uri`s from a session can still have their permission revoked before the caller reads them (e.g. if the user deselects the item); callers must handle `SecurityException` when opening a granted `Uri`.
- Source: https://developer.android.com/training/data-storage/shared/photo-picker/embedded (retrieved 2026-12-23)
- Source: https://developer.android.com/jetpack/androidx/releases/photopicker (retrieved 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/photopicker/photopicker-embedded-compose/1.0.0-beta01/photopicker-embedded-compose-1.0.0-beta01-sources.jar (retrieved 2026-12-23)

## Related

- [Photo Picker](./photo-picker.md)
- [Uri Permission Grants](./uri-permissions.md)
