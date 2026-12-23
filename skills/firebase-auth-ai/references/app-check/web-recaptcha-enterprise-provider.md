---
source: https://firebase.google.com/docs/app-check/web/recaptcha-enterprise-provider
---

# App Check with reCAPTCHA Enterprise (Web)

Set up App Check in a web app with the reCAPTCHA Enterprise provider. App Check uses score-based reCAPTCHA keys, so the provider is invisible to users and never requires them to solve a challenge.

## Signature / Usage

1. Add Firebase to your JavaScript project.
2. On the [Fraud Defense page](https://console.cloud.google.com/security/recaptcha) of the Google Cloud console, enable the reCAPTCHA Enterprise API if prompted and create a **Web**-type key that lists each domain of your web apps. Leave "Use checkbox challenge" unselected. See [Create score-based reCAPTCHA keys](./recaptcha-keys.md).
3. In the Firebase console, go to **Security** > **App Check**, and in the **Apps** tab register your web apps with the reCAPTCHA Enterprise provider and the key.
4. Initialize App Check early in your app, before you access any Firebase service. Pass the same key that you registered.

```javascript
import { initializeApp } from "firebase/app";
import { initializeAppCheck, ReCaptchaEnterpriseProvider } from "firebase/app-check";

const app = initializeApp({
  // Your Firebase configuration object.
});

// Create a ReCaptchaEnterpriseProvider instance
// using your reCAPTCHA Enterprise key and pass it to `initializeAppCheck()`.
const appCheck = initializeAppCheck(app, {
  provider: new ReCaptchaEnterpriseProvider(RECAPTCHA_KEY),
  isTokenAutoRefreshEnabled: true // Set to true to allow auto-refresh.
});
```

5. Distribute the updated app. [Monitor request metrics](./monitor-metrics.md), then [enable enforcement](./enable-enforcement.md) (for Cloud Functions, see [Enforce App Check in Cloud Functions](./cloud-functions.md)).

## Options / Props

| Name | Description |
| --- | --- |
| `new ReCaptchaEnterpriseProvider(siteKey)` | Attestation provider built from your reCAPTCHA Enterprise key |
| `isTokenAutoRefreshEnabled` | Set to `true` so that the SDK refreshes App Check tokens automatically; it does not by default. You can also call `setTokenAutoRefreshEnabled(appCheck, true)` |
| Token TTL (console) | Between 30 minutes and 7 days; the default of 1 hour is reasonable for most apps. The library refreshes tokens at approximately half the TTL |
| App risk threshold (console) | Minimum reCAPTCHA Enterprise score (0.0 to 1.0, in steps of 0.1) treated as legitimate; scores strictly below it are rejected. The default 0.5 is recommended for most use cases |

### App risk threshold

- On the no-cost Spark plan only the score levels 0.1, 0.3, 0.7, and 0.9 are available, and App Check accepts only the thresholds 0.1, 0.3, 0.5, 0.7, and 0.9. Linking a Cloud Billing account (the Blaze plan) enables all 11 levels and triggers an automatic security review of the project.
- 0.0 is not recommended because it disables abuse protection. 1.0 is not recommended because it can deny legitimate users.
- Raise the threshold gradually while App Check is enforced, and monitor request metrics to check that traffic is not disrupted.
- Monitor the score distribution on the reCAPTCHA Enterprise page in the Google Cloud console.

## Notes

- Source: https://firebase.google.com/docs/app-check/web/recaptcha-enterprise-provider (retrieved 2026-12-23)
- App Check does not support web apps that serve on more than 250 domains.
- Never add `localhost` as a domain to a reCAPTCHA key that is deployed, or will be deployed, to production. Use the [debug provider](./web-debug-provider.md) for local development and CI.
- Register all apps of the project with an attestation provider: once a service is enforced, only registered apps can access it.
- Shorter TTLs reduce the window in which a leaked token can be abused, but attest more often, which adds latency and uses quota or cost faster.
- Pricing: App Check creates an assessment each time the app refreshes its App Check token, and assessments above the no-cost quota are charged. By default the app refreshes the token twice every hour.
- reCAPTCHA Enterprise is one feature of the product that some Google Cloud pages call Google Cloud Fraud Defense.
- If you need reCAPTCHA Enterprise features that App Check does not implement, use a [custom provider](./web-custom-provider.md).

## Related

- [App Check overview](./overview.md)
- [Web reCAPTCHA v3 provider](./web-recaptcha-provider.md)
- [Send tokens to a custom backend](./web-custom-resource.md)
