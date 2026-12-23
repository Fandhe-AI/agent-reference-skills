---
source: https://docs.expo.dev/modules/v2/reference/types/
---

# Expo Modules API 2.0: Types and binary data

> **Warning**: Expo Modules API 2.0 is in beta and available in **SDK 59 and later**. Its API can still change.

Arguments, results, properties, and event payloads convert between JavaScript values and native types. A type that doesn't convert is a build error in Swift.

## Signature / Usage

### Enums (Kotlin and Swift)

Make the enum implement `Enumerable`:

```kotlin
enum class ImageFormat(val value: String) : Enumerable {
  JPG("jpeg"),
  PNG("png")
}
```

```swift
enum ImageFormat: String, Enumerable {
  case jpg = "jpeg"
  case png
}
```

### Closure arguments (Kotlin and Swift)

```kotlin
@JS
fun download(url: String, onProgress: (Double) -> Unit) {
  // ...
}

@JS
fun transform(value: String, transformer: (String) -> String): String =
  transformer(value)
```

```swift
@JS
func download(url: String, onProgress: @escaping (Double) -> Void) {
  // ...
}

@JS
func transform(_ value: String, using transformer: @escaping (String) throws -> String) throws -> String {
  try transformer(value)
}
```

### Byte arrays and typed arrays (Kotlin and Swift)

`ByteArray` / `Data` hold a copy. A `TypedArray` argument is the JavaScript typed array itself, without a copy.

```kotlin
@JS
fun reverse(bytes: ByteArray): ByteArray = bytes.reversedArray()
```

```swift
@JS
func reverse(bytes: Data) -> Data {
  Data(bytes.reversed())
}
```

```kotlin
@JS
fun getRandomValues(typedArray: TypedArray) {
  val bytes = ByteArray(typedArray.byteLength)
  secureRandom.nextBytes(bytes)
  typedArray.write(bytes, 0, bytes.size)
}
```

```swift
@JS
func fill(_ array: Float32Array, value: Float32) {
  for index in 0..<array.length {
    array[index] = value
  }
}
```

## Options / Props

| JavaScript | Kotlin | Swift |
| --- | --- | --- |
| `boolean`, `string` | `Boolean`, `String` | `Bool`, `String` |
| `number` | `Int`, `Long`, `Float`, `Double` | `Int`, `UInt`, `Int8`–`Int32`, `UInt8`–`UInt32`, `Double`, `Float`, `CGFloat` |
| `bigint` | Not supported | `Int64`, `UInt64` |
| `null` / `undefined` | Nullable type | Optional type |
| `undefined` (result) | `Unit` | `Void`, `JavaScriptUndefined` |
| `Array` | `List`, `Set`, `Collection`, `Array`, primitive arrays | `Array` |
| `Object` | `Map` with `String` keys | `Dictionary` with `String` keys |
| `Set` | Not supported (a Kotlin `Set` converts to an `Array`) | `Set` |
| enum value | enum implementing `Enumerable` | enum implementing `Enumerable` |
| `Date` | Not supported | `Date` |
| URL or path `string` | `URL`, `URI`, `android.net.Uri`, `File`, `Path` | `URL` |
| UUID `string` | `UUID`, `Uuid` | Not supported (use `String`) |
| color | Not supported | `UIColor`, `CGColor`, SwiftUI `Color` |
| `number` of seconds | `Duration` | Not supported (use `Double`) |
| promise (result) | `Promise` | `Task` |
| fixed-size `Array` / `Object` | `Pair`, `Triple` | tuple |
| `function` | lambda | closure |
| `ArrayBuffer`, typed arrays | `ByteArray`, `TypedArray` | `Data`, `ArrayBuffer`, `TypedArray` |
| any value without conversion | `JavaScriptValue` | `JavaScriptValue` |

Records, unions, and shared objects have their own pages.

### Conversion rules

| Case | Behavior |
| --- | --- |
| Kotlin `Long` | Converts to `number`; loses precision above `Number.MAX_SAFE_INTEGER`. |
| Swift `Int` / `UInt` | `number`; throws outside the safe integer range. `Int64` / `UInt64` convert to `bigint` and accept `number` or `bigint`. |
| Swift integers up to 32 bits | Round a `number` to the nearest integer; throw if it doesn't fit. |
| Swift `Set` / `Array` arguments | A `Set` also accepts an array; an array also accepts a single value. |
| Swift `Date` argument | Also accepts epoch milliseconds or a string the JavaScript `Date` constructor parses. |
| Swift color | Accepts hex, `rgb()`, `hsl()`, `hwb()`, named colors, numbers, `PlatformColor`, `DynamicColorIOS`; returns `#rrggbbaa`. |

