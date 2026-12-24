---
source: https://firebase.google.com/docs/auth/admin/verify-id-tokens
---

# Verify ID Tokens (Admin SDK)

Identify the signed-in user on your own backend: send the client's ID token over HTTPS and verify its integrity and authenticity before using the `uid`.

## Signature / Usage

### Get the ID token on the client

Adapted (not in the official docs): replaced the namespaced `firebase.auth().currentUser` with the modular `getAuth().currentUser`, and added a check for `null`.

```javascript
import { getAuth } from "firebase/auth";

const user = getAuth().currentUser;
if (user) {
  user.getIdToken(/* forceRefresh */ true).then(function(idToken) {
    // Send token to your backend via HTTPS
    // ...
  }).catch(function(error) {
    // Handle error
  });
}
```

### Verify on the server

`getAuth` here is the Admin SDK function from `firebase-admin/auth`, not the one from `firebase/auth` above.

Adapted (not in the official docs): the import is added. Call `initializeApp()` from `firebase-admin/app` once before this code runs.

```javascript
import { getAuth } from "firebase-admin/auth";

// idToken comes from the client app
getAuth()
  .verifyIdToken(idToken)
  .then((decodedToken) => {
    const uid = decodedToken.uid;
    // ...
  })
  .catch((error) => {
    // Handle error
  });
```

## Options / Props

| Claim | Constraint |
| --- | --- |
| `alg` (header) | `RS256` |
| `kid` (header) | One of the listed public keys |
| `exp` | In the future |
| `iat` | In the past |
| `aud` | Your Firebase project ID |
| `iss` | `https://securetoken.google.com/<projectId>` |
| `sub` | Non-empty; the user's `uid` |
| `auth_time` | In the past |

## Notes

- Source: https://firebase.google.com/docs/auth/admin/verify-id-tokens (retrieved 2026-12-23)
- The table lists the checks for third-party libraries. To verify with a third-party JWT library (languages without an Admin SDK), check the header and payload, then the signature against the public keys at `https://www.googleapis.com/robot/v1/metadata/x509/securetoken@system.gserviceaccount.com`, refreshing them according to the `max-age` of the `Cache-Control` response header.
- `verifyIdToken()` does not check revocation; see [Manage sessions](./admin-manage-sessions.md).
- It verifies ID tokens from client SDKs, not custom tokens created by the Admin SDK.
- Verification needs a project ID: the `projectId` app option, the service account `project_id`, or the `GOOGLE_CLOUD_PROJECT` environment variable. Initialize the Admin SDK with a service account.
- Security Rules for Realtime Database and Cloud Storage can cover many cases without verifying tokens yourself.
- Adapted: the official Web tab uses the namespaced `firebase.auth()` API; `firebase` 13.5.1 provides it only through the compat packages, so the modular function is used.
- `currentUser` is `null` until the sign-in completes, and also while the Auth object is initializing, so the client example sends nothing in those cases. To wait for the user, use an `onAuthStateChanged` observer; see [Manage users](./web-manage-users.md).

## Related

- [Manage sessions](./admin-manage-sessions.md)
- [Session cookies](./admin-manage-cookies.md)
- [Errors](./admin-errors.md)
