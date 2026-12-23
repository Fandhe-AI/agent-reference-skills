---
source: https://firebase.google.com/docs/app-check/custom-resource-backend
---

# Verify App Check tokens on a custom backend

Require a valid App Check token on every request to your own backend. The client side is described in [Send tokens to a custom backend (Web)](./web-custom-resource.md).

## Signature / Usage

Your API endpoints must check that each request includes an App Check token and verify it with the Admin SDK. Reject any request that fails either check. With the Node.js Admin SDK and Express.js middleware:

```javascript
import express from "express";
import { initializeApp } from "firebase-admin/app";
import { getAppCheck } from "firebase-admin/app-check";

const expressApp = express();
const firebaseApp = initializeApp();

const appCheckVerification = async (req, res, next) => {
    const appCheckToken = req.header("X-Firebase-AppCheck");

    if (!appCheckToken) {
        res.status(401);
        return next("Unauthorized");
    }

    try {
        const appCheckClaims = await getAppCheck().verifyToken(appCheckToken);

        // If verifyToken() succeeds, continue with the next middleware
        // function in the stack.
        return next();
    } catch (err) {
        res.status(401);
        return next("Unauthorized");
    }
}

expressApp.get("/yourApiEndpoint", [appCheckVerification], (req, res) => {
    // Handle request.
});
```

### Other languages

If your backend uses a language without this support, verify the token with a general-purpose JWT library ([jwt.io](https://jwt.io/libraries)). The verification must:

1. Obtain the App Check public JSON Web Key (JWK) Set from `https://firebaseappcheck.googleapis.com/v1/jwks`.
2. Verify the token signature.
3. Ensure that the header uses the algorithm RS256.
4. Ensure that the header has type JWT.
5. Ensure that the token is issued by Firebase App Check under your project.
6. Ensure that the token has not expired.
7. Ensure that the token audience matches your project.
8. Optionally, check that the token subject matches your app ID.

Perform manually any step that your JWT library does not handle.

### Replay protection (beta)

Consume the token after verifying it so that it can be used only once.

1. In the Cloud console, grant the "Firebase App Check Token Verifier" role to the service account that verifies tokens. It is already granted if you initialized the Admin SDK with the Admin SDK service account credentials from the Firebase console. With the default Admin SDK configuration, grant it to the App Engine default service account (1st gen Cloud Functions) or the Default compute service account (2nd gen).
2. Pass `{ consume: true }` to `verifyToken()` and examine the result. If the token was already consumed, reject the request or take corrective action, such as requiring the caller to pass other checks.

```javascript
const appCheckClaims = await getAppCheck().verifyToken(appCheckToken, { consume: true });

if (appCheckClaims.alreadyConsumed) {
    res.status(401);
    return next('Unauthorized');
}

// If verifyToken() succeeds and alreadyConsumed is not set, okay to continue.
```

3. Update the client to acquire limited-use tokens for this endpoint (see [Web](./web-custom-resource.md)).

## Options / Props

| Name | Description |
| --- | --- |
| `getAppCheck().verifyToken(token)` | Verifies the token and returns the decoded App Check claims |
| `verifyToken(token, { consume: true })` | Also marks the token as consumed. `alreadyConsumed` is `true` when it was consumed before |

## Notes

- Source: https://firebase.google.com/docs/app-check/custom-resource-backend (retrieved 2026-12-23)
- `verifyToken()` does not reject a consumed token, and does not even check for consumption if `consume` is not set. Check `alreadyConsumed` yourself.
- The replay protection beta supports only the Node.js, Python, Go, and Java SDKs. It adds a network round trip to verification, so enable it only on particularly sensitive endpoints.
- Monitoring for replay protection on custom backends is your own responsibility; see [Monitor request metrics](./monitor-metrics.md).
- App Check does not authenticate the user. Authorize the operation separately.

## Related

- [Send tokens to a custom backend (Web)](./web-custom-resource.md)
- [Enforce App Check in Cloud Functions](./cloud-functions.md)
