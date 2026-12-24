---
source: https://firebase.google.com/docs/auth/web/google-signin
---

# Google sign-in and ID token verification

Sign a user in with Google on the web, send the ID token to your backend, and verify it with the Admin SDK.

## Create the provider

Snippet taken from <https://firebase.google.com/docs/auth/web/google-signin>

```javascript
import { GoogleAuthProvider } from "firebase/auth";

const provider = new GoogleAuthProvider();
```

## Sign in with a pop-up

Snippet taken from <https://firebase.google.com/docs/auth/web/google-signin>

Adapted (not in the official docs): read `error.customData?.email`, so that an error without `customData` does not throw inside the handler, and pass the signed-in user to `sendIdToken`, which is defined in the next section.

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
    sendIdToken(user);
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

Snippet taken from <https://firebase.google.com/docs/auth/admin/verify-id-tokens>

Adapted (not in the official docs): the official example reads `firebase.auth().currentUser`. This function takes the user from the completed sign-in instead.

```javascript
function sendIdToken(user) {
  return user.getIdToken(/* forceRefresh */ true).then(function(idToken) {
    // Send token to your backend via HTTPS
    // ...
  }).catch(function(error) {
    // Handle error
  });
}
```

## Verify the token on the server

`getAuth` here is the Admin SDK function from `firebase-admin/auth`, not the one from `firebase/auth` above. Keep this code on the server.

Snippet taken from <https://firebase.google.com/docs/auth/admin/verify-id-tokens>

Adapted (not in the official docs): the imports and the `initializeApp()` call are added.

```javascript
import { initializeApp } from "firebase-admin/app";
import { getAuth } from "firebase-admin/auth";

// Call this once, when the server starts.
initializeApp();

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
- Adapted: `currentUser` is `null` until the sign-in completes, or until the Auth object has finished initializing after a page load. Outside the sign-in handler, get the user from an `onAuthStateChanged` observer; see [Manage users](../references/auth/web-manage-users.md).
- Enable Google as a sign-in provider first.
- Send the ID token over HTTPS, and use only the `uid` from the verified token on the server.
- `verifyIdToken` checks the signature and the claims, not revocation; see [Manage sessions](../references/auth/admin-manage-sessions.md).

## Related

- [Google Sign-In](../references/auth/web-google-signin.md)
- [Verify ID tokens](../references/auth/admin-verify-id-tokens.md)
- [Redirect best practices](../references/auth/web-redirect-best-practices.md)
