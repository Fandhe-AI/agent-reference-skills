---
source: https://docs.expo.dev/modules/v2/reference/lifecycle/
---

# Expo Modules API 2.0: Lifecycle and app context

> **Warning**: Expo Modules API 2.0 is in beta and available in **SDK 59 and later**. Its API can still change.

A module lives as long as the app context, which is destroyed and recreated, for example on reload.

## Signature / Usage

A Swift module overrides the lifecycle hooks of `Module`; a Kotlin module overrides `onDestroy()`:

```kotlin
@ExpoModule("MyModule")
class MyModule : Module() {
  override fun onDestroy() {
    // Release native resources.
  }
}
```

```swift
@ExpoModule("MyModule")
public final class MyModule: Module {
  public override func didCreate() {
    // Set up the module.
  }

  public override func willDestroy() {
    // Release native resources.
  }
}
```

In Kotlin, context properties throw in an `init` block; use them in a function or `by lazy`:

```kotlin
private val preferences by lazy {
  androidContext.getSharedPreferences("settings", Context.MODE_PRIVATE)
}
```

## Options / Props

| Hook | Kotlin | Swift |
| --- | --- | --- |
| Module created | Not available | `didCreate()` |
| Before destroy | `onDestroy()` | `willDestroy()` |
| First / last event listener | `onStartObserving` / `onStopObserving` of the event | `didStartListening(event:)` / `didStopListening(event:)` |
| Foreground, active, background | Not available | `appWillEnterForeground()`, `appDidBecomeActive()`, `appDidEnterBackground()` |

### Kotlin app context

| Property | Description |
| --- | --- |
| `androidContext` / `androidContextOrNull` | Android context (the first throws when unbound) |
| `reactContext` / `reactContextOrNull` | `ReactApplicationContext` |
| `currentActivity` | Current activity or `null` |
| `context` | `ExpoContext`; `context.module<T>()` gets another module or `null` |
| `legacyAppContext` / `legacyAppContextOrNull` | `AppContext` of `expo-modules-core` (permissions, directories, services) |

The context properties come from the `io.github.expo.modules.v2.react` package. Call `context.module<T>()` from the `io.github.expo.modules.v2` package:

```kotlin
private val otherModule by lazy {
  context.module<OtherModule>() ?: throw IllegalStateException("OtherModule isn't installed")
}
```

```kotlin
import expo.modules.v2.legacyAppContext

@JS
fun getCacheDirectory(): String = legacyAppContext.cacheDirectory.path
```

### App lifecycle hooks (Swift only)

```swift
@ExpoModule("MyModule")
public final class MyModule: Module {
  public override func appWillEnterForeground() {
    // The app is about to enter the foreground.
  }

  public override func appDidBecomeActive() {
    // The app became active.
  }

  public override func appDidEnterBackground() {
    // The app entered the background.
  }
}
```

## Notes

- In Swift, put setup code in `didCreate()`, not in an initializer.
- Swift modules and shared objects get a weak, optional `appContext` (`moduleRegistry.get(moduleWithName:)`, `config.documentDirectory`, `config.cacheDirectory`, `utilities?.currentViewController()`).
- Kotlin has no hooks for activity results, new intents, or foreground / background; use React Native listeners such as `LifecycleEventListener`.
- For other DSL lifecycle components, a Swift `@ExpoModule` class can still have a `definition()` function.
- Source: https://docs.expo.dev/modules/v2/reference/lifecycle/ (docs/pages/modules/v2/reference/lifecycle.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Events](./events.md)
- [Android lifecycle listeners](../modules-api/android-lifecycle-listeners.md)
