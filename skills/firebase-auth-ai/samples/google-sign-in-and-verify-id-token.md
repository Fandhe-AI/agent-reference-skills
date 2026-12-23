---
source: https://firebase.google.com/docs/auth/web/google-signin
---

# Google sign-in and ID token verification

Sign a user in with Google on the web, send the ID token to your backend, and verify it with the Admin SDK.

## Create the provider

```javascript
import { GoogleAuthProvider } from "firebase/auth";

const provider = new GoogleAuthProvider();
```

## Sign in with a pop-up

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

## Get the ID token on the client

Adapted (not in the official docs): replaced the namespaced `firebase.auth().currentUser` with the modular `getAuth().currentUser`.

```javascript
import { getAuth } from "firebase/auth";

getAuth().currentUser.getIdToken(/* forceRefresh */ true).then(function(idToken) {
  // Send token to your backend via HTTPS
  // ...
}).catch(function(error) {
  // Handle error
});
```

## Verify the token on the server

```javascript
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

## Notes

- Source: https://firebase.google.com/docs/auth/web/google-signin (retrieved 2026-12-23; sign-in)
- Source: https://firebase.google.com/docs/auth/admin/verify-id-tokens (retrieved 2026-12-23; ID token)
- Enable Google as a sign-in provider first.
- Send the ID token over HTTPS, and use only the `uid` from the verified token on the server.
- `verifyIdToken` checks the signature and the claims, not revocation; see [Manage sessions](../references/auth/admin-manage-sessions.md).

## Related

- [Google Sign-In](../references/auth/web-google-signin.md)
- [Verify ID tokens](../references/auth/admin-verify-id-tokens.md)
- [Redirect best practices](../references/auth/web-redirect-best-practices.md)
