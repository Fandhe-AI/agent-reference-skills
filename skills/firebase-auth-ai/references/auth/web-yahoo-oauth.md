---
source: https://firebase.google.com/docs/auth/web/yahoo-oauth
---

# Yahoo OAuth (Web)

Sign in users with Yahoo accounts through the generic OAuth provider of the Firebase SDK, which runs the whole OAuth flow.

## Signature / Usage

Enable the **Yahoo** provider in the Firebase console with the client ID and secret of a Yahoo OAuth client. Select the `profile` and `email` OpenID Connect API permissions, and register the `*.firebaseapp.com` domain of the project as the redirect domain.

```javascript
import { OAuthProvider } from "firebase/auth";

const provider = new OAuthProvider('yahoo.com');
```

```javascript
provider.setCustomParameters({
  // Prompt user to re-authenticate to Yahoo.
  prompt: 'login',
  // Localize to French.
  language: 'fr'
});
```

```javascript
// Request access to Yahoo Mail API.
provider.addScope('mail-r');
// Request read/write access to user contacts.
// This must be preconfigured in the app's API permissions.
provider.addScope('sdct-w');
```

Sign in with a pop-up window:

Adapted (not in the official docs): read the IdP profile with `getAdditionalUserInfo(result)`; the modular `UserCredential` has no `additionalUserInfo`.

```javascript
import { getAuth, signInWithPopup, OAuthProvider, getAdditionalUserInfo } from "firebase/auth";

const auth = getAuth();
signInWithPopup(auth, provider)
  .then((result) => {
    // IdP data available in getAdditionalUserInfo(result)?.profile
    // ...

    // Yahoo OAuth access token and ID token can be retrieved by calling:
    const credential = OAuthProvider.credentialFromResult(result);
    const accessToken = credential.accessToken;
    const idToken = credential.idToken;
  })
  .catch((error) => {
    // Handle error.
  });
```

Or redirect (see [the redirect best practices](./web-redirect-best-practices.md)); read the result with `getRedirectResult` after the user returns.

```javascript
import { getAuth, signInWithRedirect } from "firebase/auth";

const auth = getAuth();
signInWithRedirect(auth, provider);
```

Call the Yahoo API with the OAuth access token. `YAHOO_USER_UID` is available from `auth.currentUser.providerData[0].uid`.

Adapted (not in the official docs): quoted the URL so the shell does not expand `?`.

```bash
curl -i -H "Authorization: Bearer ACCESS_TOKEN" "https://social.yahooapis.com/v1/user/YAHOO_USER_UID/profile?format=json"
```

Link a Yahoo provider to an existing user:

Adapted (not in the official docs): read the IdP profile with `getAdditionalUserInfo(result)`; the modular `UserCredential` has no `additionalUserInfo`.

```javascript
import { getAuth, linkWithPopup, OAuthProvider, getAdditionalUserInfo } from "firebase/auth";

const provider = new OAuthProvider('yahoo.com');
const auth = getAuth();
linkWithPopup(auth.currentUser, provider)
    .then((result) => {
      // Yahoo credential is linked to the current user.
      // IdP data available in getAdditionalUserInfo(result)?.profile.

      // Get the OAuth access token and ID Token
      const credential = OAuthProvider.credentialFromResult(result);
      const accessToken = credential.accessToken;
      const idToken = credential.idToken;
    })
    .catch((error) => {
      // Handle error.
    });
```

Before sensitive operations that need a recent login, use `reauthenticateWithPopup` / `reauthenticateWithRedirect` with the same provider.

### account-exists-with-different-credential

The pending credential is the Yahoo credential. Sign the user in with the existing provider and link it, as shown in [Google Sign-In](./web-google-signin.md).

## Options / Props

| Method | Description |
| --- | --- |
| `new OAuthProvider('yahoo.com')` | Yahoo provider |
| `setCustomParameters(params)` | `prompt`, `language` and so on. `client_id`, `redirect_uri`, `response_type`, `scope` and `state` cannot be passed |
| `addScope(scope)` | Scopes beyond `profile` and `email`. They must exactly match the API permissions configured in the Yahoo app (for example `sdct-w`, not `sdct-r`, when read/write is configured) |

## Notes

- Source: https://firebase.google.com/docs/auth/web/yahoo-oauth (retrieved 2026-12-23)
- Firebase does not accept Yahoo OAuth access tokens as credentials, because it cannot verify their audience (a replay risk across projects). In unsupported environments use a third-party OAuth library together with [custom tokens](./admin-create-custom-tokens.md).
- A custom redirect domain is configured as described in [Google Sign-In](./web-google-signin.md), with the callback URL registered in the Yahoo developer console.
- For Chrome extensions, use offscreen documents: <https://firebase.google.com/docs/auth/web/chrome-extension#use_offscreen_documents>
- Adapted: the official comments refer to `result.additionalUserInfo.profile`, but the modular `UserCredential` only has `user`, `providerId` and `operationType`, so reading it throws a `TypeError`.
- Adapted: an unquoted URL containing `?` is treated as a glob pattern by some shells.

## Related

- [Google](./web-google-signin.md)
- [GitHub](./web-github-auth.md)
