# AccessoryTrackingProvider

Provides the real time position of accessories in the user's environment.

## Signature / Usage

```swift
final class AccessoryTrackingProvider

convenience init(accessories: [Accessory])
func predictAnchor(for: AccessoryAnchor, at: TimeInterval) -> AccessoryAnchor?
func updateAccessories([Accessory]) async throws
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `init(accessories:)` | `[Accessory]` | Create an accessory tracking provider. |
| `anchorUpdates` | `AnchorUpdateSequence<AccessoryAnchor>` | An async sequence of all anchor updates. |
| `latestAnchors` | `[AccessoryAnchor]` | The latest accessory anchors updated with the most recent inertial data. |
| `state` | `DataProviderState` | The state of this accessory tracking provider. |
| `predictAnchor(for:at:)` | `(AccessoryAnchor, TimeInterval) -> AccessoryAnchor?` | Predict an accessory anchor to a target timestamp. |
| `updateAccessories(_:)` | `([Accessory]) async throws` | Updates the accessories being tracked by a provider. |
| `isSupported` | `Bool` (static) | Determines whether this device supports the accessory tracking provider. |
| `requiredAuthorizations` | `[ARKitSession.AuthorizationType]` (static) | The authorization type(s) required by the accessory tracking provider. |
| `Error` | `struct` | An accessory tracking error. |

## Notes

- visionOS 26.0+. Conforms to `CustomStringConvertible`, `DataProvider`, `Sendable`, `SendableMetatype`.
- `updateAccessories(_:)` is visionOS 27.0+; the provider itself is visionOS 26.0+.
- visionOS 27.3 release notes (Spatial Accessories, New Features): "Spatial accessory tracking can now track two accessories at the same time, including two of the same accessory." (195394953)
- Same section: "Spatial accessory tracking quality improvements. To get these improvements, retrain your accessories and regenerate their reference accessory bundles using macOS 27.3 or later and Xcode 27.3 or later." (195357383)
- Training steps are in the official article "Preparing spatial accessories for tracking in your visionOS app" (`xcrun createml accessorytracker`, which produces a `.referenceaccessory` file); it also states "Apple Vision Pro can track up to two reference spatial accessories simultaneously."
- `Accessory` (struct): represents an accessory to be tracked.
- `AccessoryAnchor` (struct): represents a tracked accessory.
- Official articles: "Preparing spatial accessories for tracking in your visionOS app", "Working with generic spatial accessories", "Tracking accessories in volumetric windows", "Tracking a handheld accessory as a virtual sculpting tool".
- Source: https://developer.apple.com/documentation/arkit/accessorytrackingprovider (fetched 2026-12-23 from the DocC JSON).
- Source: https://developer.apple.com/documentation/visionos-release-notes/visionos-27_3-release-notes (fetched 2026-12-23 from the DocC JSON).
- Source: https://developer.apple.com/documentation/arkit/preparing-spatial-accessories-for-tracking-in-your-visionos-app (fetched 2026-12-23 from the DocC JSON).

## Related

- [DataProvider](./dataprovider.md)
- [ARKitSession](./arkitsession.md)