### Types of the module definition DSL (Swift build errors)

| DSL type | Use instead |
| --- | --- |
| `CGPoint`, `UnitPoint`, `CGSize`, `CGVector`, `CGRect` | A record with the same fields, or a labeled tuple |
| `CMTime` | `Double` seconds, or a custom conversion |
| `ValueOrUndefined` | Optional type, default value, or `JavaScriptValue` |
| `Promise` argument | An asynchronous function |

### Tuples (Kotlin and Swift)

```kotlin
@JS
fun bounds(): Pair<Double, Double> = Pair(100.0, 50.0)
```

```swift
@JS
func bounds() -> (Double, Double) {
  (100, 50)
}
```

JavaScript gets `[100, 50]` from both. In Swift, a labeled tuple converts to an object (two or more elements, all labeled or none). A tuple type alias works only when the `@ExpoModule`, `@SharedObject`, or `@JSClass` body declares it.

### Closure behavior

| Language | Call behavior |
| --- | --- |
| Kotlin, on the JavaScript thread | Runs the JavaScript function before returning; a returned promise is awaited only through microtasks, otherwise the call throws. |
| Kotlin, other thread | Blocks until the function returns and its promise settles. `suspend` lambdas suspend; `Promise<T>` lambdas don't wait; `Unit` lambdas ignore the result. |
| Swift, non-throwing `Void` closure | Returns before JavaScript reads the arguments (don't mutate a passed class instance). |
| Swift, `throws` or value-returning | Blocks until the function returns. A value-returning closure must be `throws`. |
| Swift, `async` closure | Suspends and awaits the promise. |

In Kotlin, a lambda can only be a parameter of a `@JS` function or constructor (eight parameters or fewer), and errors surface as `JavaScriptException`.

### JavaScript values and custom conversions

A `@JS` function can take `JavaScriptValue` / `JavaScriptObject` (Kotlin, `io.github.expo.modules.v2.jsi`) or `borrowing JavaScriptValue` (Swift), valid only on the JavaScript thread. A Swift synchronous function or initializer can also take `in runtime: borrowing JavaScriptRuntime` as the last parameter.
In Swift, a type converts when it conforms to `JavaScriptDecodable` (from JavaScript) and / or `JavaScriptEncodable` (to JavaScript); implement one of the two `decode` functions and mark conversions `@JavaScriptActor`.

### Binary conversions

| Direction | Kotlin `ByteArray` | Swift `Data` |
| --- | --- | --- |
| From JavaScript | `ArrayBuffer`, typed array, or `DataView` | `Uint8Array` |
| To JavaScript | `ArrayBuffer` | `Uint8Array` |

Pass a `Uint8Array` to use one TypeScript type on both platforms, and wrap results with `new Uint8Array(result)`.

### Array buffers (Swift only)

```swift
@JS
func makeBuffer(size: Int) -> ArrayBuffer {
  ArrayBuffer(size: size)
}

@JS
func checksum(_ buffer: ArrayBuffer) -> Int {
  buffer.withUnsafeBytes { bytes in
    bytes.reduce(0) { $0 &+ Int($1) }
  }
}
```

A JavaScript-heap buffer is copied; a native-backed one is shared (`isNativeBacked`). `ArrayBuffer.wrap(dataWithoutCopy:)` returns `Data` without a copy; don't use that `Data` natively afterwards:

```swift
@JS
func readFile(path: String) throws -> ArrayBuffer {
  let data = try Data(contentsOf: URL(fileURLWithPath: path))
  return ArrayBuffer.wrap(dataWithoutCopy: data)
}
```

## Notes

- Kotlin has no array buffer type; use `ByteArray`.
- Kotlin `TypedArray` accepts any typed array or `DataView`, not a plain `ArrayBuffer`. Concrete classes (`Uint8Array`, `Float32Array`, and so on) throw for another kind.
- `java.util.UUID` accepts only the hyphenated form; `kotlin.uuid.Uuid` also accepts 32 hex digits.
- Source: https://docs.expo.dev/modules/v2/reference/types/ (docs/pages/modules/v2/reference/types.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/modules/v2/reference/binary-data/ (docs/pages/modules/v2/reference/binary-data.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Records and unions](./records-and-unions.md)
- [Shared objects](./shared-objects.md)
- [Concurrency](./concurrency.md)
