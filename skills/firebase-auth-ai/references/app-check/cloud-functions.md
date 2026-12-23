---
source: https://firebase.google.com/docs/app-check/cloud-functions
---

# Enforce App Check in Cloud Functions

Reject requests with missing or invalid App Check tokens in callable functions, and optionally consume tokens to protect against replay attacks. First [monitor the metrics](./monitor-functions-metrics.md) to understand how enforcement will affect your users.

## Signature / Usage

Use `firebase-functions` 4.0.0 or newer.

```bash
npm install firebase-functions@">=4.0.0"
```

### Enable enforcement

2nd gen:

```javascript
const { onCall } = require("firebase-functions/v2/https");

exports.yourV2CallableFunction = onCall(
  {
    enforceAppCheck: true, // Reject requests with missing or invalid App Check tokens.
  },
  (request) => {
    // request.app contains data from App Check, including the app ID.
    // Your function logic follows.
    ...
  }
);
```

1st gen:

```javascript
const functions = require("firebase-functions/v1");

exports.yourV1CallableFunction = functions
  .runWith({
    enforceAppCheck: true, // Reject requests with missing or invalid App Check tokens.
  })
  .https.onCall((data, context) => {
    // context.app contains data from App Check, including the app ID.
    // Your function logic follows.
    ...
  });
```

Redeploy the functions. The Cloud Functions client SDKs attach an App Check token automatically when you invoke a callable function.

```bash
firebase deploy --only functions
```

### Replay protection (beta)

Grant the "Firebase App Check Token Verifier" role to the service account used by the function, then set `consumeAppCheckToken` to `true`. Once a token is consumed, it cannot be used again. Consuming alone does not reject a reused token: the handler still runs with `alreadyConsumed` set to `true`, so it must check the flag and reject the request.

Adapted (not in the official docs): reject the request when `request.app.alreadyConsumed` is `true`.

```javascript
const { onCall, HttpsError } = require("firebase-functions/v2/https");

exports.yourV2CallableFunction = onCall(
  {
    enforceAppCheck: true, // Reject requests with missing or invalid App Check tokens.
    consumeAppCheckToken: true // Consume the token after verification.
  },
  (request) => {
    if (request.app.alreadyConsumed) {
      throw new HttpsError("permission-denied", "App Check token already consumed.");
    }

    // request.app contains data from App Check, including the app ID.
    // Your function logic follows.
    ...
  }
);
```

1st gen:

Adapted (not in the official docs): reject the request when `context.app.alreadyConsumed` is `true`.

```javascript
const functions = require("firebase-functions/v1");

exports.yourV1CallableFunction = functions
  .runWith({
      enforceAppCheck: true, // Reject requests with missing or invalid App Check tokens.
      consumeAppCheckToken: true // Consume the token after verification.
  })
  .https.onCall((data, context) => {
      if (context.app.alreadyConsumed) {
        throw new functions.https.HttpsError("permission-denied", "App Check token already consumed.");
      }

      // context.app contains data from App Check, including the app ID.
      // Your function logic follows.
      ...
  });
```

The Web client must request limited-use tokens when it calls such a function:

```javascript
import { getFunctions, httpsCallable } from "firebase/functions";

const yourCallableFunction = httpsCallable(
  getFunctions(),
  "yourCallableFunction",
  { limitedUseAppCheckTokens: true },
);
await yourCallableFunction();
```

## Options / Props

| Name | Description |
| --- | --- |
| `enforceAppCheck` | Runtime option. Rejects requests with missing or invalid App Check tokens |
| `consumeAppCheckToken` | Runtime option (beta). Consumes the token after verification |
| `request.app.alreadyConsumed` / `context.app.alreadyConsumed` | `true` when a token verified with `consumeAppCheckToken` was already consumed. The request is not rejected automatically (2nd gen / 1st gen) |
| `limitedUseAppCheckTokens` | Web `httpsCallable` option. Acquires a consumable limited-use token for the call |
| `request.app` / `context.app` | App Check data, including the app ID (2nd gen / 1st gen) |

## Notes

- Source: https://firebase.google.com/docs/app-check/cloud-functions (retrieved 2026-12-23)
- The replay protection beta supports only the Cloud Functions SDK for Node.js. It adds a network round trip to token verification, so it is typically enabled only on particularly sensitive endpoints.
- The role is already granted if you explicitly initialize the Admin SDK with your project's Admin SDK service account credentials. With the default Admin SDK configuration, grant it to the App Engine default service account (1st gen) or the Default compute service account (2nd gen).
- Adapted: the official replay protection examples do not check `alreadyConsumed`. `firebase-functions` 7.4.1 stores the `verifyToken(token, { consume: true })` result in `request.app` / `context.app` and rejects only invalid or missing tokens (`lib/common/providers/https.js`); its type documentation suggests rejecting the request or requiring additional checks when `alreadyConsumed` is `true` (`lib/common/providers/https.d.ts`).
- `...` in the examples is a placeholder for your function logic.
- App Check does not authenticate the user. Check `request.auth` (or `context.auth`) and authorize the operation separately.
- Adapted: the `enforceAppCheck` examples are reindented; the official indentation is broken.

## Related

- [App Check overview](./overview.md)
- [Monitor request metrics](./monitor-functions-metrics.md)
- [Verify tokens on a custom backend](./custom-resource-backend.md)
- [Web debug provider](./web-debug-provider.md)
