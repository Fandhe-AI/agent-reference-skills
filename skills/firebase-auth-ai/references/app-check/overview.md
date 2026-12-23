---
source: https://firebase.google.com/docs/app-check
---

# Firebase App Check

App Check protects app backends from abuse by preventing unauthorized clients from accessing them. It works with Google services (including Firebase and Google Cloud services) and with your own custom backends. An attestation provider attests that requests come from your authentic app, from an authentic and untampered device, or both.

## Signature / Usage

1. The app interacts with the provider of your choice to obtain an attestation of the app or device's authenticity.
2. The attestation is sent to the App Check server, which verifies it with the parameters registered for the app and returns an App Check token with an expiration time.
3. The App Check client SDK caches the token and sends it with requests to protected services.

A protected service accepts only requests that carry a current, valid App Check token. Once enforcement is enabled, requests without a valid attestation are rejected, as are requests from apps or platforms you haven't authorized.

For Cloud Functions, enforcement is a runtime option of a callable function.

Snippet excerpted and condensed from <https://firebase.google.com/docs/app-check/cloud-functions>.

```javascript
exports.yourV2CallableFunction = onCall(
  { enforceAppCheck: true },
  (request) => {
    // Your function logic follows.
  }
);
```

## Options / Props

| Name | Description |
| --- | --- |
| Google services | Firebase Authentication (Preview), Firebase SQL Connect, Cloud Firestore, Realtime Database, Cloud Storage for Firebase, Cloud Functions for Firebase (callable functions only), Firebase AI Logic, Maps JavaScript API, Places API (New), Navigation SDKs, Google Identity for iOS |
| Custom backends | Your own non-Google backend resources, such as a self-hosted backend |
| Built-in provider (Web) | reCAPTCHA Enterprise |
| Built-in providers (Apple) | DeviceCheck, App Attest, reCAPTCHA Enterprise |
| Built-in providers (Android) | Play Integrity, reCAPTCHA Enterprise |
| Custom provider | Your own service that uses a third-party attestation provider or your own techniques |

## Notes

- Source: https://firebase.google.com/docs/app-check (retrieved 2026-12-23)
- App Check and Firebase Authentication are complementary. Authentication authenticates users and protects them; App Check attests the app or device and protects you, the developer. App Check is not a replacement for user authentication.
- App Check prevents some, but not all, abuse vectors. It does not guarantee the elimination of all abuse.
- Quotas come from the attestation providers: DeviceCheck and App Attest are subject to Apple's limits; the Play Integrity Standard API tier has a daily quota of 10,000 calls; reCAPTCHA Enterprise is no-cost for 10,000 assessments each month and has a cost beyond that. The App Check service also has per-project request quotas that normal usage does not typically deplete.

## Related

- [Enforce App Check in Cloud Functions](./cloud-functions.md)
- [Monitor request metrics](./monitor-functions-metrics.md)
- [Custom provider](./custom-provider.md)
- [Web reCAPTCHA Enterprise provider](./web-recaptcha-enterprise-provider.md)
- [Enable enforcement](./enable-enforcement.md)
- [Verify tokens on a custom backend](./custom-resource-backend.md)
