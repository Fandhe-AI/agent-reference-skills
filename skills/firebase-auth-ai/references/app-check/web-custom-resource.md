---
source: https://firebase.google.com/docs/app-check/web/custom-resource
---

# Send App Check tokens to a custom backend (Web)

Protect your own backend with App Check: the client sends a token with each request, and the backend [verifies it](./custom-resource-backend.md). Add App Check to the app first, with the [reCAPTCHA Enterprise provider](./web-recaptcha-enterprise-provider.md) or a [custom provider](./web-custom-provider.md).

## Signature / Usage

Before each request, get a valid App Check token with `getToken()`; the library refreshes it if necessary. Send it in a custom HTTP header.

```javascript
import { initializeAppCheck, getToken } from 'firebase/app-check';

const appCheck = initializeAppCheck(
    app,
    { provider: provider } // ReCaptchaV3Provider or CustomProvider
);

const callApiWithAppCheckExample = async () => {
  let appCheckTokenResponse;
  try {
      appCheckTokenResponse = await getToken(appCheck, /* forceRefresh= */ false);
  } catch (err) {
      // Handle any errors if the token was not retrieved.
      return;
  }

  // Include the App Check token with requests to your server.
  const apiResponse = await fetch('https://yourbackend.example.com/yourApiEndpoint', {
      headers: {
          'X-Firebase-AppCheck': appCheckTokenResponse.token,
      }
  });

  // Handle response from your backend.
};
```

### Replay protection (beta)

For an endpoint that has [replay protection](./custom-resource-backend.md) enabled, acquire the token with `getLimitedUseToken()` instead of `getToken()`.

```javascript
import { getLimitedUseToken } from "firebase/app-check";

// ...

appCheckTokenResponse = await getLimitedUseToken(appCheck);
```

## Options / Props

| Name | Description |
| --- | --- |
| `getToken(appCheck, forceRefresh)` | Returns the current App Check token result; `token` is the value to send |
| `getLimitedUseToken(appCheck)` | Returns a limited-use token that the backend can consume |
| `X-Firebase-AppCheck` | Request header used by the example |

## Notes

- Source: https://firebase.google.com/docs/app-check/web/custom-resource (retrieved 2026-12-23)
- Do not send App Check tokens as part of URLs, including query parameters: that exposes them to accidental leakage and interception. A custom HTTP header is the recommended approach.
- `app` and `provider` in the example are your Firebase app and attestation provider. `appCheckTokenResponse` in the replay protection snippet is the variable from the first example.

## Related

- [Verify tokens on a custom backend](./custom-resource-backend.md)
- [App Check overview](./overview.md)
