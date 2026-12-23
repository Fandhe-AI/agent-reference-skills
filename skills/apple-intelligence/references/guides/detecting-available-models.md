---
source: https://developer.apple.com/documentation/foundationmodels/detecting-available-apple-foundation-models
---

# Detecting available Apple Foundation Models

Discover which Apple Foundation Models your app can use across devices and platforms.

## Signature / Usage

Create the default on-device model and, separately, the Private Cloud Compute (PCC) model. Create a single `PrivateCloudComputeLanguageModel` instance and share it across the app.

```swift
let model = SystemLanguageModel.default
```

```swift
// Logs a warning if the entitlement is missing.
let pccModel = PrivateCloudComputeLanguageModel()
```

Check `isAvailable` for a quick Boolean result:

```swift
let model = SystemLanguageModel.default
if model.isAvailable {
    // The model is ready to use.
}
```

Use `availability` to find out why a model is unavailable:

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

```swift
switch pccModel.availability {
case .available:
    logger.info("The PCC model is available and ready to use.")
case .unavailable(.deviceNotEligible):
    logger.info("The device doesn't support Apple Intelligence.")
case .unavailable(.systemNotReady):
    logger.info("The system isn't yet ready to serve PCC requests.")
@unknown default:
    logger.info("The PCC model is unavailable for a reason added after you wrote this code.")
}
```

Treat the PCC quota as a final availability check:

```swift
if pccModel.quotaUsage.isLimitReached {
    // The PCC model is unavailable for the rest of the day.
} else {
    // The PCC model is ready to use.
}
```

Detect the on-device model variant:

```swift
let logger = Logger(subsystem: "com.example.MyApp", category: "ModelVariant")

// In iOS 27, iPadOS 27, macOS 27, and visionOS 27 or later, use the `variant` property.
if #available(iOS 27.0, iPadOS 27.0, macOS 27.0, visionOS 27.0, *) {
    let variant = SystemLanguageModel.default.variant
    switch variant {
    case .core3:
        // This logs AFM 3 Core.
        logger.info("Model detected: \(variant.displayName)")
    case .coreAdvanced3:
        // This logs AFM 3 Core Advanced.
        logger.info("Model detected: \(variant.displayName)")
    default:
        logger.warning("Detected an unrecognized model variant: \(variant.displayName)")
    }
} else if #available(iOS 26.4, iPadOS 26.4, macOS 26.4, visionOS 26.4, *) {
    // iOS 26.4, iPadOS 26.4, macOS 26.4, and visionOS 26.4 or later have AFM 2.1 Core.
    logger.info("Model detected: AFM 2.1 Core")
} else {
    // iOS 26.0 to 26.3, iPadOS 26.0 to 26.3, macOS 26.0 to 26.3, and visionOS 26.0 to 26.3 have AFM 2 Core.
    logger.info("Model detected: AFM 2 Core")
}
```

## Options / Props

### Models

| Model | Size | Where it runs | Framework symbol |
| --- | --- | --- | --- |
| AFM Core Advanced | 20 billion parameters, 8K tokens context | on-device | `SystemLanguageModel` |
| AFM Core | 3 billion parameters, 4-8K tokens context | on-device | `SystemLanguageModel` |
| AFM Cloud | 32K tokens context | server | `PrivateCloudComputeLanguageModel` |

### SystemLanguageModel versions by OS

| OS version | Models |
| --- | --- |
| iOS, iPadOS, macOS, visionOS 27.0 or later | AFM 3 Core, AFM 3 Core Advanced |
| iOS, iPadOS, macOS, visionOS 26.4 or later | AFM 2.1 Core |
| iOS, iPadOS, macOS, visionOS 26.0 or later | AFM 2 Core |

### On-device model in OS 27, by chip and unified memory

| Apple silicon chips | Model |
| --- | --- |
| A19 Pro, A20 Pro | AFM 3 Core Advanced |
| A17 Pro, A18, A18 Pro, A19 | AFM 3 Core |
| M3 and later, with at least 12GB of unified memory | AFM 3 Core Advanced |
| M3 or M4, with 8GB of unified memory | AFM 3 Core |
| M1 and M2 families | AFM 3 Core |

### AFM 3 Core context window size

AFM 3 Core runs with a 4K token context window in the 27.0 and 27.1 versions of iOS, iPadOS, macOS, and visionOS. In 27.2 and later:

| Apple silicon chips | Context window size |
| --- | --- |
| A17 Pro, A18, A18 Pro, A19 | 8K |
| M2 family and later | 8K |
| M1 family | 4K |

AFM 3 Core Advanced has an 8K token context window. AFM 2 Core runs with a 4K token context window.

## Notes

- Check `contextSize` at runtime for the exact number of tokens available; it varies by model, device, and system version.
- Each device has a single on-device model; an app can't choose the variant or version. Customized use cases such as `contentTagging` aren't available unless the default general use case is, so check `.default` first.
- PCC: without the `com.apple.developer.private-cloud-compute` entitlement, authentication fails with a warning, and the app crashes with a fatal error when it sends the model a prompt for the first time. `availability` can still return `.available`, because it assumes authentication already happened.
- `appleIntelligenceNotEnabled` occurs in iOS 26, iPadOS 26, macOS 26, and visionOS 26. In iOS 27, iPadOS 27, macOS 27, and visionOS 27 or later, Apple Intelligence is on by default and can no longer be turned off.
- AFM Cloud is the same on every device and OS version and is updated for everyone at once.
- Language, region, and device storage requirements also affect availability. The per-device lists (iPhone, iPad, Mac, Apple Vision Pro, and AFM 3 Cloud on watchOS) are on the source page.
- Source: https://developer.apple.com/documentation/foundationmodels/detecting-available-apple-foundation-models (fetched 2026-12-23, DocC JSON; no version in URL).

## Related

- [Updating prompts for new model versions](./updating-prompts-for-new-model-versions.md)
- [Managing the context window](./managing-the-context-window.md)
- [Adding server-side intelligence with Private Cloud Compute](./private-cloud-compute.md)
- [SystemLanguageModel.Availability](../models/availability.md)
