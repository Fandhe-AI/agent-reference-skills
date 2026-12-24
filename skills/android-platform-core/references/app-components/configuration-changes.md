# Configuration changes and state restoration

By default, a configuration change (screen rotation, language, font size) destroys and recreates the current `Activity`; state must be explicitly saved and restored across that transition. Starting with Android 17 (API level 37), some changes, such as keyboard availability, no longer restart activities by default.

## Signature / Usage

```kotlin
// Automatically saved/restored across configuration change and process death
var userTypedQuery by rememberSaveable(
    typedQuery,
    stateSaver = TextFieldValue.Saver
) {
    mutableStateOf(TextFieldValue(text = typedQuery, selection = TextRange(typedQuery.length)))
}
```

Opt back in to recreation on Android 17 with `android:recreateOnConfigChanges`.

Adapted (not in the official docs): the guide example ends the value with a `|...` placeholder and has `...` as the element body; both are removed.

```xml
<activity
    android:name=".MyActivity"
    android:recreateOnConfigChanges="keyboard|keyboardHidden|navigation|colorMode|touchscreen">
</activity>
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `rememberSaveable` | Compose API | — | Saves lightweight UI state (text input, scroll position) into the instance-state `Bundle`; survives both configuration changes and system-initiated process death. |
| `ViewModel` | androidx class | — | Holds business logic / screen state that survives configuration changes but not process death by itself; combine with `rememberSaveable` or persistent storage for full durability. |

## Notes

- This is the Android platform component API (Kotlin / `android.app`, `android.content`) — distinct from the same-named concept in other skills.
- On a configuration change, the sequence is: original instance `onPause()` → `onStop()` → `onDestroy()`, then new instance `onCreate()` → `onStart()` → `onResume()`.
- Instance-state saving is triggered when the system destroys the activity due to constraints (rotation, low memory) — **not** when the user presses Back, which should discard state.
- `rememberSaveable` is the Compose-first replacement for manually overriding `onSaveInstanceState()` / `onRestoreInstanceState()`; it is not intended for complex or large data — use `ViewModel` plus persistent storage for that.
- `ViewModel` alone does **not** survive process death (only configuration changes); use `SavedStateHandle` (owned by the `android-architecture` skill) for that case.
- Android 17: when a configuration change (for example rotation) is not handled by the app, the previous IME visibility is no longer restored; set `android:windowSoftInputMode` to `stateAlwaysVisible` or request the keyboard in `onCreate()` / `onConfigurationChanged()` if it must stay visible. See [Android 17 platform changes](./android-17-platform-changes.md). Source: https://developer.android.com/about/versions/17/behavior-changes-all (fetched 2026-11-14).
- Multi-window mode (API 24+) can put the app into a config-change notification without full destroy/recreate in some cases; only the focused window is in the Resumed state.

### Android 17: changes that no longer restart activities

- The activity stays active and receives `onConfigurationChanged()` for `CONFIG_KEYBOARD`, `CONFIG_KEYBOARD_HIDDEN`, `CONFIG_NAVIGATION`, `CONFIG_TOUCHSCREEN`, `CONFIG_COLOR_MODE`, and `CONFIG_UI_MODE` (only when changing to or from `UI_MODE_TYPE_DESK`).
- The guide does not state whether this depends on `targetSdkVersion`.
- The manifest example is adapted from the guide by removing its `...` placeholders. List only the values you need; the valid ones are `colorMode`, `keyboard`, `keyboardHidden`, `mcc`, `mnc`, `navigation`, `touchscreen`.
- The guide's list includes `CONFIG_UI_MODE`, but the values listed for `android:recreateOnConfigChanges` have no `uiMode` (they include `mcc` and `mnc`).
- Source: https://developer.android.com/guide/topics/resources/runtime-changes (fetched 2026-12-23).
- Source: https://developer.android.com/guide/topics/manifest/activity-element (fetched 2026-12-23).

## Related

- [Activity lifecycle](./activity-lifecycle.md)
- [Activity](./activity.md)
