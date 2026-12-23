# PhotosPicker

SwiftUI view that presents a system Photos picker interface for selecting images and videos. Part of the PhotosUI framework.

## Signature / Usage

```swift
import SwiftUI
import PhotosUI

struct ContentView: View {
    @State private var selectedItems: [PhotosPickerItem] = []
    @State private var selectedImages: [Image] = []

    var body: some View {
        PhotosPicker(
            selection: $selectedItems,
            maxSelectionCount: 5,
            matching: .images
        ) {
            Label("Select Photos", systemImage: "photo.on.rectangle")
        }
        .onChange(of: selectedItems) { _, items in
            Task {
                selectedImages = []
                for item in items {
                    if let image = try? await item.loadTransferable(type: Image.self) {
                        selectedImages.append(image)
                    }
                }
            }
        }
    }
}
```

## Options / Props

| Parameter | Type | Description |
|-----------|------|-------------|
| `selection` | `Binding<PhotosPickerItem?>` or `Binding<[PhotosPickerItem]>` | Single or multiple selection binding |
| `maxSelectionCount` | `Int?` | Max number of items; `nil` means system default |
| `selectionRange` | `R: RangeExpression` where `R.Bound == Int` | Number of items that can be selected; an unbounded side applies the default limits (27.3+) |
| `selectionBehavior` | `PhotosPickerSelectionBehavior` | `.default`, `.ordered`, or `.continuous` |
| `matching` | `PHPickerFilter?` | Filter for displayed content (`.images`, `.videos`, `.spatialMedia` (iOS 18.0+, macOS 15.0+, visionOS 2.0+), `.any(of:)`, `.not(_:)`) |
| `preferredItemEncoding` | `PhotosPickerItem.EncodingDisambiguationPolicy` | How to resolve ambiguous encoding formats |
| `photoLibrary` | `PHPhotoLibrary` | Custom photo library source; defaults to `PHPhotoLibrary.shared()` |
| `label` | `() -> Label` | View used as the picker's trigger button |

## Notes

iOS 16.0+, iPadOS 16.0+, macOS 13.0+, watchOS 9.0+, visionOS 1.0+. SwiftUI's `Image` `Transferable` conformance supports only PNG and JPEG; use a custom `Transferable` model to handle other image types. Network errors may occur when loading iCloud assets.

- `selectionRange` is taken by separate initializers (in place of `maxSelectionCount`) whose `selection` is a `Binding<[PhotosPickerItem]>`. They require iOS 27.3+, iPadOS 27.3+, Mac Catalyst 27.3+, macOS 27.3+, or visionOS 27.3+; watchOS is not listed.
- Source: https://developer.apple.com/documentation/photosui/photospicker , https://developer.apple.com/documentation/photosui/photospicker/init(selection:selectionrange:selectionbehavior:matching:preferreditemencoding:label:) (DocC JSON, fetched 2026-12-23)

## Related

- [PhotosPickerItem](./photospickeritem.md)
