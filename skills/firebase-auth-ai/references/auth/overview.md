---
source: https://firebase.google.com/docs/auth
---

# Firebase Authentication

Backend services, SDKs, and UI libraries to authenticate users with passwords, phone numbers, and federated providers such as Google, Facebook, and Twitter. It uses OAuth 2.0 and OpenID Connect and integrates with other Firebase services and your own backend.

## Signature / Usage

To sign a user in, get credentials (email and password, or a provider's OAuth token) and pass them to the SDK; the backend verifies them and returns a response. For example, a Google popup:

Snippet taken from <https://firebase.google.com/docs/auth/web/google-signin>

Adapted (not in the official docs): read `error.customData?.email`, so that an error without `customData` does not throw inside the handler.

```javascript
import { getAuth, signInWithPopup, GoogleAuthProvider } from "firebase/auth";

const auth = getAuth();
signInWithPopup(auth, provider)
  .then((result) => {
    // This gives you a Google Access Token. You can use it to access the Google API.
    const credential = GoogleAuthProvider.credentialFromResult(result);
    const token = credential.accessToken;
    // The signed-in user info.
    const user = result.user;
    // IdP data available using getAdditionalUserInfo(result)
    // ...
  }).catch((error) => {
    // Handle Errors here.
    const errorCode = error.code;
    const errorMessage = error.message;
    // The email of the user's account used.
    const email = error.customData?.email;
    // The AuthCredential type that was used.
    const credential = GoogleAuthProvider.credentialFromError(error);
    // ...
  });
```

Two ways to implement: **FirebaseUI** (drop-in UI, recommended for a complete sign-in system; handles account recovery and linking) or the **Authentication SDK** (build your own flows). Sign-in methods: email and password, federated providers, phone (SMS), custom auth systems, and anonymous accounts.

## Options / Props

Firebase Authentication with Identity Platform is an optional upgrade with no migration. It adds:

| Feature | Description |
| --- | --- |
| Multi-factor authentication | Second factor for Apple, Android, and web apps |
| Blocking functions | Custom code that modifies registration and sign-in |
| SAML and OpenID Connect | Providers Firebase does not natively support (SAML web only) |
| User activity and audit logging | Admin audit logs automatically; user activity logging optional |
| Multi-tenancy | Isolated silos of users and configuration in one project |
| Enterprise support and SLA | Uptime commitments |
| Anonymous user clean-up | Optional deletion of anonymous accounts older than 30 days |

Limits after upgrading:

| Plan | Providers | Limit / price |
| --- | --- | --- |
| Spark | Email, social, anonymous, custom | 3,000 daily active users |
| Spark | SAML, OpenID Connect | 2 daily active users |
| Blaze | Email, social, anonymous, custom | 0 to 49,999 monthly active users free, then 0.0025 to 0.0055 USD each |
| Blaze | SAML, OpenID Connect | 0 to 49 free, then 0.015 USD each |

## Notes

- Source: https://firebase.google.com/docs/auth (retrieved 2026-12-23)
- By default authenticated users can read and write Realtime Database and Cloud Storage; restrict them with Security Rules.
- Check pricing before upgrading (values as of the retrieval date).
- Adapted: the `catch` handlers read `error.customData?.email` instead of `error.customData.email`, so that an error without `customData` (for example one thrown by your own code in `then`) does not raise a `TypeError` inside the handler.

## Related

- [Where to start](./where-to-start.md)
- [Admin Authentication API](./admin.md)
