---
source: https://firebase.google.com/docs/auth/web/custom-auth
---

# Custom Authentication (Web)

Integrate Firebase Authentication with your own authentication system: your server produces a signed custom token after a successful sign-in, and the app signs in to Firebase with it.

## Signature / Usage

Download the service account key for your server (**Settings > Service accounts > Generate New Private Key**). The app sends the user's credentials to your authentication server, which checks them and returns a [custom token](./admin-create-custom-tokens.md). Then call `signInWithCustomToken`:

```javascript
import { getAuth, signInWithCustomToken } from "firebase/auth";

const auth = getAuth();
signInWithCustomToken(auth, token)
  .then((userCredential) => {
    // Signed in
    const user = userCredential.user;
    // ...
  })
  .catch((error) => {
    const errorCode = error.code;
    const errorMessage = error.message;
    // ...
  });
```

Sign out with `signOut`:

```javascript
import { getAuth, signOut } from "firebase/auth";

const auth = getAuth();
signOut(auth).then(() => {
  // Sign-out successful.
}).catch((error) => {
  // An error happened.
});
```

## Options / Props

| Function | Description |
| --- | --- |
| `signInWithCustomToken(auth, token)` | Sign in with a custom token minted by your server |
| `signOut(auth)` | Sign the user out |

## Notes

- Source: https://firebase.google.com/docs/auth/web/custom-auth (retrieved 2026-12-23)
- The downloaded service account key is a secret. Keep it only on the authentication server: never ship it in client code or commit it to a repository.
- Verify the user's credentials on the server before minting a token; whoever holds a custom token can sign in as that `uid`.

## Related

- [Create custom tokens (Admin SDK)](./admin-create-custom-tokens.md)
- [Manage users](./web-manage-users.md)
