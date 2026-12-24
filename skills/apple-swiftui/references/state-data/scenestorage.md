# SceneStorage

A property wrapper that reads and writes persisted, per-scene storage for state restoration.

## Signature / Usage

```swift
@frozen @propertyWrapper struct SceneStorage<Value>
```

```swift
struct DocumentView: View {
    @SceneStorage("selectedTab") private var selectedTab: Int = 0

    var body: some View {
        TabView(selection: $selectedTab) {
            Text("Tab 1").tag(0)
            Text("Tab 2").tag(1)
        }
    }
}
```

## Notes

- iOS 14.0+ / macOS 11.0+ / tvOS 14.0+ / watchOS 7.0+ / visionOS 1.0+
- Automatically restored by the system when a scene resumes; timing and frequency of persistence are not guaranteed.
- Each scene has its own isolated storage — data is not shared across scenes.
- Store only lightweight data (not large model data).
- Data is **destroyed** when a scene is explicitly closed (iPadOS switcher dismiss, macOS window close) — do not store sensitive data.
- Main supported value types: `Bool`, `Int`, `Double`, `String`, `URL`, `Data`, `Date` (iOS 18.0+ / macOS 15.0+ / tvOS 18.0+ / watchOS 11.0+ / visionOS 2.0+), and `RawRepresentable` types whose `RawValue` is `Int` or `String`.
- `projectedValue` is a `Binding<Value>` accessible via `$`.
- Conforms to `DynamicProperty`.
- Source: https://developer.apple.com/documentation/swiftui/scenestorage/init(wrappedvalue:_:)-3a2up (DocC JSON fetched 2026-12-24)
- Source: https://developer.apple.com/documentation/swiftui/scenestorage/init(wrappedvalue:_:) (DocC JSON fetched 2026-12-24)

## Related

- [AppStorage](./appstorage.md)
- [State](./state.md)
