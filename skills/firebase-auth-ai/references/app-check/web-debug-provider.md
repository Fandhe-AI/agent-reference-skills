---
source: https://firebase.google.com/docs/app-check/web/debug-provider
---

# App Check debug provider (Web)

After enforcement, features that depend on an enforced backend service do not run from `localhost` or from a continuous integration (CI) environment. Run them with a debug build that uses the App Check debug provider instead of a production attestation provider.

A valid debug token and a debug build give access to your backend services from unverified devices. Do not commit the debug token to a public repository, and do not ship the token or the debug build in production builds. If a registered token is compromised, delete it immediately in the Firebase console.

## Signature / Usage

### Localhost

1. In the debug build, set `self.FIREBASE_APPCHECK_DEBUG_TOKEN` to `true` before you initialize App Check.

```javascript
self.FIREBASE_APPCHECK_DEBUG_TOKEN = true;
initializeAppCheck(app, { /* App Check options */ });
```

2. Visit the app locally and open the browser developer tools. The console prints a debug token:

```text
AppCheck debug token: "123a4567-b89c-12d3-e456-789012345678".
You will need to safelist it in the Firebase console for it to work.
```

3. In the Firebase console, go to **Security** > **App Check** > **Apps** tab, open the app's overflow menu, select **Manage debug tokens**, and register the token.

### CI environment

1. Create a debug token from **Manage debug tokens** in the Firebase console.
2. Add it to the CI system's secure key store (for example, GitHub Actions encrypted secrets) and expose it as an environment variable such as `APP_CHECK_DEBUG_TOKEN_FROM_CI`.
3. In the debug build, set `self.FIREBASE_APPCHECK_DEBUG_TOKEN` to that value before you import App Check.

```javascript
self.FIREBASE_APPCHECK_DEBUG_TOKEN = process.env.APP_CHECK_DEBUG_TOKEN_FROM_CI;
initializeAppCheck(app, { /* App Check options */ });
```

## Options / Props

| Name | Description |
| --- | --- |
| `self.FIREBASE_APPCHECK_DEBUG_TOKEN = true` | Debug mode; the SDK generates a token, stores it in the browser, and prints it |
| `self.FIREBASE_APPCHECK_DEBUG_TOKEN = "<token>"` | Debug mode with a token you already registered, for another browser or machine |

## Notes

- Source: https://firebase.google.com/docs/app-check/web/debug-provider (retrieved 2026-12-23)
- Do not try to enable `localhost` debugging by adding `localhost` to the allowed domains for reCAPTCHA: that would let anyone run your app from their local machines.
- The token printed for localhost is reused whenever you use the app in the same browser on the same machine.
- `app` is your Firebase app instance, and `/* App Check options */` is a placeholder.

## Related

- [App Check overview](./overview.md)
- [Web reCAPTCHA Enterprise provider](./web-recaptcha-enterprise-provider.md)
