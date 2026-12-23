---
source: https://firebase.google.com/docs/app-check/custom-provider
---

# Custom App Check provider (server side)

Implement your own App Check provider when you want a provider other than the built-in ones, use a built-in provider in unsupported ways, verify platforms other than Apple, Android, and web, or apply your own verification techniques.

## Signature / Usage

You need a secure backend that runs the Node.js Firebase Admin SDK (Cloud Functions, Cloud Run, or your own server). It receives proof of authenticity from your clients and, if the proof passes your assessment, returns an App Check token. Create an endpoint, for example with Cloud Functions:

Adapted (not in the official docs): load `firebase-functions`, which the official snippet uses without loading it.

```javascript
const functions = require('firebase-functions');

// Create endpoint at https://example-app.cloudfunctions.net/fetchAppCheckToken
exports.fetchAppCheckToken = functions.https.onRequest((request, response) => {
  // ...
});
```

Add the logic that assesses the authenticity data. If the client is authentic, mint a token with the Admin SDK and return it with its expiration time.

Adapted (not in the official docs): use `initializeApp` from `firebase-admin/app` and `getAppCheck` from `firebase-admin/app-check` instead of `admin.appCheck()`.

```javascript
const { initializeApp } = require('firebase-admin/app');
const { getAppCheck } = require('firebase-admin/app-check');
initializeApp();

// ...

getAppCheck().createToken(appId)
    .then(function (appCheckToken) {
      // Token expires in an hour.
      const expiresAt = Math.floor(Date.now() / 1000) + 60 * 60;

      // Return appCheckToken and expiresAt to the client.
    })
   .catch(function (err) {
     console.error('Unable to create App Check token.');
     console.error(err);
   });
```

If you can't verify the client's authenticity, return an error such as HTTP 403.

## Options / Props

| Name | Description |
| --- | --- |
| `createToken(appId, options)` | Mints an App Check token for the app. `options` is an `AppCheckTokenOptions` object |
| Token TTL | Any value between 30 minutes and 7 days; the default is 1 hour, which is reasonable for most apps |

## Notes

- Source: https://firebase.google.com/docs/app-check/custom-provider (retrieved 2026-12-23)
- Shorter TTLs are more secure because a leaked or intercepted token can be abused for less time. They also make the app attest more often, which adds latency.
- `expiresAt` in the example assumes the default TTL of one hour. Change it together with the TTL.
- If token creation fails with a signing error, make sure the service account has the required permissions; see the [troubleshooting section](https://firebase.google.com/docs/auth/admin/create-custom-tokens#troubleshooting).
- Adapted: `firebase-admin` 14.7.0 has no `admin.appCheck()` on its root entry point (`lib/index.js`); `getAppCheck()` is exported from `firebase-admin/app-check`.
- Adapted: `require('firebase-functions')` resolves to the 2nd gen API in `firebase-functions` 7.4.1, which exports `https`.
- Do not mint tokens for requests you have not verified: an open endpoint defeats App Check.
- For the client side, see the [Web custom provider guide](https://firebase.google.com/docs/app-check/web/custom-provider).

## Related

- [App Check overview](./overview.md)
- [Enforce App Check in Cloud Functions](./cloud-functions.md)
