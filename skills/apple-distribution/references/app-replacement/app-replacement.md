# App Replacement

An entitlement that allows an app to offer to migrate settings and data from an older app with a specified app identifier and replace it.

## Signature / Usage

```xml
<plist>
<dict>
    <key>com.apple.developer.superseded-application-identifiers</key>
    <array>
    <string>com.example.app-v3</string>
    <string>com.example.app-v2</string>
    <string>com.example.app-v1</string>
    </array>
</dict>
</plist>
```

## Options / Props

| Key | Type | Description |
| --- | --- | --- |
| `com.apple.developer.superseded-application-identifiers` | array of strings | Identifiers of the original apps associated with your developer account, in priority order. |

## Notes

- Availability differs between Apple's pages: the entitlement reference lists iOS 27.1 and iPadOS 27.1, while the December 14, 2026 developer news says App Replacement works starting with iOS 27.2 and iPadOS 27.2. Target 27.2 or later if you follow the announcement.
- On the first launch, the system checks the identifiers in the listed order. For the first one that matches an installed app, the person is offered the replacement; if they agree, the new app inherits the old app's data and settings, takes over its icon and Home Screen position, and the system removes the old app when migration completes. The offer runs only once.
- Both apps must belong to the same Apple Developer Program account and have substantively the same primary purpose and functionality.
- Request the entitlement with the [App Replacement Request](https://developer.apple.com/contact/request/app-replacement/) form, then add the **App Replacement** capability in Xcode (Signing & Capabilities) and edit the entitlements array.
- Test the full replacement and migration flow with TestFlight (internally and/or externally) before release.
- The App Store Connect API 4.6.1 `CapabilityType` enum has no value for this capability.
- The Apple Developer Program License Agreement has terms for the App Replacement Entitlement (Definitions, Section 3.3.8(k)).
- Source: https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.superseded-application-identifiers (fetched 2026-12-26)
- Source: https://developer.apple.com/news/migrate-users-with-app-replacement (fetched 2026-12-26)
- Source: https://developer.apple.com/news/?id=17mwd36z (fetched 2026-12-26)

## Related

- [Bundle ID Capabilities](../asc-provisioning-extra/bundle-id-capabilities.md)
