# CIRAWFilter

A `CIFilter` subclass that produces an image by manipulating RAW image sensor data from a digital camera or scanner.

## Signature / Usage

```swift
// Create from a RAW image URL
let filter = CIRAWFilter(imageURL: rawFileURL)
filter.exposure = 0.5
filter.baselineExposure = 0.0
let outputImage = filter.outputImage
```

## Options / Props

### Initializers

| Initializer | Description |
|-------------|-------------|
| `init(cvPixelBuffer:properties:)` | Creates a RAW filter from the pixel buffer and its properties |
| `init(imageData:identifierHint:)` | Creates a RAW filter from image data and a type hint |
| `init(imageURL:)` | Creates a RAW filter from the image at the specified URL |

### Properties (selected)

| Property | Type | Description |
|----------|------|-------------|
| `supportedCameraModels` | `[String]` | Names of all supported camera models |
| `supportedDecoderVersions` | `[CIRAWDecoderVersion]` | Supported decoder versions for the given image type |
| `nativeSize` | `CGSize` | Full native size of the unscaled image |
| `baselineExposure` | `Float` | Baseline exposure to apply to the image |
| `boostAmount` | `Float` | Amount of global tone curve to apply |
| `exposure` | `Float` | Amount of exposure to apply |
| `decoderVersion` | `CIRAWDecoderVersion` | Decoder version to use |
| `isDraftModeEnabled` | `Bool` | Whether draft mode is enabled |
| `isGamutMappingEnabled` | `Bool` | Whether gamut mapping is enabled |
| `linearSpaceFilter` | `CIFilter?` | Filter applied to the RAW image while in linear space |
| `neutralTemperature` | `Float` | White balance based on temperature values |
| `neutralTint` | `Float` | White balance based on tint values |
| `orientation` | `CGImagePropertyOrientation` | Orientation of the image |
| `previewImage` | `CIImage?` | Auxiliary image representing a preview of the original image |
| `scaleFactor` | `Float` | Desired scale factor to draw the output image |
| `sharpnessAmount` | `Float` | Amount of sharpness to apply to edges |
| `isHighlightRecoverySupported` | `Bool` | Whether highlight recovery is supported (26.0+) |
| `isHighlightRecoveryEnabled` | `Bool` | Whether highlight recovery is enabled; get/set (26.0+) |

### Type Methods

| Method | Description |
|--------|-------------|
| `supportedCameraModels(with:)` | Returns `[String]` of supported camera models for a given decoder version: `class func supportedCameraModels(with version: CIRAWDecoderVersion) -> [String]` (27.0+) |
| `downloadAllResources(timeout:completionHandler:) -> Progress` | `class func downloadAllResources(timeout: TimeInterval, completionHandler: @escaping ((any Error)?) -> Void) -> Progress` (27.2+) |

### Instance Methods

| Method | Description |
|--------|-------------|
| `downloadResources(timeout:completionHandler:) -> Progress` | `func downloadResources(timeout: TimeInterval, completionHandler: @escaping ((any Error)?) -> Void) -> Progress` (iOS 27.0+) |

## Notes

- iOS 15.0+, iPadOS 15.0+, macOS 12.0+, Mac Catalyst 15.0+, tvOS 15.0+, visionOS 1.0+
- Query `is*Supported` properties (e.g. `isLensCorrectionSupported`, `isDetailSupported`) before enabling the corresponding adjustment, since RAW support varies by camera/decoder.
- Per the 27.3 release notes (iOS / iPadOS, macOS, tvOS, visionOS), `CIRAWFilter` now relies on resources that aren't included with the operating system; download them with `downloadResources(timeout:completionHandler:)` or `downloadAllResources(timeout:completionHandler:)`.
- `downloadResources` (27.0+) downloads the resources required to decode that filter's image with its current `decoderVersion`. `downloadAllResources` (27.2+) is not scoped to any single `CIRAWFilter` instance. Source: the header comments in `CoreImage.framework/Headers/CIRAWFilter.h` in the macOS SDK of Xcode 27.3 (build 27C47), checked 2026-12-23 (the DocC pages have no description).
- The completion handler receives `nil` on success (whether or not a download was needed) and an error if the download failed or timed out. Core Image chooses the queue that calls it, so dispatch to the main queue for UI work. Source: the comments in `CoreImage.framework/Headers/CIRAWFilter.h` in the macOS SDK of Xcode 27.3 (build 27C47), checked 2026-12-23.
- Source: https://developer.apple.com/documentation/coreimage/cirawfilter/downloadresources(timeout:completionhandler:) (retrieved 2026-12-23)
- Source: https://developer.apple.com/documentation/coreimage/cirawfilter/downloadallresources(timeout:completionhandler:) (retrieved 2026-12-23)
- Source: https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27_3-release-notes (retrieved 2026-12-23)
- Source: https://developer.apple.com/documentation/macos-release-notes/macos-27_3-release-notes (retrieved 2026-12-23)
- Source: https://developer.apple.com/documentation/tvos-release-notes/tvos-27_3-release-notes (retrieved 2026-12-23)
- Source: https://developer.apple.com/documentation/visionos-release-notes/visionos-27_3-release-notes (retrieved 2026-12-23)
- Inherits from `CIFilter`; use in conjunction with `CIContext` for rendering.

## Related

- [CIFilter](./cifilter.md)
- [CIColor](./cicolor.md)
- [CIVector](./civector.md)
