# AVURLAsset

A concrete subclass of `AVAsset` that represents media at a local or remote URL. The most common entry point for creating assets from files and HTTP Live Streams.

## Signature / Usage

```swift
class AVURLAsset: AVAsset

// Basic (also callable as AVAsset(url:))
let asset = AVURLAsset(url: mediaURL)

// With options — disable cellular access for HLS
let options: [String: Any] = [
    AVURLAssetAllowsCellularAccessKey: false,
    AVURLAssetPreferPreciseDurationAndTimingKey: true
]
let asset = AVURLAsset(url: hlsURL, options: options)

// Use in a player item
let item = AVPlayerItem(asset: asset)
let player = AVPlayer(playerItem: item)
```

## Options / Props

| Initialization Option Key | Type | Description |
|---------------------------|------|-------------|
| `AVURLAssetAllowsCellularAccessKey` | `Bool` | Whether HLS streams may use cellular data (default `true`) |
| `AVURLAssetPreferPreciseDurationAndTimingKey` | `Bool` | Force precise duration/timing calculation |
| `AVURLAssetHTTPUserAgentKey` | `String` | Custom HTTP User-Agent header |
| `AVURLAssetHTTPCookiesKey` | `[HTTPCookie]` | HTTP cookies to send with requests |

| Instance Property | Type | Description |
|-------------------|------|-------------|
| `url` | `URL` | The URL the asset was initialized with |
| `resourceLoader` | `AVAssetResourceLoader` | Override resource loading (DRM, custom protocols) |
| `assetCache` | `AVAssetCache?` | Cache for offline playback |
| `httpSessionIdentifier` | `UUID` | Identifier sent in HTTP request headers |
| `mediaExtensionProperties` | `AVMediaExtensionProperties?` | Indicates whether the asset decodes through a Media Extension (macOS 15.0+ only) |

| Class Method | Description |
|--------------|-------------|
| `audiovisualTypes()` | Returns UTI strings of supported file types. Deprecated in 27.0: "Use audiovisualContentTypes instead" |
| `audiovisualContentTypes` | `class var audiovisualContentTypes: [UTType]`; supported content types (26.0+) |
| `audiovisualMIMETypes()` | Returns supported MIME types |
| `isPlayableExtendedMIMEType(_:)` | Check codec/container playability |
| `setUpConnection(for:options:completionHandler:)` | Prewarms a network connection to the URL's host without creating an asset (27.3+) |
| `setUpConnection(for:options:) async throws` | `async` variant of the above (27.3+) |

## Notes

- iOS 4.0+, iPadOS 4.0+, macOS 10.7+, tvOS 9.0+, visionOS 1.0+, watchOS 1.0+
- Inherits all async loading APIs from `AVAsset`; use `load(_:)` for properties like `tracks`, `duration`.
- Use `resourceLoader` to implement custom URL schemes or FairPlay Streaming (DRM).
- `AVURLAssetPreferPreciseDurationAndTimingKey` can significantly increase initialization time for MP4 files; only set when precise seeking is required.
- `AVAssetResourceLoader.sendsCommonMediaClientDataAsHTTPHeaders` (iOS 18.0+, macOS 15.0+), reached through `resourceLoader`, sends Common Media Client Data (CMCD) as HTTP headers when enabled.
- Source: https://developer.apple.com/documentation/avfoundation/avassetresourceloader/sendscommonmediaclientdataashttpheaders (DocC JSON, fetched 2026-11-14)
- `setUpConnection` requires iOS 27.3+, iPadOS 27.3+, Mac Catalyst 27.3+, macOS 27.3+, tvOS 27.3+, or watchOS 27.3+ (visionOS is not listed). The URL path is ignored and no HTTP request is sent. Pass the same `options` you will use to create the `AVURLAsset` so the connection can be reused. It is a best-effort API.
- Source: https://developer.apple.com/documentation/avfoundation/avurlasset/setupconnection(for:options:completionhandler:) (DocC JSON, fetched 2026-12-23)

## Related

- [AVAsset](./avasset.md)
- [AVPlayerItem](./avplayeritem.md)
- [AVAssetTrack](./avassettrack.md)
