---
source: https://firebase.google.com/docs/app-check/web/recaptcha-provider
---

# App Check with reCAPTCHA v3 (Web)

**Use reCAPTCHA Enterprise for new integrations.** The official page strongly recommends that apps using reCAPTCHA v3 upgrade when possible; see [App Check with reCAPTCHA Enterprise](./web-recaptcha-enterprise-provider.md). reCAPTCHA v3 is invisible to users and never requires them to solve a challenge.

## Signature / Usage

1. Add Firebase to your JavaScript project.
2. [Register your site for reCAPTCHA v3](https://www.google.com/recaptcha/admin/create) and get the site key and secret key.
3. In the Firebase console, go to **Security** > **App Check**, and in the **Apps** tab register your apps with the reCAPTCHA provider and the *secret key*.
4. Initialize App Check with the *site key* before you access any Firebase service.

```javascript
import { initializeApp } from "firebase/app";
import { initializeAppCheck, ReCaptchaV3Provider } from "firebase/app-check";

const app = initializeApp({
  // Your firebase configuration object
});

// Pass your reCAPTCHA v3 site key (public key) to activate(). Make sure this
// key is the counterpart to the secret key you set in the Firebase console.
const appCheck = initializeAppCheck(app, {
  provider: new ReCaptchaV3Provider('abcdefghijklmnopqrstuvwxy-1234567890abcd'),

  // Optional argument. If true, the SDK automatically refreshes App Check
  // tokens as needed.
  isTokenAutoRefreshEnabled: true
});
```

5. [Monitor request metrics](./monitor-metrics.md), then [enable enforcement](./enable-enforcement.md) (for Cloud Functions, see [Enforce App Check in Cloud Functions](./cloud-functions.md)).

## Options / Props

| Name | Description |
| --- | --- |
| `new ReCaptchaV3Provider(siteKey)` | Attestation provider built from the reCAPTCHA v3 site key (public key) |
| `isTokenAutoRefreshEnabled` | Set to `true` so that the SDK refreshes App Check tokens automatically |
| Token TTL (console) | Between 30 minutes and 7 days; the default of 1 day is reasonable for most apps. The library refreshes tokens at approximately half the TTL |
| App risk threshold (console) | Minimum reCAPTCHA v3 score (0.0 to 1.0) treated as legitimate; scores strictly below it are rejected. The default 0.5 is recommended for most use cases |

## Notes

- Source: https://firebase.google.com/docs/app-check/web/recaptcha-provider (retrieved 2026-12-23)
- The secret key goes into the Firebase console only; the app code uses the site key.
- The comments in the official example mention passing the key to `activate()`, which is the namespaced API; the modular API passes it to `ReCaptchaV3Provider`.
- Raising the app risk threshold can block legitimate users. The official reCAPTCHA v3 page says to consider temporarily unenforcing App Check for all enforced services before raising it, and to check the [request metrics](https://firebase.google.com/docs/app-check/monitor-metrics) before resuming enforcement. Those services are unprotected while App Check is unenforced. For Firebase AI Logic, unenforcing is strongly not recommended and is only possible until January 21, 2027 (see [App Check for AI Logic](../ai-logic/app-check.md)).
- A threshold of 1.0 can deny legitimate users, and 0.0 disables abuse protection.
- Shorter TTLs are more secure but attest more often, which adds latency and uses quota or cost faster.
- reCAPTCHA Enterprise gives up to 10,000 assessments per month at no cost. See the [comparison of features](https://cloud.google.com/recaptcha-enterprise/docs/compare-versions).
- You usually need to register all apps of the project, because only registered apps can access an enforced product.

## Related

- [App Check overview](./overview.md)
- [Web debug provider](./web-debug-provider.md)
