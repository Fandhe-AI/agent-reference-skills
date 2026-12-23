---
source: https://docs.expo.dev/modules/v2/migrate/from-v1/
---

# Expo Modules API 2.0: Migrate from the module definition DSL

> **Warning**: Expo Modules API 2.0 is in beta and available in **SDK 59 and later**. Its API can still change.

Modules can migrate one at a time, and one platform before the other. JavaScript code doesn't change while names stay the same (exception: Swift events without a payload).

## Signature / Usage

1. Android: turn on 2.0 in **android/build.gradle** (see get-started.md).
2. **expo-module.config.json**: remove migrated modules from `android.modules`. On iOS, autolinking scans for `@ExpoModule` only when there is no `apple.modules` list; remove it when every iOS module uses 2.0, otherwise keep it including the migrated module.
3. Delete `definition()`, add `@ExpoModule` with the `Name` value, and replace each component with a declaration.

### Before (`expo-haptics`)

```kotlin
class HapticsModule : Module() {
  override fun definition() = ModuleDefinition {
    Name("ExpoHaptics")

    AsyncFunction("impactAsync") { style: String ->
      vibrate(HapticsImpactType.fromString(style))
    }

    AsyncFunction("performHapticsAsync") { type: HapticType ->
      val view = appContext.currentActivity?.findViewById<View>(android.R.id.content)
      view?.performHapticFeedback(type.toHapticFeedbackType())
    }.runOnQueue(Queues.MAIN)
  }
}
```

```swift
public class HapticsModule: Module {
  public func definition() -> ModuleDefinition {
    Name("ExpoHaptics")

    AsyncFunction("impactAsync") { (style: ImpactStyle) in
      let generator = UIImpactFeedbackGenerator(style: style.toFeedbackStyle())
      generator.prepare()
      generator.impactOccurred()
    }
    .runOnQueue(.main)
  }
}
```

### After

The Kotlin module now takes the `ImpactStyle` enum, and `vibrate` moves off the JavaScript thread:

```kotlin
@ExpoModule("ExpoHaptics")
class HapticsModule : Module() {
  @JS
  suspend fun impactAsync(style: ImpactStyle): Unit = vibrate(style.vibration)

  @JS
  suspend fun performHapticsAsync(type: HapticType): Unit = withContext(Dispatchers.Main) {
    currentActivity
      ?.findViewById<View>(android.R.id.content)
      ?.performHapticFeedback(type.toHapticFeedbackType())
  }

  private suspend fun vibrate(type: VibrationType): Unit = withContext(Dispatchers.IO) {
    // Call the vibrator service.
  }
}
```

```swift
@ExpoModule("ExpoHaptics")
public class HapticsModule: Module {
  @JS
  @MainActor
  func impactAsync(style: ImpactStyle) async {
    let generator = UIImpactFeedbackGenerator(style: style.toFeedbackStyle())
    generator.prepare()
    generator.impactOccurred()
  }
}
```

## Options / Props

| DSL | Kotlin | Swift |
| --- | --- | --- |
| `Name` | `@ExpoModule("…")` | `@ExpoModule("…")` |
| `Function` / `AsyncFunction` | `@JS fun` / `@JS suspend fun` | `@JS func` / `async` |
| `.runOnQueue` (main) | `withContext(Dispatchers.Main)` | `@MainActor` |
| `Constant` / `Property` | `@JS @Constant val` / `@JS val`, `var` | `@JS(.cached)` / `@JS var` |
| `Events` + `sendEvent` | `@Event` on `event<T>()` | `@Event` on a function-typed `var` |
| `OnStartObserving` / `OnStopObserving` | args of `event<T>()` | `didStartListening` / `didStopListening` |
| `OnCreate` / `OnDestroy` | `by lazy` / `onDestroy()` | `didCreate()` / `willDestroy()` |
| `Class` + `Constructor` | `@ExpoSharedObject` + `@JS constructor` | `@SharedObject` + `@JS init` |
| `Record` with `@Field` | `@Record` data class | `@Record` struct |
| `Either` | `@Union` sealed type | `@Union` enum |
| `JavaScriptFunction` argument | lambda parameter | closure parameter |
| `appContext.reactContext` / `currentActivity` | `reactContext` / `androidContext` / `currentActivity` | Not applicable |
| Other `appContext` properties | `legacyAppContext` | `appContext` |
| `OnActivityResult`, `OnNewIntent` | React Native listeners | Not applicable |
| `OnAppEntersForeground` and similar | Not applicable | `appWillEnterForeground()` and similar |
| `OnAppContextDestroys` | Not applicable | Keep in `definition()` |

Kotlin annotations and `Module` come from `io.github.expo.modules.v2` (context properties from `.react`, `legacyAppContext` from `expo.modules.v2`).

### Events without a payload

The DSL sends an empty object; a Swift `() -> Void` event sends `undefined`, so `({ level }) => {}` throws `TypeError`. Keep the empty object with an empty record:

```swift
@Record
struct EmptyEvent {}

@ExpoModule("MyModule")
public final class MyModule: Module {
  @Event
  var onReady: (EmptyEvent) -> Void

  private func notifyReady() {
    onReady(EmptyEvent())
  }
}
```

## Notes

- A DSL `AsyncFunction` runs on a background thread; a 2.0 function starts on the JavaScript thread. Move long work with `withContext` or `.concurrent`.
- Kotlin: import `Enumerable` from `io.github.expo.modules.v2`, and make every enum passed to or from JavaScript implement it, or R8 can strip entries in release builds.
- Types without a 2.0 conversion are listed in types.md.
- Source: https://docs.expo.dev/modules/v2/migrate/from-v1/ (docs/pages/modules/v2/migrate/from-v1.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Overview](./overview.md)
- [Lifecycle and app context](./lifecycle.md)
- [Module API Reference (DSL)](../modules-api/module-api.md)
