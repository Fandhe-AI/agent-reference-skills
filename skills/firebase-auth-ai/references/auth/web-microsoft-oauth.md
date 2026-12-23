---
source: https://firebase.google.com/docs/auth/web/microsoft-oauth
---

# Microsoft Sign-In (Web)

Authenticate users with Microsoft accounts (Azure Active Directory and personal accounts) through `OAuthProvider` with the provider ID `microsoft.com`.

## Signature / Usage

Register an app with the [Azure AD v2.0 endpoint](https://docs.microsoft.com/en-us/azure/active-directory/develop/quickstart-v2-register-an-app), with your `*.firebaseapp.com` domain as the redirect domain, then enable the **Microsoft** provider in the Firebase console with its **Client ID** and **Client Secret**.

```javascript
import { OAuthProvider } from "firebase/auth";

const provider = new OAuthProvider('microsoft.com');
```

```javascript
provider.setCustomParameters({
  // Force re-consent.
  prompt: 'consent',
  // Target specific email with login hint.
  login_hint: 'user@firstadd.onmicrosoft.com'
});
```

Restrict sign-in to one Azure AD tenant with the `tenant` parameter:

```javascript
provider.setCustomParameters({
  // Optional "tenant" parameter in case you are using an Azure AD tenant.
  // eg. '8eaef023-2b34-4da1-9baa-8bc8c9d6a490' or 'contoso.onmicrosoft.com'
  // or "common" for tenant-independent tokens.
  // The default value is "common".
  tenant: 'TENANT_ID'
});
```

```javascript
provider.addScope('mail.read');
provider.addScope('calendars.read');
```

Sign in with a pop-up window:

```javascript
import { getAuth, signInWithPopup, OAuthProvider } from "firebase/auth";

const auth = getAuth();
signInWithPopup(auth, provider)
  .then((result) => {
    // User is signed in.
    // IdP data available in result.additionalUserInfo.profile.

    // Get the OAuth access token and ID Token
    const credential = OAuthProvider.credentialFromResult(result);
    const accessToken = credential.accessToken;
    const idToken = credential.idToken;
  })
  .catch((error) => {
    // Handle error.
  });
```

Or redirect (see [the redirect best practices](./web-redirect-best-practices.md)):

```javascript
import { getAuth, signInWithRedirect } from "firebase/auth";

const auth = getAuth();
signInWithRedirect(auth, provider);
```

Adapted (not in the official docs): return early when there is no redirect result.

```javascript
import { getAuth, getRedirectResult, OAuthProvider } from "firebase/auth";

const auth = getAuth();
getRedirectResult(auth)
  .then((result) => {
    if (result === null) return;

    // User is signed in.
    // IdP data available in result.additionalUserInfo.profile.

    // Get the OAuth access token and ID Token
    const credential = OAuthProvider.credentialFromResult(result);
    const accessToken = credential.accessToken;
    const idToken = credential.idToken;
  })
  .catch((error) => {
    // Handle error.
  });
```

Call Microsoft Graph with the access token:

```bash
curl -i -H "Authorization: Bearer ACCESS_TOKEN" https://graph.microsoft.com/v1.0/me
```

### Link and re-authenticate

```javascript
import { getAuth, linkWithPopup, OAuthProvider } from "firebase/auth";

const provider = new OAuthProvider('microsoft.com');
const auth = getAuth();

linkWithPopup(auth.currentUser, provider)
    .then((result) => {
      // Microsoft credential is linked to the current user.
      // IdP data available in result.additionalUserInfo.profile.

      // Get the OAuth access token and ID Token
      const credential = OAuthProvider.credentialFromResult(result);
      const accessToken = credential.accessToken;
      const idToken = credential.idToken;
    })
    .catch((error) => {
      // Handle error.
    });
```

```javascript
import { getAuth, reauthenticateWithPopup, OAuthProvider } from "firebase/auth";

const provider = new OAuthProvider('microsoft.com');
const auth = getAuth();
reauthenticateWithPopup(auth.currentUser, provider)
    .then((result) => {
      // User is re-authenticated with fresh tokens minted and
      // should be able to perform sensitive operations like account
      // deletion and email or password update.
      // IdP data available in result.additionalUserInfo.profile.

      // Get the OAuth access token and ID Token
      const credential = OAuthProvider.credentialFromResult(result);
      const accessToken = credential.accessToken;
      const idToken = credential.idToken;
    })
    .catch((error) => {
      // Handle error.
    });
```

### account-exists-with-different-credential

With **One account per email address** enabled, handle this error as in [Google Sign-In](./web-google-signin.md): sign the user in with the existing provider, then call `linkWithCredential` with the pending credential from `OAuthProvider.credentialFromError(error)`.

## Options / Props

| Name | Description |
| --- | --- |
| `setCustomParameters`: `prompt`, `login_hint`, `tenant` | Optional OAuth parameters. `tenant` takes the tenant's domain name or GUID; the default is `common` |
| `client_id`, `response_type`, `redirect_uri`, `state`, `scope`, `response_mode` | Cannot be passed with `setCustomParameters()` |
| `addScope(scope)` | Scopes beyond basic profile ([permissions and consent](https://docs.microsoft.com/en-us/azure/active-directory/develop/v2-permissions-and-consent)) |

## Notes

- Source: https://firebase.google.com/docs/auth/web/microsoft-oauth (retrieved 2026-12-23)
- Comments in the examples mention `result.additionalUserInfo.profile`. The modular `UserCredential` in `firebase` 13.5.1 has no such property; use `getAdditionalUserInfo(result)`.
- Microsoft provides no photo URL; request the binary photo from the [Graph profile photo API](https://docs.microsoft.com/en-us/graph/api/profilephoto-get?view=graph-rest-1.0).
- The `sub` claim of the Microsoft ID token is app-specific and does not match `user.providerData[0].uid`; use the `oid` claim. With a tenant it matches exactly; without one it is padded (federated ID `4b2eabcdefghijkl` gives an `oid` of the form `00000000-0000-0000-4b2e-abcdefghijkl`).
- A manual flow with a Microsoft access token is not supported, because Firebase cannot verify the token's audience (a replay risk across projects). In unsupported environments use a third-party OAuth library with [custom authentication](./web-custom-auth.md).
- Custom redirect domains work as described in [Google Sign-In](./web-google-signin.md); for Chrome extensions use [offscreen documents](./web-chrome-extension.md#use-offscreen-documents).
- The official `account-exists-with-different-credential` example is omitted here: it calls `new OAuthProvider()` without the required provider ID.
- Adapted: `getRedirectResult` resolves to `null` when no redirect sign-in took place (<https://firebase.google.com/docs/reference/js/auth#getredirectresult_c35dc1f>), so the official redirect-result example throws on an ordinary page load.

## Related

- [OpenID Connect](./web-openid-connect.md)
- [Account linking](./web-account-linking.md)
