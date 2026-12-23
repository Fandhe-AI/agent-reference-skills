---
source: https://firebase.google.com/docs/auth/web/github-auth
---

# GitHub Authentication (Web)

Authenticate users with their GitHub accounts, either with the Firebase SDK sign-in flow or by running the GitHub OAuth 2.0 flow yourself and passing the access token to Firebase.

## Signature / Usage

Enable the **GitHub** provider in the Firebase console, add the OAuth **Client ID** and **Client Secret** of a GitHub developer application, and set the Firebase OAuth redirect URI (`PROJECT_ID.firebaseapp.com/__/auth/handler`) as the application's **Authorization callback URL**. Never ship the client secret in client code.

```javascript
import { GithubAuthProvider } from "firebase/auth";

const provider = new GithubAuthProvider();
```

```javascript
provider.addScope('repo');
```

```javascript
provider.setCustomParameters({
  'allow_signup': 'false'
});
```

Sign in with a pop-up window:

Adapted (not in the official docs): read `error.customData?.email`, so that an error without `customData` does not throw inside the handler.

```javascript
import { getAuth, signInWithPopup, GithubAuthProvider } from "firebase/auth";

const auth = getAuth();
signInWithPopup(auth, provider)
  .then((result) => {
    // This gives you a GitHub Access Token. You can use it to access the GitHub API.
    const credential = GithubAuthProvider.credentialFromResult(result);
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
    const credential = GithubAuthProvider.credentialFromError(error);
    // ...
  });
```

Or redirect (see [the redirect best practices](./web-redirect-best-practices.md)):

```javascript
import { getAuth, signInWithRedirect } from "firebase/auth";

const auth = getAuth();
signInWithRedirect(auth, provider);
```

Then call `getRedirectResult` on page load and read the token with `GithubAuthProvider.credentialFromResult(result)`, as in [Google Sign-In](./web-google-signin.md).

### Handle the sign-in flow manually

After the GitHub OAuth 2.0 flow returns an access token, exchange it for a Firebase credential.

```javascript
import { GithubAuthProvider } from "firebase/auth";

const credential = GithubAuthProvider.credential(token);
```

Adapted (not in the official docs): read `error.customData?.email`, so that an error without `customData` does not throw inside the handler.

```javascript
import { getAuth, signInWithCredential } from "firebase/auth";

// Sign in with the credential from the user.
const auth = getAuth();
signInWithCredential(auth, credential)
  .then((result) => {
    // Signed in
    // ...
  })
  .catch((error) => {
    // Handle Errors here.
    const errorCode = error.code;
    const errorMessage = error.message;
    // The email of the user's account used.
    const email = error.customData?.email;
    // ...
  });
```

### account-exists-with-different-credential

The pending credential is the GitHub access token. Sign the user in with the existing provider and link it, as shown in [Google Sign-In](./web-google-signin.md).

## Options / Props

| Method | Description |
| --- | --- |
| `addScope(scope)` | Request an additional scope, for example `repo` |
| `setCustomParameters(params)` | Send additional OAuth parameters, for example `allow_signup`. Reserved required OAuth parameters are ignored |
| `GithubAuthProvider.credentialFromResult(result)` | Get the GitHub access token from a sign-in result |
| `GithubAuthProvider.credential(token)` | Build a Firebase credential from a GitHub access token |

## Notes

- Source: https://firebase.google.com/docs/auth/web/github-auth (retrieved 2026-12-23)
- The SDK exports the class as `GithubAuthProvider` (lowercase `h`), although the official account-linking example writes `GitHubAuthProvider`.
- A custom redirect domain is configured as described in [Google Sign-In](./web-google-signin.md), with the callback URL registered in the GitHub developer console.
- For Chrome extensions, use offscreen documents: <https://firebase.google.com/docs/auth/web/chrome-extension#use_offscreen_documents>
- Adapted: the `catch` handlers read `error.customData?.email` instead of `error.customData.email`, so that an error without `customData` (for example one thrown by your own code in `then`) does not raise a `TypeError` inside the handler.

## Related

- [Google](./web-google-signin.md)
- [Yahoo](./web-yahoo-oauth.md)
