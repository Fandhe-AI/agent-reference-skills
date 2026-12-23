# PhotosPickerItem

A struct representing a selected item from `PhotosPicker`. Used to asynchronously load the underlying image or video data.

## Signature / Usage

```swift
// Async/await style (preferred)
if let image = try? await pickerItem.loadTransferable(type: Image.self) {
    self.selectedImage = image
}

// Completion handler style (with progress tracking)
let progress = pickerItem.loadTransferable(type: Image.self) { result in
    DispatchQueue.main.async {
        switch result {
        case .success(let image?):
            self.selectedImage = image
        case .success(nil):
            break // no data
        case .failure(let error):
            print(error)
        }
    }
}
```

## Options / Props

| Member | Type | Description |
|--------|------|-------------|
| `loadTransferable(type:)` | `async throws -> T?` | Loads the item as the specified `Transferable` type |
| `loadTransferable(type:completionHandler:)` | `Progress` | Completion-handler variant; returns a cancellable `Progress` |
| `requestThumbnailImageURL(preferredSize:resultHandler:)` | `Void` | Passes a thumbnail file URL (`Result<URL, any Error>`) to the handler; `preferredSize` is a `PHPickerThumbnailSize` (27.3+) |
| `itemIdentifier` | `String?` | Local identifier of the item in the photo library |
| `supportedContentTypes` | `[UTType]` | Content types the item can provide, ordered by preference |

## Notes

iOS 16.0+, iPadOS 16.0+, macOS 13.0+, watchOS 9.0+, visionOS 1.0+. SwiftUI's built-in `Image` `Transferable` conformance supports only PNG and JPEG. For other image types (such as HEIF) or video, define a custom `Transferable` model (e.g., wrapping `Data`). Loading may fail if the asset is in iCloud and the network is unavailable.

- `requestThumbnailImageURL(preferredSize:resultHandler:)` and `PHPickerThumbnailSize` require iOS 27.3+, iPadOS 27.3+, Mac Catalyst 27.3+, macOS 27.3+, or visionOS 27.3+; watchOS is not listed.
- `PHPickerThumbnailSize.small` has a minimum length of about 100 pixels, `.standard` about 360 pixels.
- The thumbnail file is removed when the result handler returns; read or copy it inside the handler if you need it afterwards.
- Source: https://developer.apple.com/documentation/photosui/photospickeritem , https://developer.apple.com/documentation/photosui/photospickeritem/requestthumbnailimageurl(preferredsize:resulthandler:) , https://developer.apple.com/documentation/photosui/phpickerthumbnailsize (DocC JSON, fetched 2026-12-23)

## Related

- [PhotosPicker](./photospicker.md)
