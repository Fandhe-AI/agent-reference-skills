---
source: https://docs.expo.dev/modules/v2/reference/errors/
---

# Expo Modules API 2.0: Errors

> **Warning**: Expo Modules API 2.0 is in beta and available in **SDK 59 and later**. Its API can still change.

A `@JS` function reports an error by throwing. JavaScript gets an `Error` with the native `message` and a `code`.

## Signature / Usage

```kotlin
import expo.modules.kotlin.exception.CodedException

class InvalidPathException(path: String) :
  CodedException("ERR_INVALID_PATH", "Invalid path: $path", null)

@ExpoModule("MyModule")
class MyModule : Module() {
  @JS
  fun open(path: String) {
    if (path.isEmpty()) {
      throw InvalidPathException(path)
    }
    // ...
  }
}
```

```swift
final class InvalidPathException: GenericException<String> {
  override var code: String {
    "ERR_INVALID_PATH"
  }

  override var reason: String {
    "Invalid path: \(param)"
  }
}

@ExpoModule("MyModule")
public final class MyModule: Module {
  @JS
  func open(path: String) throws {
    if path.isEmpty {
      throw InvalidPathException(path)
    }
    // ...
  }
}
```

```ts
try {
  MyModule.open('');
} catch (error) {
  if (error.code === 'ERR_INVALID_PATH') {
    // ...
  }
}
```

## Options / Props

| Case | Behavior |
| --- | --- |
| Synchronous function | Throws in JavaScript. |
| Asynchronous function | Rejects the promise. In Swift, wrong arguments reject too; in Kotlin, some argument errors (such as wrong count) throw instead. |
| Canceled Kotlin coroutine | Rejects with `ERR_CANCELED`. |
| Kotlin `CodedException` without a code | `ERR_` plus the class name in upper snake case without `Exception`. Other `Throwable`s use the full class name. |
| Swift `Exception` without a code | `ERR_` plus the class name in upper snake case without a trailing `Exception` or `Error`. Other Swift errors have no `code` unless they conform to `JavaScriptThrowable`. |

## Notes

- Set a code by passing it to the `CodedException` constructor (Kotlin) or overriding `code` (Swift).
- The Swift message is the `reason`, plus `→ Caused by:` lines for causes added with `causedBy(_:)`. Kotlin errors also have `nativeStack`.
- Custom error types: subclass `JavaScriptThrowable` (Kotlin) or conform to the `JavaScriptThrowable` protocol (Swift).
- Source: https://docs.expo.dev/modules/v2/reference/errors/ (docs/pages/modules/v2/reference/errors.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Modules](./modules.md)
- [Types](./types.md)
