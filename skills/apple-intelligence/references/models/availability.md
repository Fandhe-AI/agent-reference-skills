---
source: https://developer.apple.com/documentation/foundationmodels/systemlanguagemodel/availability-swift.enum, https://developer.apple.com/documentation/foundationmodels/systemlanguagemodel/availability-swift.enum/unavailablereason, https://developer.apple.com/documentation/foundationmodels/detecting-available-apple-foundation-models
---

# SystemLanguageModel.Availability

The availability status for a specific system language model.

## Signature / Usage

```swift
@frozen enum Availability
```

```swift
switch SystemLanguageModel.default.availability {
case .available:
    // Show your intelligence UI.
case .unavailable(.deviceNotEligible):
    // Show an alternative UI.
case .unavailable(.modelNotReady):
    // The model isn't ready because it's downloading or because
    // of other system reasons.
case .unavailable(let other):
    // The model is unavailable for an unknown reason.
}
```

For example, `SystemLanguageModel` has these unavailable cases:

```swift
let logger = Logger(subsystem: "com.example.MyApp", category: "ModelAvailability")

switch model.availability {
case .available:
    logger.info("The model is available and ready to use.")
case .unavailable(.deviceNotEligible):
    logger.info("This device isn't eligible to run the model.")
case .unavailable(.appleIntelligenceNotEnabled):
    logger.info("Apple Intelligence isn't enabled on the device.")
case .unavailable(.modelNotReady):
    logger.info("The model isn't ready due to download or system reasons.")
@unknown default:
    logger.info("The model is unavailable for a reason added after you wrote this code.")
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| available | case | The system is ready to make requests. |
| unavailable(_:) | case | The system isn't ready for requests. |
| UnavailableReason | nested type | The reason the system language model is unavailable. |

## Notes

- Availability: iOS 26.0+, iPadOS 26.0+, Mac Catalyst 26.0+, macOS 26.0+, visionOS 26.0+.
- Read the value through `SystemLanguageModel.availability`; `SystemLanguageModel.isAvailable` is the Boolean shortcut.
- `UnavailableReason` has three cases: `appleIntelligenceNotEnabled` (Apple Intelligence is not enabled on the system), `deviceNotEligible` (the device does not support Apple Intelligence), and `modelNotReady` (the models aren't available on the device).
- In iOS 27, iPadOS 27, macOS 27, and visionOS 27 or later, Apple Intelligence is on by default and can no longer be turned off. Source: https://developer.apple.com/documentation/foundationmodels/detecting-available-apple-foundation-models (fetched 2026-12-23).
- Source fetched 2026-12-23 (DocC JSON; no version in URL).

## Related

- [SystemLanguageModel](./system-language-model.md)
- [SystemLanguageModel.Error](./system-language-model-error.md)
- [PrivateCloudComputeLanguageModel](./private-cloud-compute-language-model.md)
