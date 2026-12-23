---
source: https://firebase.google.com/docs/auth/where-to-start
---

# Where to Start with Firebase Authentication

Choose an approach from the state of your app.

## Signature / Usage

To let users use signed-in features before signing up, start with Anonymous Auth:

Snippet taken from <https://firebase.google.com/docs/auth/web/anonymous-auth>

```javascript
import { getAuth, signInAnonymously } from "firebase/auth";

const auth = getAuth();
signInAnonymously(auth)
  .then(() => {
    // Signed in..
  })
  .catch((error) => {
    const errorCode = error.code;
    const errorMessage = error.message;
    // ...
  });
```

## Options / Props

| Situation | Use |
| --- | --- |
| You already have sign-in (custom passwords, Auth0, Okta, existing Google / Facebook / Apple integrations) | [Custom authentication](./admin-create-custom-tokens.md): sign users in yourself, mint a token on your backend, authenticate from the client |
| New app and you want a ready-made UI | FirebaseUI Auth (open source; fork it to change the UX): <https://firebase.google.com/docs/auth/web/firebaseui> |
| You want full control of the sign-in UX | Authentication SDK: email and password, phone, email link, Google, Facebook, Apple, GitHub, Microsoft, Twitter, Yahoo, and more |
| Signed-in features before sign-up | [Anonymous Auth](./web-anonymous-auth.md), then link to a real account |
| A backend that accesses Firebase services | Admin SDK with service account credentials; Firebase Authentication is not needed (it grants full project access) |

## Notes

- Source: https://firebase.google.com/docs/auth/where-to-start (retrieved 2026-12-23)
- Anonymous Auth works alongside custom auth or any Firebase sign-in method.

## Related

- [Overview](./overview.md)
- [Email link sign-in](./web-email-link-auth.md)
