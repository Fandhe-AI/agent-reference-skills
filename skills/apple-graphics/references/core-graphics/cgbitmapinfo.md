# CGBitmapInfo

An option set specifying the memory layout of pixel components in a bitmap, including byte ordering and floating-point component flags. Used when creating `CGContext` (bitmap) and `CGImage` objects.

## Signature / Usage

```swift
// Typed API: 8-bit RGBA, premultiplied alpha, 32-bit big-endian byte order
let bitmapInfo = CGBitmapInfo(alpha: .premultipliedLast,
                              component: .integer,
                              byteOrder: .order32Big)

let context = CGContext(data: nil,
                        width: 512, height: 512,
                        bitsPerComponent: 8, bytesPerRow: 0,
                        space: CGColorSpaceCreateDeviceRGB(),
                        bitmapInfo: bitmapInfo)
```

## Options / Props

### Typed API

| Member | Type | Description |
|--------|------|-------------|
| `alpha` | `CGImageAlphaInfo` | Alpha arrangement (iOS 7.0+) |
| `byteOrder` | `CGImageByteOrderInfo` | Byte ordering of pixel formats (iOS 7.0+) |
| `component` | `CGImageComponentInfo` | Component format, integer or float (iOS 7.0+) |
| `pixelFormat` | `CGImagePixelFormatInfo` | Pixel format (iOS 12.0+) |
| `init(alpha:component:byteOrder:)` | initializer | Builds a `CGBitmapInfo` from typed values (iOS 7.0+) |
| `init(alpha:component:byteOrder:pixelFormat:)` | initializer | Same, with a pixel format (iOS 12.0+) |

`init(alpha:component:byteOrder:pixelFormat:)` defaults are `.none` / `.integer` / `.orderDefault` / `.packed`.

The flags below are the `OptionSet` constants.

### Byte Order Flags

| Flag | Description |
|------|-------------|
| `byteOrderDefault` | Default byte order (host native) |
| `byteOrder16Little` | 16-bit pixels, little-endian |
| `byteOrder16Big` | 16-bit pixels, big-endian |
| `byteOrder32Little` | 32-bit pixels, little-endian (common on x86/ARM) |
| `byteOrder32Big` | 32-bit pixels, big-endian |

### Component Format Flag

| Flag | Description |
|------|-------------|
| `floatComponents` | Pixel components are IEEE 754 floating-point values |

### Alpha Arrangement (via `CGImageAlphaInfo`)

Combine with `CGBitmapInfo` using bitwise OR:

| Case | Description |
|------|-------------|
| `.none` | No alpha channel |
| `.premultipliedLast` | Alpha is last component; color values pre-multiplied by alpha (e.g., RGBA) |
| `.premultipliedFirst` | Alpha is first component; color values pre-multiplied (e.g., ARGB) |
| `.last` | Alpha last, not premultiplied (e.g., RGBA) |
| `.first` | Alpha first, not premultiplied (e.g., ARGB) |
| `.noneSkipLast` | No alpha; last component ignored (e.g., RGBX) |
| `.noneSkipFirst` | No alpha; first component ignored (e.g., XRGB) |
| `.only` | Image contains only the alpha channel |

## Notes

Available on iOS 2.0+, macOS 10.0+, tvOS 9.0+, watchOS 2.0+, visionOS 1.0+. Conforms to `OptionSet`. Incorrect byte-order settings produce misread colors; on most Apple hardware `byteOrder32Little` with `premultipliedFirst` (BGRA layout) is the most efficient format for bitmap contexts. Check `CGImage.bitmapInfo` and `CGImage.alphaInfo` to read these values from an existing image.

`byteOrderDefault` / `byteOrder16Little` / `byteOrder16Big` / `byteOrder32Little` / `byteOrder32Big` are renamed to `CGImageByteOrderInfo.order*`, and `floatComponents` is renamed to `CGImageComponentInfo.float`. `alphaInfoMask` / `byteOrderMask` / `floatInfoMask` are marked deprecated ("Use .alpha / .byteOrder / .component instead"), as are `kCGBitmapByteOrderMask` / `kCGBitmapFloatInfoMask`. `init(_:)` (Sequence), `init(arrayLiteral:)`, and the `OptionSet` / `SetAlgebra` members (`isEmpty`, `contains(_:)`, `insert(_:)`, `remove(_:)`, `update(with:)`, `union(_:)`, `intersection(_:)`, `symmetricDifference(_:)`, `subtract(_:)`, `subtracting(_:)`, `formUnion(_:)`, `formIntersection(_:)`, `formSymmetricDifference(_:)`, `isDisjoint(with:)`, `isSubset(of:)`, `isSuperset(of:)`) are marked deprecated with "Use init(alpha:component:byteOrder:pixelFormat:) instead". `init(rawValue:)` and the typed initializers are not affected.

All of these members show `deprecatedAt` 27.3 in the DocC metadata. In the 27.3 SDK the deprecation version is a placeholder (`API_TO_BE_DEPRECATED` in the C headers, `deprecated: 10000.0` in the Swift interface): deprecation is announced, but the release is not fixed.

- Source: https://developer.apple.com/documentation/coregraphics/cgbitmapinfo (retrieved 2026-12-23)
- Source (placeholder version): `CoreGraphics.framework/Headers/CGImage.h`, `CoreGraphics.framework/Headers/CGBase.h` (the `*_SOFT_DEPRECATED_WITH_REPLACEMENT` macros), and `CoreGraphics.framework/Modules/CoreGraphics.swiftmodule/arm64e-apple-macos.swiftinterface` in the macOS SDK of Xcode 27.3 (build 27C47), checked 2026-12-23

## Related

- [CGImage](./cgimage.md)
- [CGContext](./cgcontext.md)
- [CGColorSpace](./cgcolorspace.md)
