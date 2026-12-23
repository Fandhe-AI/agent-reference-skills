---
source: https://docs.expo.dev/modules/v2/overview/
---

# Expo Modules API 2.0: Overview

> **Warning**: Expo Modules API 2.0 is in beta and available in **SDK 59 and later**. Its API can still change.

Expo Modules API 2.0 is a new way to write the native side of an Expo module. You write plain Kotlin and Swift declarations and mark the ones that JavaScript can use. A compiler plugin generates the code that binds them to JavaScript.

## Signature / Usage

A module that exports a function, an asynchronous function, and an event (JavaScript loads it with `requireNativeModule('MyModule')`):

```kotlin
import io.github.expo.modules.v2.Event
import io.github.expo.modules.v2.ExpoModule
import io.github.expo.modules.v2.JS
import io.github.expo.modules.v2.Module
import io.github.expo.modules.v2.Record

@Record
data class ProgressEvent(val percent: Double)

@ExpoModule
class MyModule : Module() {
  @JS
  fun greet(name: String): String = "Hi, $name"

  @JS
  suspend fun downloadAsync(url: String) {
    // ...
  }

  @Event(name = "progress")
  private val onProgress = event<ProgressEvent>()
}
```

```swift
import ExpoModulesCore

@Record
struct ProgressEvent {
  var percent: Double
}

@ExpoModule
public final class MyModule: Module {
  @JS
  func greet(name: String) -> String {
    "Hi, \(name)"
  }

  @JS
  func downloadAsync(url: String) async throws {
    // ...
  }

  @Event
  var onProgress: (ProgressEvent) -> Void
}
```

## Options / Props

The annotations in Kotlin and the macros in Swift have the same names.

| Declaration | Effect |
| --- | --- |
| `@ExpoModule` | Turns a class into a module. The module name defaults to the class name. |
| `@JS` | Exports a function or a property to JavaScript. A `suspend` (Kotlin) or `async` (Swift) function returns a promise. |
| `@Event` | Declares an event that the module sends to JavaScript. |
| `@Record` | Declares a type that converts to and from a JavaScript object. |

### Differences from the module definition DSL

| Difference | Detail |
| --- | --- |
| No definition function | The declarations of the class are the module. Names and types are not repeated in `Function` / `AsyncFunction` components. |
| Errors at build time | In Swift, a type that can't convert is a build error. Types that use `Any` convert at runtime instead. |
| Less overhead per call | In Swift, the generated code decodes, calls, and encodes directly, without a dynamic path per call. |
| Records without field wrappers | Kotlin: each `val` / `var` primary constructor parameter is a field. Swift: each stored property except `static`, `private`, `fileprivate`, and `lazy` ones. No `@Field`. |

### Feature support

Kotlin doesn't support every feature available in Swift yet. Every feature below is supported in Swift.

| Feature | Kotlin |
| --- | --- |
| Modules, synchronous and asynchronous functions, properties, constants | Supported |
| Functions that run off the JavaScript thread | Supported |
| Events, shared objects, records, enums, unions | Supported |
| Byte arrays, typed arrays, closure arguments, JavaScript values as arguments | Supported |
| Tuples (in Kotlin, `Pair` and `Triple`, as arrays) | Supported |
| Array buffers (in Kotlin, use a byte array) | Not supported yet |
| Symbol keys | Not supported yet |
| Asynchronous variants of synchronous functions | Not supported yet |
| Inline and blocking events | Not supported yet |
| App lifecycle hooks | Not supported yet |
| Static members of shared objects | Not supported yet |
| JavaScript classes without a shared object | Not supported yet |

## Notes

- The support statuses describe `expo-modules-macros` 0.48.0 (Swift) and `io.github.expo:expo-modules-v2-react` 0.3.2 (Kotlin), from `docs/components/plugins/modules-v2-support/data.ts` at the same commit.
- Not available on the SDK 58 covered by the rest of this skill. For SDK 58, use the module definition DSL (see the modules-api category).
- Source: https://docs.expo.dev/modules/v2/overview/ (docs/pages/modules/v2/overview.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/modules/v2/feature-support/ (docs/pages/modules/v2/feature-support.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Get started](./get-started.md)
- [Migrate from the module definition DSL](./migrate-from-v1.md)
- [Module definition DSL overview](../modules-api/overview.md)
