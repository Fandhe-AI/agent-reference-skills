---
source: https://docs.expo.dev/modules/v2/reference/concurrency/
---

# Expo Modules API 2.0: Concurrency

> **Warning**: Expo Modules API 2.0 is in beta and available in **SDK 59 and later**. Its API can still change.

JavaScript calls module functions on the JavaScript thread. Move long work such as file I/O or hashing to another thread.

## Signature / Usage

### Off the JavaScript thread (Kotlin and Swift)

`suspend` / `async` functions also start on the JavaScript thread. Kotlin uses `withContext`; Swift uses `.concurrent` (only on `async` functions):

```kotlin
@JS
suspend fun getInstallationTimeAsync(): Double = withContext(Dispatchers.IO) {
  // Runs on a thread for I/O work.
}
```

```swift
@JS(.concurrent)
func getInstallationTimeAsync() async throws -> Double {
  // Runs on the concurrent thread pool.
}
```

For main-thread APIs, use `withContext(Dispatchers.Main)` (Kotlin) or add `@MainActor` to an `async` function (Swift).

## Options / Props

| Option | Language | Behavior |
| --- | --- | --- |
| `@JS(.concurrent)` | Swift | Body runs on the concurrent pool; conversions stay on the JavaScript thread. |
| `@JS(.withAsync(name))` | Swift | Also exports a promise-returning variant. |
| `@JS @MainActor` | Swift | Runs on the main thread. |
| `.availableInWorklets` | Swift | Module or shared object class is available in worklet runtimes. |

### Asynchronous variants (Swift only)

```swift
@JS("readTextSync", .withAsync("readText"))
func readText(path: String) throws -> String {
  // ...
}
```

The body must be safe on any thread, the function can't be isolated to a global actor, and the name must be a string literal.

### Isolation of `@JS` members (Swift)

`@ExpoModule`, `@SharedObject`, and `@JSClass` add `@JavaScriptActor` to `@JS` members, except `.concurrent`, `.withAsync`, `nonisolated`, and other-global-actor members. Lifecycle hooks and `.concurrent` bodies can't use these members synchronously (`await self.x` compiles but doesn't move to the JavaScript thread). Keep shared state behind a lock and mark the property `nonisolated`:

```swift
@ExpoModule("MyModule")
public final class MyModule: Module {
  private let storedLocale = Mutex("en")

  @JS
  nonisolated var locale: String {
    get { storedLocale.withLock { $0 } }
    set { storedLocale.withLock { $0 = newValue } }
  }

  public override func didCreate() {
    locale = Locale.current.identifier
  }

  @JS(.concurrent)
  func translate(_ text: String) async -> String {
    let locale = self.locale
    // ...
  }
}
```

## Notes

- JavaScript values are valid only on the JavaScript thread: `.concurrent` and `.withAsync` functions can't take or return them, and `async` functions can't return them.
- `@ExpoModule` and `@SharedObject` (and root `@JSClass` classes) add `@unchecked Sendable`, so the compiler doesn't check mutable state. Subclasses get a warning until they redeclare it.
- `Mutex` of `ExpoModulesCore` is deprecated for deployment targets iOS 18+; use `Mutex` of the Synchronization framework.
- In worklet runtimes, `@JS` members run on that runtime's thread, possibly concurrently with the JavaScript thread; add `.availableInWorklets` only for thread-safe members.
- Source: https://docs.expo.dev/modules/v2/reference/concurrency/ (docs/pages/modules/v2/reference/concurrency.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Modules](./modules.md)
- [Shared objects](./shared-objects.md)
