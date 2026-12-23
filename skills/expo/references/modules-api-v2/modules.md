---
source: https://docs.expo.dev/modules/v2/reference/modules/
---

# Expo Modules API 2.0: Modules

> **Warning**: Expo Modules API 2.0 is in beta and available in **SDK 59 and later**. Its API can still change.

A module is a class with `@ExpoModule` (Kotlin annotation or Swift macro). Its members with `@JS` are available in JavaScript.

## Signature / Usage

### Declare a module (Kotlin and Swift)

```kotlin
import io.github.expo.modules.v2.ExpoModule
import io.github.expo.modules.v2.JS
import io.github.expo.modules.v2.Module

@ExpoModule("MyModule")
class MyModule : Module() {
  @JS
  fun add(a: Int, b: Int): Int = a + b
}
```

```swift
import ExpoModulesCore

@ExpoModule("MyModule")
public final class MyModule: Module {
  @JS
  func add(a: Int, b: Int) -> Int {
    a + b
  }
}
```

The argument of `@ExpoModule` is the JavaScript name; without it, the class name. In Swift, make the module class `public` (autolinking can use only `public` and `open` classes).

### Functions (Kotlin and Swift)

`@JS` exports a function under its native name; pass another name as the first argument:

```kotlin
@JS("import")
fun importKey(key: String): Boolean {
  // ...
}
```

```swift
@JS("import")
func importKey(key: String) -> Bool {
  // ...
}
```

### Asynchronous functions (Kotlin and Swift)

A `suspend` / `async` function returns a promise. A synchronous function can also return a `Promise` (Kotlin) or a `Task` (Swift):

```kotlin
@JS
fun getUptimeAsync(): Promise<Double> =
  Promise.resolve(SystemClock.uptimeMillis().toDouble())
```

```swift
@JS
func readTextAsync(path: String) -> Task<String, any Error> {
  Task {
    try String(contentsOfFile: path, encoding: .utf8)
  }
}
```

### Properties and constants (Kotlin and Swift)

A `@JS` property is read like an object property (the getter runs on each read), and a `var` can also be set from JavaScript.

A constant is stored on the JavaScript object on first read. Kotlin: `@Constant` on a read-only `@JS` property. Swift: `.cached` on a getter-only computed property.

```kotlin
@JS
@Constant
val isSupported: Boolean
  get() = true
```

```swift
@JS(.cached)
var isSupported: Bool {
  true
}
```

## Options / Props

| Declaration | Kotlin | Swift | Behavior |
| --- | --- | --- | --- |
| `@ExpoModule("Name")` | Yes | Yes | JavaScript module name |
| `@JS("name")` | Yes | Yes | Exports a function or property under another name |
| `@JS(.cached)` / `@Constant` | `@Constant` | `.cached` | Constant value |
| `@JS(symbol:)` | No | Yes | Binds under a symbol |

### Optional parameters (Swift)

JavaScript can leave out a trailing run of parameters that have a default value or an optional type. A trailing `undefined` counts as left out; an `undefined` followed by another argument converts as a value (`nil` for an optional, an error otherwise).

```swift
@JS
func formatPrice(_ amount: Double, _ fractionDigits: Int = 2, _ currency: String? = "USD") -> String {
  // ...
}
```

```ts
MyModule.formatPrice(5); // fractionDigits: 2, currency: "USD"
MyModule.formatPrice(5, undefined); // fractionDigits: 2, currency: "USD"
MyModule.formatPrice(5, 0, null); // fractionDigits: 0, currency: nil
MyModule.formatPrice(5, undefined, 'EUR'); // Throws, because fractionDigits isn't optional
```

### Symbol keys (Swift only)

```swift
@JS(symbol: .toStringTag)
var tag: String {
  "MyModule"
}
```

## Notes

- Two `@JS` members with the same JavaScript name on one object are a build error. Two members under the same symbol are too, and an initializer can't have a symbol.
- In Swift, a type that can't convert is a build error.
- In Swift, a module is `undefined` in worklet runtimes unless it has `.availableInWorklets`.
- In Swift, `.cached` on a function, an initializer, a stored property, a property with a setter, or a `lazy var` is a build error. Each runtime runs the getter once. A `@JS lazy var` is also a constant, but two runtimes can read it first at the same time (data race), so use `.cached` for properties that more than one runtime can read.
- An asynchronous function starts on the JavaScript thread; see concurrency.md to move work off it.
- Source: https://docs.expo.dev/modules/v2/reference/modules/ (docs/pages/modules/v2/reference/modules.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Types](./types.md)
- [Concurrency](./concurrency.md)
- [Module API Reference (DSL)](../modules-api/module-api.md)
