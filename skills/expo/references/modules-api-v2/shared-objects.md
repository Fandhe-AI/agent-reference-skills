---
source: https://docs.expo.dev/modules/v2/reference/shared-objects/
---

# Expo Modules API 2.0: Shared objects

> **Warning**: Expo Modules API 2.0 is in beta and available in **SDK 59 and later**. Its API can still change.

A shared object is a native object that JavaScript uses as an instance of a JavaScript class.

## Signature / Usage

Subclass `SharedObject`, add `@ExpoSharedObject` (Kotlin) or `@SharedObject` (Swift), mark members with `@JS`, and export the class in `classes` of `@ExpoModule`:

```kotlin
@ExpoSharedObject
class Cache @JS constructor(name: String) : SharedObject() {
  private val values = mutableMapOf<String, String>()

  @JS
  fun get(key: String): String? = values[key]
}

@ExpoModule("MyModule", classes = [Cache::class])
class MyModule : Module()
```

```swift
@SharedObject
public final class Cache: SharedObject {
  private var values: [String: String] = [:]

  @JS
  init(name: String) {
    // ...
  }

  @JS
  func get(_ key: String) -> String? {
    values[key]
  }
}

@ExpoModule("MyModule", classes: [Cache.self])
public final class MyModule: Module {
  // ...
}
```

```ts
const MyModule = requireNativeModule('MyModule');

const cache = new MyModule.Cache('images');
cache.get('logo');
```

## Options / Props

| Feature | Kotlin | Swift | Behavior |
| --- | --- | --- | --- |
| Constructor | `@JS constructor` (or the only public one) | `@JS init` | One per class; in Swift it can throw, but `init?` and `async` initializers are build errors |
| Release hooks | `sharedObjectDidRelease()` | `sharedObjectDidRelease()`, `sharedObjectWillRelease()` | Run when JavaScript drops the object or calls `release()` |
| Static members | Not supported yet | `@JS` on `static` / `class` | Bound to the JavaScript class |
| `@MainActor` | Not applicable | Function or class | Function returns a promise |
| `@JSClass` | Not supported yet | Yes | JavaScript class without a shared object or events; no superclass required, exported in `classes` |

### Static members (Swift only)

```swift
@SharedObject
public final class EncryptionKey: SharedObject {
  @JS
  static func generate(size: KeySize?) async -> EncryptionKey {
    // ...
  }
}
```

```ts
const key = await MyModule.EncryptionKey.generate(256);
```

### Main actor (Swift)

```swift
@SharedObject
public final class Player: SharedObject {
  @JS
  @MainActor
  func play() {
    // Runs on the main thread.
  }
}
```

Arguments and results must be `Sendable`. With `@MainActor` on the class, its `@JS init` must be `nonisolated`. A `@MainActor` property or initializer, and `.withAsync` on a `@MainActor` function, are build errors.

## Notes

- A class in `classes` must have a constructor for JavaScript in Kotlin. In Swift, a class without `@JS init` can't be created from JavaScript, but native functions can return instances. Create asynchronously with a `static async` function (Swift).
- In Swift, make the class `public`. The JavaScript class of a subclass extends that of its nearest `@SharedObject` superclass, and JavaScript gets the class of the native type of the object.
- A `@JSClass` instance can't be returned from native code, and `SharedObject` subclasses can't use `@JSClass`.
- Guard state that more than one thread uses with a lock or an actor; see concurrency.md.
- Source: https://docs.expo.dev/modules/v2/reference/shared-objects/ (docs/pages/modules/v2/reference/shared-objects.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Events](./events.md)
- [Concurrency](./concurrency.md)
- [Shared objects (DSL)](../modules-api/shared-objects.md)
