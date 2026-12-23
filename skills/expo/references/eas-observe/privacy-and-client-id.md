---
source: https://docs.expo.dev/eas/observe/reference/store-privacy-declarations/
---

# Expo Observe: Privacy declarations and client ID

Every record carries the Expo Services client ID, session ID, device and OS details, app and update versions, and environment. The server also sees the IP address. You are responsible for the accuracy of your store declarations.

## Signature / Usage

`Observe.clientId` is a string on Android and iOS and `null` on web:

```tsx
import { Observe } from 'expo-observe';

console.log(Observe.clientId);
// 'f81d4fae-7dec-41d0-a765-00a0c91e6bf6'
```

## Options / Props

| Data | Google Play Data safety | App Store privacy (purpose) |
| --- | --- | --- |
| Timings | App info and performance > Diagnostics | Performance Data (App Functionality) |
| Device and app attributes, battery, thermal, network | — | Other Diagnostic Data (App Functionality) |
| Client ID | Device or other IDs | Device ID (App Functionality, Analytics) |
| IP-derived location | Location > Approximate location | Coarse Location (Analytics) |
| Errors and crashes | App info and performance > Crash logs | Crash Data (App Functionality) |
| Route names, events | App activity > App interactions | Product Interaction (Analytics) |
| Feedback | App activity > Other user-generated content | Other User Content (Analytics) |

Google Play: collected (not shared, because Expo is a service provider), not ephemeral, purpose Analytics, required unless every user can opt out (`dispatchingEnabled: false` in every `configure()` call, or `Observe.setConsent('not-granted')`). Apple: not linked to the user and not used for tracking, unless your code adds a user ID or account detail (then linked).

## Notes

- The shipped privacy manifest declares Crash Data, Performance Data, Other Diagnostic Data, Device ID, and Product Interaction; add Coarse Location and Other User Content yourself.
- Route parameters and request URLs can carry personal data when navigation integrations or network traces are on.
- On the deletion question, Google allows **Yes** for automatic deletion within 90 days; Expo Observe deletes only after 90 days, so it doesn't meet that condition.
- With a custom endpoint, declare what your backend stores instead.
- The client ID is generated on the device, shared with other Expo Services libraries such as `expo-updates`, stable across updates, and changes when app data is cleared or on reinstall (backup restore may keep it). It determines `sampleRate` membership. Treat it as pseudonymous data.
- If the app also uses `expo-updates`, add its declarations too; one device ID entry covers both.
- Source: https://docs.expo.dev/eas/observe/reference/store-privacy-declarations/ (docs/pages/eas/observe/reference/store-privacy-declarations.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/observe/reference/client-id/ (docs/pages/eas/observe/reference/client-id.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Expo Update privacy declarations](../eas-update/store-privacy-declarations.md)
- [Feedback](./feedback.md)
