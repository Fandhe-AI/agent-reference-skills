---
source: https://docs.expo.dev/modules/v2/reference/records/
---

# Expo Modules API 2.0: Records and unions

> **Warning**: Expo Modules API 2.0 is in beta and available in **SDK 59 and later**. Its API can still change.

A record converts to and from a JavaScript object with known fields. A union converts from one of a few JavaScript types, like a TypeScript union.

## Signature / Usage

### Records (Kotlin and Swift)

```kotlin
@Record
data class SetStringOptions(
  val inputFormat: StringFormat = StringFormat.PLAIN,
  val isSensitive: Boolean = false
)

@ExpoModule("MyModule")
class MyModule : Module() {
  @JS
  suspend fun setStringAsync(content: String, options: SetStringOptions): Boolean {
    // ...
  }
}
```

```swift
@Record
struct SetStringOptions {
  var inputFormat: StringFormat = .plain
  var isSensitive: Bool = false
}

@ExpoModule("MyModule")
public final class MyModule: Module {
  @JS
  func setStringAsync(content: String, options: SetStringOptions) async -> Bool {
    // ...
  }
}
```

A field with a default value is optional: `setStringAsync('text', {})` works.

### Required, optional, and nullable fields (Swift)

```swift
@Record
struct Options {
  var name: String      // Required
  var count: Int = 0    // Optional, because it has a default value
  var note: String?     // Optional and nullable, because its type is optional
}
```

Leaving out a required field throws `RecordPropertyRequiredException`.

### Unions (Kotlin and Swift)

Add `@Union` to a sealed interface or class (Kotlin), or to an enum whose cases each have one associated value (Swift):

```kotlin
@Union
sealed interface BinaryInput {
  class Bytes(val bytes: ByteArray) : BinaryInput

  class Text(val text: String) : BinaryInput
}

@JS
fun digest(input: BinaryInput): String {
  when (input) {
    is BinaryInput.Bytes -> // ...
    is BinaryInput.Text -> // ...
  }
}
```

```swift
@Union
enum BinaryInput {
  case bytes(Data)
  case string(String)
}

@JS
func digest(_ input: BinaryInput) -> String {
  switch input {
  case .bytes(let bytes):
    // ...
  case .string(let string):
    // ...
  }
}
```

## Options / Props

### Kotlin variant declarations

| Variant | JavaScript value |
| --- | --- |
| Class with one constructor property (for example a `value class`) | The property value |
| `@Record` class | An object |
| `object` | A string: the `@Tag` value, or the object name |

```kotlin
@Union
sealed interface Dimension {
  @JvmInline
  value class Points(val value: Double) : Dimension

  @Tag("auto")
  data object Auto : Dimension

  @Record
  data class Percent(val percent: Double) : Dimension
}
```

In TypeScript, `Dimension` is `number | 'auto' | { percent: number }`.

### Order

Variants and cases are tried in declaration order; put the most specific first.

| Rule | Detail |
| --- | --- |
| Kotlin | `Int` before `Double`, `URL` before `String`, records with fewer required fields first, subclass before superclass, `JavaScriptObject` after other objects, `Any` / `JavaScriptValue` last. A never-used variant is a build error. |
| Swift | A `Double` case before an `Int32` case makes the latter unreachable (macro warning). No match throws `Exceptions.UnionCaseMismatch`. |

In Swift, `as(_:)` gets the payload without a `switch`:

```swift
let text = try input.as(String.self)
```

## Notes

- A Swift record is a struct, or a `final` class without an inheritance clause (declare conformances in an extension). `static`, `private`, `fileprivate`, `lazy`, and computed properties aren't fields. A `private` or `fileprivate` stored property needs a default value, unless it is an optional `var` or the type declares its own memberwise initializer. A `let` field with a default value is a build error. A record converts only from and to JavaScript values.
- With default isolation such as `-default-isolation MainActor`, a class record or a record with a non-`Sendable` property needs `nonisolated`.
- Kotlin unions must be non-generic sealed types with at least one variant; a variant property can't be `private`, nullable, a function type, or another union. In Swift, each payload type is used only once; Swift also rejects generic enums, cases without or with multiple associated values, and default associated values.
- Source: https://docs.expo.dev/modules/v2/reference/records/ (docs/pages/modules/v2/reference/records.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/modules/v2/reference/unions/ (docs/pages/modules/v2/reference/unions.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Types](./types.md)
- [Migrate from the DSL](./migrate-from-v1.md)
