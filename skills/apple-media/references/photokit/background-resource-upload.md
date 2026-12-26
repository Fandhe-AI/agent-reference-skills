# Background resource upload extension

An app extension that lets the system upload photo library asset resources to your server in the background.

## Signature / Usage

```swift
protocol PHBackgroundResourceUploadJobExtension : AppExtension
func processJobs() async -> PHBackgroundResourceUploadProcessingResult
func willTerminate() async

// PHPhotoLibrary
func enableUploadJobExtension(with options: PHAssetResourceUploadJobOptions?) throws
func disableUploadJobExtension() throws
var uploadJobExtensionEnabled: Bool { get }
var uploadJobExtensionOptions: PHAssetResourceUploadJobOptions? { get }
func setUploadJobExtensionOptions(_ options: PHAssetResourceUploadJobOptions) throws
```

```swift
import Photos
import ExtensionFoundation
import Synchronization

@main
class BackgroundUploadExtension: PHBackgroundResourceUploadJobExtension {
    required init() {}

    func processJobs() async -> PHBackgroundResourceUploadProcessingResult {
        // Process upload jobs.
        return .completed
    }

    func willTerminate() async {
        // Prepare for termination.
    }
}
```

## Options / Props

| Member | Minimum OS | Description |
| --- | --- | --- |
| `PHBackgroundResourceUploadJobExtension` (`processJobs()`, `willTerminate()`) | iOS / iPadOS / Mac Catalyst / macOS 27.0 | Async extension protocol. |
| `enableUploadJobExtension(with:)` | 27.0 | Enables the feature with options as a single change; `nil` uses default values. |
| `disableUploadJobExtension()` | 27.0 | Disables the feature. |
| `uploadJobExtensionOptions` / `setUploadJobExtensionOptions(_:)` | 27.0 | `nil` when not enabled or not authorized; pass a new `PHAssetResourceUploadJobOptions` to reset to defaults. |
| `PHAssetResourceUploadJobOptions.preventsExpensiveNetworkAccess` | 27.0 | `var preventsExpensiveNetworkAccess: Bool`; when `true`, no cellular use. Defaults to `false`. |
| `uploadJobExtensionEnabled` | iOS / iPadOS 26.1, Mac Catalyst / macOS 27.0 | Whether the extension is enabled and active. |
| `setUploadJobExtensionEnabled(_:)` | iOS / iPadOS / Mac Catalyst 26.1, deprecated 27.0 | Use `enableUploadJobExtension(with:)` and `disableUploadJobExtension()` instead. |
| `PHBackgroundResourceUploadExtension` (`process()`, `notifyTermination()`) | iOS / iPadOS 26.1, deprecated 27.0 | Use `PHBackgroundResourceUploadJobExtension`. |

### Result values

| `PHBackgroundResourceUploadProcessingResult` | Meaning |
| --- | --- |
| `completed` | All jobs processed; the system monitors for library changes. |
| `processing` | Work remains; the system calls `processJobs()` again. |
| `failure` | Unrecoverable error; the system logs it and may retry later. |

## Notes

- Create the target with File > New > Target > Generic Extension, set `EXAppExtensionAttributes` > `EXExtensionPointIdentifier` to `com.apple.photos.background-upload`, and add a top-level `BackgroundUploadURLBase` string with your server's base URL.
- The host app needs full library access (`.readWrite`, `.authorized`) before enabling the extension. Disable it when the person signs out or turns off cloud sync.
- The feature isn't available in Simulator on iOS.
- Apple's article still shows enabling with `setUploadJobExtensionEnabled(true)`; on iOS 27 and later use `enableUploadJobExtension(with:)`, because the symbol page deprecates the old method.
- On macOS and Mac Catalyst, only `PHBackgroundResourceUploadJobExtension` is available.
- The system may terminate the extension at any time; signal cancellation from `willTerminate()`:

```swift
class BackgroundUploadExtension: PHBackgroundResourceUploadJobExtension {
    private let isCancelled = Atomic<Bool>(false)

    func processJobs() async -> PHBackgroundResourceUploadProcessingResult {
        // Perform work, checking cancellation periodically.
        if isCancelled.load(ordering: .acquiring) {
            return .processing
        }

        // Return `.completed` if you've processed all items, and
        // `.processing` if there are resources remaining to upload.
        return .completed
    }

    func willTerminate() async {
        // Signal the `processJobs()` method to exit.
        isCancelled.store(true, ordering: .releasing)

        // Perform any necessary clean up.
    }
}
```

- Developer Mode (iOS / macOS / Mac Catalyst 27.0) removes the runtime limit and backoff and raises priority. It takes effect only when the host app and extension are built and run from Xcode with development signing. In iOS enable Settings > Developer > Photos > Resource Upload Test Mode. On macOS and Mac Catalyst:

```sh
defaults write com.apple.photos.shareddefaults backgroundResourceUploadDeveloperMode -bool YES
```

Remove it with:

```sh
defaults delete com.apple.photos.shareddefaults backgroundResourceUploadDeveloperMode
```

- Source: https://developer.apple.com/documentation/photokit/uploading-asset-resources-in-the-background (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/photos/phbackgroundresourceuploadjobextension (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/photos/phphotolibrary/enableuploadjobextension(with:) (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/photos/phphotolibrary/setuploadjobextensionenabled(_:) (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/photos/phassetresourceuploadjoboptions (fetched 2026-12-26)

## Related

- [PHAssetResourceUploadJob](./phassetresourceuploadjob.md)
- [PHPhotoLibrary](./phphotolibrary.md)
