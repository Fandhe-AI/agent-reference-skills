---
source: https://firebase.google.com/docs/auth/web/twitter-login
---

# Twitter Login (Web)

Authenticate users with their Twitter accounts, either with the Firebase JavaScript SDK sign-in flow or by passing a Twitter OAuth access token and secret to Firebase.

## Signature / Usage

Register a developer application, enable the **Twitter** provider in the Firebase console with its **API key** and **API secret**, and set `PROJECT_ID.firebaseapp.com/__/auth/handler` as the application's **Authorization callback URL**. Never ship the API secret in client code.

```javascript
import { TwitterAuthProvider } from "firebase/auth";

const provider = new TwitterAuthProvider();
```

```javascript
provider.setCustomParameters({
  'lang': 'es'
});
```

Sign in with a pop-up window:

Adapted (not in the official docs): read `error.customData?.email`, so that an error without `customData` does not throw inside the handler.

```javascript
import { getAuth, signInWithPopup, TwitterAuthProvider } from "firebase/auth";

const auth = getAuth();
signInWithPopup(auth, provider)
  .then((result) => {
    // This gives you a the Twitter OAuth 1.0 Access Token and Secret.
    // You can use these server side with your app's credentials to access the Twitter API.
    const credential = TwitterAuthProvider.credentialFromResult(result);
    const token = credential.accessToken;
    const secret = credential.secret;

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
    const credential = TwitterAuthProvider.credentialFromError(error);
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
import { getAuth, getRedirectResult, TwitterAuthProvider } from "firebase/auth";

const auth = getAuth();
getRedirectResult(auth)
  .then((result) => {
    if (result === null) return;

    // This gives you a the Twitter OAuth 1.0 Access Token and Secret.
    // You can use these server side with your app's credentials to access the Twitter API.
    const credential = TwitterAuthProvider.credentialFromResult(result);
    const token = credential.accessToken;
    const secret = credential.secret;
    // ...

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
    const credential = TwitterAuthProvider.credentialFromError(error);
    // ...
  });
```

### account-exists-with-different-credential

With **One account per email address** enabled, the error carries the pending Twitter OAuth token and secret. Handle it as in [Google Sign-In](./web-google-signin.md), with this provider's class: sign the user in with the existing provider, then call `linkWithCredential`. In redirect mode, cache the pending credential between page redirects.

### Handle the sign-in flow manually

After the Twitter OAuth flow returns an access token and secret, exchange them for a Firebase credential.

```javascript
var credential = firebase.auth.TwitterAuthProvider.credential(token, secret);
```

Adapted (not in the official docs): use `TwitterAuthProvider` where the official snippet uses `FacebookAuthProvider`, and read `error.customData?.email`.

```javascript
import { getAuth, signInWithCredential, TwitterAuthProvider } from "firebase/auth";

// Sign in with the credential from the Twitter user.
const auth = getAuth();
signInWithCredential(auth, credential)
  .then((result) => {
    // Signed in
    const credential = TwitterAuthProvider.credentialFromResult(result);
  })
  .catch((error) => {
    // Handle Errors here.
    const errorCode = error.code;
    const errorMessage = error.message;
    // The email of the user's account used.
    const email = error.customData?.email;
    // The AuthCredential type that was used.
    const credential = TwitterAuthProvider.credentialFromError(error);
    // ...
  });
```

## Options / Props

| Method | Description |
| --- | --- |
| `setCustomParameters(params)` | Send additional OAuth parameters, such as `lang`. Reserved required OAuth parameters are ignored |
| `TwitterAuthProvider.credentialFromResult(result)` | Get the OAuth 1.0 access token and secret (`credential.secret`) |
| `TwitterAuthProvider.credential(token, secret)` | Build a Firebase credential from the token and secret |

## Notes

- Source: https://firebase.google.com/docs/auth/web/twitter-login (retrieved 2026-12-23)
- The official page gives the manual-flow credential only with the namespaced API (`firebase/compat/auth`). In the modular API the class is `TwitterAuthProvider` from `firebase/auth`.
- The access token secret is sensitive; use it only server side with your app's credentials, and do not log it.
- `userSelectedProvider` and `retrievePendingCred()` are placeholders you implement.
- Custom redirect domains work as described in [Google Sign-In](./web-google-signin.md); for Chrome extensions use [offscreen documents](./web-chrome-extension.md#use-offscreen-documents).
- Adapted: the official manual-flow example on this Twitter page imports and calls `FacebookAuthProvider`, which returns no credential for a Twitter sign-in.
- Adapted: `getRedirectResult` resolves to `null` when no redirect sign-in took place (<https://firebase.google.com/docs/reference/js/auth#getredirectresult_c35dc1f>), so the official redirect-result example throws on an ordinary page load.
- Adapted: the `catch` handlers read `error.customData?.email` instead of `error.customData.email`, so that an error without `customData` (for example one thrown by your own code in `then`) does not raise a `TypeError` inside the handler.

## Related

- [Facebook Login](./web-facebook-login.md)
- [Account linking](./web-account-linking.md)
