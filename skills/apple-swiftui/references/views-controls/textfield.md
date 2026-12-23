# TextField

A control that displays an editable text interface.

## Signature / Usage

```swift
nonisolated struct TextField<Label> where Label : View
```

```swift
@State private var username = ""

TextField("Username", text: $username)
    .textFieldStyle(.roundedBorder)
    .textInputAutocapitalization(.never)
    .autocorrectionDisabled(true)
```

## Options / Props

| Initializer | Description |
|---|---|
| `init(_:text:)` | Title string key + `Binding<String>` |
| `init(_:text:prompt:)` | With an explicit prompt `Text` |
| `init(text:prompt:label:)` | Custom label view builder |
| `init(_:text:axis:)` | Scrollable along `.horizontal` or `.vertical` axis |
| `init(_:value:format:prompt:)` | Non-string binding using a `FormatStyle` |
| `init(_:value:formatter:)` | Non-string binding using a Foundation `Formatter` |

### Key modifiers

| Modifier | Description |
|---|---|
| `textFieldStyle(_:)` | `.automatic`, `.plain`, `.roundedBorder`, `.bordered` (27.0+) |
| `textInputBorderShape(_:)` | Border shape for text input controls: `.automatic`, `.capsule`, `.roundedRectangle` (27.0+) |
| `textInputAutocapitalization(_:)` | `.never`, `.words`, `.sentences`, `.characters` |
| `autocorrectionDisabled(_:)` | Disable autocorrect |
| `keyboardType(_:)` | `.default`, `.emailAddress`, `.numberPad`, etc. |
| `submitLabel(_:)` | Label on the return key: `.done`, `.go`, `.search`, etc. |
| `onSubmit(of:_:)` | Action when user commits (taps Return) |
| `focused(_:)` | Bind focus state via `@FocusState` |

## Notes

- Available on iOS 13.0+, macOS 10.15+, tvOS 13.0+, watchOS 6.0+, visionOS 1.0+.
- String bindings update continuously as the user types; non-string bindings update on commit only.
- Use `prompt:` to show placeholder text as a `Text` view (replaces the deprecated string-placeholder parameter).
- `disableAutocorrection(_:)` is deprecated at 27.3; use `autocorrectionDisabled(_:)`.
- Source: https://developer.apple.com/documentation/swiftui/view/autocorrectiondisabled(_:) (DocC JSON fetched 2026-12-24)
- Source: https://developer.apple.com/documentation/swiftui/view/disableautocorrection(_:) (DocC JSON fetched 2026-12-24)
- Source: https://developer.apple.com/documentation/swiftui/view/onsubmit(of:_:) (DocC JSON fetched 2026-12-24)

### TextInputBorderShape and .bordered (27.0+)

- `TextInputBorderShape` customizes the border shape of text input controls such as `TextField` via the `textInputBorderShape(_:)` view modifier; it can be applied to one control or to a container. The `.bordered` text field style draws "a system-defined border whose shape is determined by the `textInputBorderShape(_:)` modifier."
- The `.squareBorder` and `.roundedBorder` styles are soft deprecated in the iOS 27 release notes ("use the new `.bordered` text field style instead"); the DocC JSON lists `roundedBorder` deprecated at 27.3 on iOS / iPadOS / Mac Catalyst / macOS ("Use `textFieldStyle(.bordered)` with `textInputBorderShape(.roundedRectangle)`") and `squareBorder` at 27.3 on macOS. The first Signature example above still uses `.roundedBorder`, which remains available.
- Source: https://developer.apple.com/documentation/swiftui/textinputbordershape (DocC JSON fetched 2026-11-14)
- Source: https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27-release-notes (fetched 2026-11-14)
- Source: https://developer.apple.com/documentation/swiftui/textfieldstyle/roundedborder (DocC JSON fetched 2026-12-24)

```swift
HStack {
    TextField("Search", text: $searchText)
    Button("Go", action: search)
}
.buttonBorderShape(.capsule)
.textInputBorderShape(.capsule)
```

## Related

- [SecureField](./securefield.md)
- [TextEditor](./texteditor.md)
- [Form](./form.md)
