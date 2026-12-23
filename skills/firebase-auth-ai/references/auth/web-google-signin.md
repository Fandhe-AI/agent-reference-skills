---
source: https://firebase.google.com/docs/auth/web/google-signin
---

# Google Sign-In (Web)

Authenticate users with their Google Accounts, either with the Firebase JavaScript SDK sign-in flow or by passing a Google ID token obtained elsewhere to Firebase.

## Signature / Usage

Enable Google in the Firebase console (**Security > Authentication > Sign-in method**), or run `firebase init auth` followed by `firebase deploy --only auth`.

Create the provider, then optionally add scopes, set the language, and add custom OAuth parameters.

```javascript
import { GoogleAuthProvider } from "firebase/auth";

const provider = new GoogleAuthProvider();
```

```javascript
provider.addScope('https://www.googleapis.com/auth/contacts.readonly');
```

```javascript
import { getAuth } from "firebase/auth";

const auth = getAuth();
auth.languageCode = 'it';
// To apply the default browser preference instead of explicitly setting it.
// auth.useDeviceLanguage();
```

```javascript
provider.setCustomParameters({
  'login_hint': 'user@example.com'
});
```

Sign in with a pop-up window:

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

Or redirect to the sign-in page (preferred on mobile devices). Follow [the redirect best practices](./web-redirect-best-practices.md).

```javascript
import { getAuth, signInWithRedirect } from "firebase/auth";

const auth = getAuth();
signInWithRedirect(auth, provider);
```

Read the redirect result when the page loads:

Adapted (not in the official docs): return early when there is no redirect result, and read `error.customData` only if it exists.

```javascript
import { getAuth, getRedirectResult, GoogleAuthProvider } from "firebase/auth";

const auth = getAuth();
getRedirectResult(auth)
  .then((result) => {
    if (result === null) return;

    // This gives you a Google Access Token. You can use it to access Google APIs.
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

### account-exists-with-different-credential

With **One account per email address** enabled, signing in to a provider with an email that already belongs to another provider's user throws `auth/account-exists-with-different-credential`. Sign the user in with the existing provider, then link the pending credential.

```javascript
import {
  getAuth,
  linkWithCredential,
  signInWithPopup,
  GoogleAuthProvider,
} from "firebase/auth";

try {
  // Step 1: User tries to sign in using Google.
  let result = await signInWithPopup(getAuth(), new GoogleAuthProvider());
} catch (error) {
  // Step 2: User's email already exists.
  if (error.code === "auth/account-exists-with-different-credential") {
    // The pending Google credential.
    let pendingCred = GoogleAuthProvider.credentialFromError(error);

    // Step 3: Save the pending credential in temporary storage,

    // Step 4: Let the user know that they already have an account
    // but with a different provider, and let them choose another
    // sign-in method.
  }
}

// ...

try {
  // Step 5: Sign the user in using their chosen method.
  let result = await signInWithPopup(getAuth(), userSelectedProvider);

  // Step 6: Link to the Google credential.
  // TODO: implement `retrievePendingCred` for your app.
  let pendingCred = retrievePendingCred();

  if (pendingCred !== null) {
    // As you have access to the pending credential, you can directly call the
    // link method.
    let user = await linkWithCredential(result.user, pendingCred);
  }

  // Step 7: Continue to app.
} catch (error) {
  // ...
}
```

In redirect mode the pending credential has to be cached between page redirects (for example, in session storage).

A user signing in with Google never causes this error when the account is hosted at Google, because Google is authoritative for the email addresses of its hosted domains.

### Handle the sign-in flow manually

Integrate the [Sign In With Google](https://developers.google.com/identity/gsi/web/guides/display-button#javascript) library with the Google client ID of your Firebase project, then exchange the ID token for a Firebase credential.

Adapted (not in the official docs): read `error.customData?.email`, so that an error without `customData` does not throw inside the handler.

```javascript
function handleCredentialResponse(response) {
  // Build Firebase credential with the Google ID token.
  const idToken = response.credential;
  const credential = GoogleAuthProvider.credential(idToken);

  // Sign in with credential from the Google user.
  signInWithCredential(auth, credential).catch((error) => {
    // Handle Errors here.
    const errorCode = error.code;
    const errorMessage = error.message;
    // The email of the user's account used.
    const email = error.customData?.email;
    // The credential that was used.
    const credential = GoogleAuthProvider.credentialFromError(error);
    // ...
  });
}
```

### Node.js

Node.js and other non-browser environments must handle the sign-in flow manually. Send the Google ID token to the Node.js app and sign in with it.

Adapted (not in the official docs): read `error.customData?.email`, so that an error without `customData` does not throw inside the handler.

```javascript
import { getAuth, signInWithCredential, GoogleAuthProvider } from "firebase/auth";

// Build Firebase credential with the Google ID token.
const credential = GoogleAuthProvider.credential(id_token);

// Sign in with credential from the Google user.
const auth = getAuth();
signInWithCredential(auth, credential).catch((error) => {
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

### Custom redirect domain

By default users see `PROJECT_ID.firebaseapp.com` during the OAuth redirect. To show your own domain: set up a custom domain with Firebase Hosting, add it to the authorized domains, allow `https://auth.custom.domain.com/__/auth/handler` as a redirect URL in the Google developer console, and set `authDomain: 'auth.custom.domain.com'` in the Firebase config.

## Options / Props

| Method | Description |
| --- | --- |
| `addScope(scope)` | Request an additional OAuth 2.0 scope |
| `setCustomParameters(params)` | Send additional OAuth parameters such as `login_hint`. Reserved required OAuth parameters are ignored |
| `auth.languageCode` / `auth.useDeviceLanguage()` | Localize the provider's OAuth flow |
| `GoogleAuthProvider.credentialFromResult(result)` | Get the Google access token from a sign-in result |
| `GoogleAuthProvider.credential(idToken)` | Build a Firebase credential from a Google ID token |

## Notes

- Source: https://firebase.google.com/docs/auth/web/google-signin (retrieved 2026-12-23)
- The official example of the manual flow declares `credential` again inside the `catch` handler to read the failed credential.
- Adapted: `getRedirectResult` resolves to `null` when no redirect sign-in took place (<https://firebase.google.com/docs/reference/js/auth#getredirectresult_c35dc1f>), so the official redirect-result example throws on an ordinary page load.
- For Chrome extensions, use offscreen documents: <https://firebase.google.com/docs/auth/web/chrome-extension#use_offscreen_documents>
- To sign out, call `signOut(auth)`.
- Adapted: the `catch` handlers read `error.customData?.email` instead of `error.customData.email`, so that an error without `customData` (for example one thrown by your own code in `then`) does not raise a `TypeError` inside the handler.

## Related

- [GitHub](./web-github-auth.md)
- [Yahoo](./web-yahoo-oauth.md)
- [Redirect best practices](./web-redirect-best-practices.md)
