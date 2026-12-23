---
source: https://firebase.google.com/docs/app-check/web/custom-provider
---

# App Check with a custom provider (Web)

Use your own App Check provider in a web app. First implement [the server side of the provider](./custom-provider.md).

## Signature / Usage

Create a provider object with a `getToken()` method that collects your proof of authenticity, sends it to your token acquisition service, and returns an App Check token.

```javascript
import { CustomProvider } from "firebase/app-check";

const appCheckCustomProvider = new CustomProvider({
  getToken: () => {
    return new Promise((resolve, _reject) => {
      // TODO: Logic to exchange proof of authenticity for an App Check token and
      // expiration time.

      // ...

      const appCheckToken = {
        token: tokenFromServer,
        expireTimeMillis: expirationFromServer * 1000
      };

      resolve(appCheckToken);
    });
  }
});
```

Initialize App Check before you access any Firebase service.

```javascript
import { initializeApp } from "firebase/app";
import { initializeAppCheck } from "firebase/app-check";

const app = initializeApp({
  // Your firebase configuration object
});

const appCheck = initializeAppCheck(app, {
  provider: appCheckCustomProvider,

  // Optional argument. If true, the SDK automatically refreshes App Check
  // tokens as needed.
  isTokenAutoRefreshEnabled: true
});
```

## Options / Props

| Name | Description |
| --- | --- |
| `getToken` | Returns a promise of `{ token, expireTimeMillis }`. The App Check SDK caches tokens, so always get a new one here |
| `provider` | The `CustomProvider` instance |
| `isTokenAutoRefreshEnabled` | If `true`, the SDK refreshes App Check tokens automatically as needed |

## Notes

- Source: https://firebase.google.com/docs/app-check/web/custom-provider (retrieved 2026-12-23)
- `tokenFromServer` and `expirationFromServer` are placeholders for the response of your service. The expiration is multiplied by 1000 because `expireTimeMillis` is in milliseconds.
- `app` is the Firebase app instance returned by `initializeApp`, and the two snippets belong in the same module.
- The app sends tokens with requests to Firebase, but products do not require valid tokens until you enable enforcement. [Monitor request metrics](./monitor-metrics.md) first, then [enable enforcement](./enable-enforcement.md) (for Cloud Functions, see [Enforce App Check in Cloud Functions](./cloud-functions.md)).
- For local development and CI, use the [debug provider](./web-debug-provider.md).

## Related

- [Custom provider (server side)](./custom-provider.md)
- [Web reCAPTCHA Enterprise provider](./web-recaptcha-enterprise-provider.md)
