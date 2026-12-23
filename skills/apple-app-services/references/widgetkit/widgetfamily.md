# WidgetFamily

An enumeration of values that define the widget's size and shape.

## Signature / Usage

```swift
@preconcurrency enum WidgetFamily
```

```swift
.supportedFamilies([.systemSmall, .systemMedium, .systemLarge])

// In a TimelineProvider, check the current family:
func getTimeline(in context: Context, completion: @escaping (Timeline<Entry>) -> Void) {
    let isSmall = context.family == .systemSmall
    // ...
}
```

## Options / Props

**System families (Home Screen / Today View):**

| Case | Description |
|------|-------------|
| `systemSmall` | Small widget |
| `systemMedium` | Medium widget |
| `systemLarge` | Large widget |
| `systemExtraLarge` | Extra-large widget (iPad) |
| `systemExtraLargePortrait` | Extra-large portrait widget (iOS / iPadOS / Mac Catalyst / macOS 27.0+, visionOS 26.0+) |

**Accessory families (watch face / Lock Screen complications):**

| Case | Description |
|------|-------------|
| `accessoryCircular` | Circular widget (iOS / iPadOS / Mac Catalyst 16.0+, watchOS 9.0+, visionOS 27.0+) |
| `accessoryRectangular` | Rectangular widget (iOS / iPadOS / Mac Catalyst 16.0+, watchOS 9.0+, visionOS 27.0+) |
| `accessoryInline` | Single-row inline widget (iOS / iPadOS / Mac Catalyst 16.0+, watchOS 9.0+) |
| `accessoryCorner` | Corner of a watch face (watchOS) |

## Notes

- iOS 14.0+, iPadOS 14.0+, macOS 11.0+, watchOS 9.0+, visionOS 26.0+
- Conforms to `Sendable`, `Equatable`, `Hashable`, `RawRepresentable`
- Physical pixel dimensions vary by device; design content to be flexible rather than using fixed values
- Access the current family via `TimelineProviderContext.family`
- `accessoryCircular`, `accessoryRectangular`, and `accessoryInline` are declared for iPadOS 16.0+, but widgets on the iPad Lock Screen require iPadOS 17 or later
- Source: <https://developer.apple.com/documentation/widgetkit/widgetfamily/accessorycircular> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/widgetkit/widgetfamily/accessoryrectangular> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/widgetkit/widgetfamily/accessoryinline> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/widgetkit/widgetfamily/systemextralargeportrait> (fetched 2026-12-23)

## Related

- [Widget](./widget.md)
- [StaticConfiguration](./staticconfiguration.md)
- [TimelineProviderContext](./timelineprovidercontext.md)
