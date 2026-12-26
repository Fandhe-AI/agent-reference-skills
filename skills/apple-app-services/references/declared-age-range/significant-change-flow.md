# Significant change flow (sample)

Apple sample code that combines Declared Age Range, PermissionKit, and iCloud key-value storage to present significant app changes.

## Signature / Usage

Detect the regulatory requirements before showing the flow:

```swift
regulatoryFeatures = try await AgeRangeService.shared.requiredRegulatoryFeatures
isComplianceRequired = !regulatoryFeatures.isEmpty
```

Request the person's age range, then branch on the result (`AgeRangeResult` is a type of the sample, not of the framework):

```swift
let response = try await requestAgeRange(ageGates: ageOfMajority)
let result = AgeRangeResult.from(response)
```

Minor — build the question for the parent or guardian:

```swift
case .minor(let ageRange):
    formattedAgeRange = ageRange
    guard complianceManager.requiresParentalConsent else {
        versionManager.handlePendingChanges()
        dismiss()
        return
    }
    let topic = SignificantAppUpdateTopic(description: versionManager.changesDescription)
    parentalQuestion = PermissionQuestion(significantAppUpdateTopic: topic)
```

Verified adult — show the system acknowledgment:

```swift
case .verifiedAdult(let ageRange):
    formattedAgeRange = ageRange
    guard complianceManager.requiresAdultNotification else {
        versionManager.handlePendingChanges()
        dismiss()
        return
    }
    presentSignificantChanges()
```

Unverified adult — block until the account is verified in Settings:

```swift
case .unverifiedAdult:
    phase = .blocked
```

Listen for the parent's response:

```swift
for await response in AskCenter.shared.responses(for: SignificantAppUpdateTopic.self) {
    guard response.choice.answer == .approval else {
        return
    }
    versionManager.handleAllChanges()
}
```

## Options / Props

| Result in the sample | Meaning | What the sample does |
| --- | --- | --- |
| `.minor` | Upper age bound below 18 | Requests parental approval when `significantAppChangeRequiresParentalConsent` applies. |
| `.verifiedAdult` | Adult with a confirmed age declaration | Shows the acknowledgment when `significantAppChangeRequiresAdultNotification` applies. |
| `.unverifiedAdult` | Adult without a confirmed age declaration | Blocks access until verification. |
| `.declinedSharing` | Declined to share the age range | Listed as a category of `AgeRangeResult`. |

## Notes

- The sample is listed for iOS, iPadOS, and Mac Catalyst 26.5 with Xcode 27.0. It needs the Declared Age Range capability and the iCloud Key-value storage capability, and it says to sign in to iCloud on a device with iOS 26.4 or later.
- The age range request in the sample passes an age gate of 18.
- The sample stores acknowledged changes in `NSUbiquitousKeyValueStore` so other devices don't repeat the flow, and uses `AppTransaction.originalAppVersion` to mark changes that already existed at install as handled.
- Compliance obligations depend on applicable law; Apple refers developers to their legal counsel on its age assurance page.
- Source: https://developer.apple.com/documentation/declaredagerange/implementing-age-assurance-and-permissions (fetched 2026-12-26)
- Source: https://developer.apple.com/support/age-assurance/ (fetched 2026-12-26)

## Related

- [Regulatory features](./regulatory-features.md)
- [Significant change](../permissionkit/significant-change.md)
