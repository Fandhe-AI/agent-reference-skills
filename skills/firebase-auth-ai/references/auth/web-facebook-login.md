---
source: https://firebase.google.com/docs/auth/web/facebook-login
---

# Facebook Login (Web)

Authenticate users with their Facebook accounts, either with the Firebase JavaScript SDK sign-in flow or by passing a Facebook access token to Firebase.

## Signature / Usage

Get an **App ID** and **App Secret** on [Facebook for Developers](https://developers.facebook.com/), enable the **Facebook** provider in the Firebase console with them, and list `PROJECT_ID.firebaseapp.com/__/auth/handler` among the app's **OAuth redirect URIs**. Never ship the app secret in client code.

```javascript
import { FacebookAuthProvider } from "firebase/auth";

const provider = new FacebookAuthProvider();
```

```javascript
provider.addScope('user_birthday');
```

```javascript
provider.setCustomParameters({
  'display': 'popup'
});
```

Sign in with a pop-up window:

Adapted (not in the official docs): read `error.customData?.email`, so that an error without `customData` does not throw inside the handler.

```javascript
import { getAuth, signInWithPopup, FacebookAuthProvider } from "firebase/auth";

const auth = getAuth();
signInWithPopup(auth, provider)
  .then((result) => {
    // The signed-in user info.
    const user = result.user;

    // This gives you a Facebook Access Token. You can use it to access the Facebook API.
    const credential = FacebookAuthProvider.credentialFromResult(result);
    const accessToken = credential.accessToken;

    // IdP data available using getAdditionalUserInfo(result)
    // ...
  })
  .catch((error) => {
    // Handle Errors here.
    const errorCode = error.code;
    const errorMessage = error.message;
    // The email of the user's account used.
    const email = error.customData?.email;
    // The AuthCredential type that was used.
    const credential = FacebookAuthProvider.credentialFromError(error);

    // ...
  });
```

Or redirect (see [the redirect best practices](./web-redirect-best-practices.md)):

```javascript
import { getAuth, signInWithRedirect } from "firebase/auth";

const auth = getAuth();
signInWithRedirect(auth, provider);
```

Adapted (not in the official docs): return early when there is no redirect result, and read `error.customData` only if it exists.

```javascript
import { getAuth, getRedirectResult, FacebookAuthProvider } from "firebase/auth";

const auth = getAuth();
getRedirectResult(auth)
  .then((result) => {
    if (result === null) return;

    // This gives you a Facebook Access Token. You can use it to access the Facebook API.
    const credential = FacebookAuthProvider.credentialFromResult(result);
    const token = credential.accessToken;

    const user = result.user;
    // IdP data available using getAdditionalUserInfo(result)
    // ...
  }).catch((error) => {
    // Handle Errors here.
    const errorCode = error.code;
    const errorMessage = error.message;
    // The email of the user's account used.
    const email = error.customData?.email;
    // AuthCredential type that was used.
    const credential = FacebookAuthProvider.credentialFromError(error);
    // ...
  });
```

### account-exists-with-different-credential

With **One account per email address** enabled, the error carries the pending Facebook access token. Handle it as in [Google Sign-In](./web-google-signin.md), with this provider's class: sign the user in with the existing provider, then call `linkWithCredential`. In redirect mode, cache the pending credential between page redirects.

### Handle the sign-in flow manually

Integrate the Facebook Login JavaScript SDK, then exchange the Facebook access token for a Firebase credential in the auth state callback.

```html
<script src="//connect.facebook.net/en_US/sdk.js"></script>
<script>
  FB.init({
    /**********************************************************************
     * TODO(Developer): Change the value below with your Facebook app ID. *
     **********************************************************************/
    appId: '<YOUR_FACEBOOK_APP_ID>',
    status: true,
    xfbml: true,
    version: 'v2.6',
  });
</script>
```

```javascript
FB.Event.subscribe('auth.authResponseChange', checkLoginState);
```

```html
<fb:login-button
  data-auto-logout-link="true"
  scope="public_profile,email"
  size="large"
></fb:login-button>
```

Adapted (not in the official docs): read `error.customData?.email`, so that an error without `customData` does not throw inside the handler.

```javascript
import { getAuth, onAuthStateChanged, signInWithCredential, signOut, FacebookAuthProvider } from "firebase/auth";
const auth = getAuth();

function checkLoginState(response) {
  if (response.authResponse) {
    // User is signed-in Facebook.
    const unsubscribe = onAuthStateChanged(auth, (firebaseUser) => {
      unsubscribe();
      // Check if we are already signed-in Firebase with the correct user.
      if (!isUserEqual(response.authResponse, firebaseUser)) {
        // Build Firebase credential with the Facebook auth token.
        const credential = FacebookAuthProvider.credential(
            response.authResponse.accessToken);

        // Sign in with the credential from the Facebook user.
        signInWithCredential(auth, credential)
          .catch((error) => {
            // Handle Errors here.
            const errorCode = error.code;
            const errorMessage = error.message;
            // The email of the user's account used.
            const email = error.customData?.email;
            // The AuthCredential type that was used.
            const credential = FacebookAuthProvider.credentialFromError(error);
            // ...
          });
      } else {
        // User is already signed-in Firebase with the correct user.
      }
    });
  } else {
    // User is signed-out of Facebook.
    signOut(auth);
  }
}
```

Check whether the Facebook user is already signed in to Firebase to avoid needless re-authentication:

```javascript
import { FacebookAuthProvider } from "firebase/auth";

function isUserEqual(facebookAuthResponse, firebaseUser) {
  if (firebaseUser) {
    const providerData = firebaseUser.providerData;
    for (let i = 0; i < providerData.length; i++) {
      if (providerData[i].providerId === FacebookAuthProvider.PROVIDER_ID &&
          providerData[i].uid === facebookAuthResponse.userID) {
        // We don't need to re-auth the Firebase connection.
        return true;
      }
    }
  }
  return false;
}
```

### Node.js

Node.js and other non-browser environments must handle the flow manually: get the access token in a browser and send it to the app.

Adapted (not in the official docs): read `error.customData?.email`, so that an error without `customData` does not throw inside the handler.

```javascript
import { getAuth, signInWithCredential, FacebookAuthProvider } from "firebase/auth";

// Sign in with the credential from the Facebook user.
const auth = getAuth();
signInWithCredential(auth, credential)
  .then((result) => {
    // Signed in
    const credential = FacebookAuthProvider.credentialFromResult(result);
  })
  .catch((error) => {
    // Handle Errors here.
    const errorCode = error.code;
    const errorMessage = error.message;
    // The email of the user's account used.
    const email = error.customData?.email;
    // The AuthCredential type that was used.
    const credential = FacebookAuthProvider.credentialFromError(error);
    // ...
  });
```

## Options / Props

| Method | Description |
| --- | --- |
| `addScope(scope)` | Request an additional OAuth 2.0 scope, such as `user_birthday` |
| `setCustomParameters(params)` | Send additional OAuth parameters, such as `display`. Reserved required OAuth parameters are ignored |
| `FacebookAuthProvider.credentialFromResult(result)` | Get the Facebook access token from a sign-in result |
| `FacebookAuthProvider.credential(accessToken)` | Build a Firebase credential from a Facebook access token |

## Notes

- Source: https://firebase.google.com/docs/auth/web/facebook-login (retrieved 2026-12-23)
- Facebook enforces HTTPS. With an `http://localhost` origin, development mode must be on for the Facebook app, and only Facebook test accounts can sign in.
- `auth.languageCode` or `auth.useDeviceLanguage()` localizes the provider's OAuth flow.
- `userSelectedProvider` and `retrievePendingCred()` are placeholders you implement. `<YOUR_FACEBOOK_APP_ID>` is your app ID; use a current Graph API version instead of the one in the example.
- To show your own domain during the redirect, configure a custom domain as described in [Google Sign-In](./web-google-signin.md), with the callback URL registered in the Facebook developer console.
- For Chrome extensions, use [offscreen documents](./web-chrome-extension.md#use-offscreen-documents).
- To sign out, call `signOut(auth)`.
- Adapted: `getRedirectResult` resolves to `null` when no redirect sign-in took place (<https://firebase.google.com/docs/reference/js/auth#getredirectresult_c35dc1f>), so the official redirect-result example throws on an ordinary page load.
- Adapted: the `catch` handlers read `error.customData?.email` instead of `error.customData.email`, so that an error without `customData` (for example one thrown by your own code in `then`) does not raise a `TypeError` inside the handler.

## Related

- [Google Sign-In](./web-google-signin.md)
- [Account linking](./web-account-linking.md)
