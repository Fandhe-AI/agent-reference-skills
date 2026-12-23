---
source: https://firebase.google.com/docs/auth/web/openid-connect
---

# OpenID Connect (Web)

Authenticate users with an OpenID Connect (OIDC) compliant provider of your choice. Requires Firebase Authentication with Identity Platform.

## Signature / Usage

Collect the provider's **Client ID**, **Client secret** (needed for the code flow), and **Issuer** (its discovery document must be at `<issuer>/.well-known/openid-configuration`). In the console, add an **OpenID Connect** provider under **Sign-in method** and note the generated provider ID, such as `oidc.example-provider`.

```javascript
import { OAuthProvider } from "firebase/auth";

const provider = new OAuthProvider('oidc.example-provider');
```

```javascript
provider.setCustomParameters({
  // Target specific email with login hint.
  login_hint: 'user@example.com'
});
```

```javascript
provider.addScope('mail.read');
provider.addScope('calendars.read');
```

Sign in with a redirect (see [the redirect best practices](./web-redirect-best-practices.md)):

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

Or with a pop-up window:

```javascript
import { getAuth, signInWithPopup, OAuthProvider } from "firebase/auth";

const auth = getAuth();
signInWithPopup(auth, provider)
  .then((result) => {
    // User is signed in.
    // IdP data available using getAdditionalUserInfo(result)

    // Get the OAuth access token and ID Token
    const credential = OAuthProvider.credentialFromResult(result);
    const accessToken = credential.accessToken;
    const idToken = credential.idToken;
  })
  .catch((error) => {
    // Handle error.
  });
```

### Handle the sign-in flow manually

If your app already implements the OIDC flow, sign in with the ID token:

```javascript
import { getAuth, signInWithCredential, OAuthProvider } from "firebase/auth";

const provider = new OAuthProvider("oidc.example-provider");
const credential = provider.credential({
    idToken: idToken,
});
signInWithCredential(getAuth(), credential)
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

## Options / Props

| Name | Description |
| --- | --- |
| `setCustomParameters` | Parameters the provider supports, such as `login_hint`. `client_id`, `response_type`, `redirect_uri`, `state`, `scope`, `response_mode` cannot be passed |
| `addScope(scope)` | Scopes beyond basic profile that the provider supports |
| `provider.credential({ idToken })` | Build a credential from an ID token you obtained |

## Notes

- Source: https://firebase.google.com/docs/auth/web/openid-connect (retrieved 2026-12-23)
- Always use the authorization code flow if the provider supports it. The implicit flow is less secure and strongly discouraged. Keep the client secret in the console configuration, never in client code.
- The same pattern links a provider (`linkWithPopup`, `linkWithRedirect`) and re-authenticates a user (`reauthenticateWithPopup`, `reauthenticateWithRedirect`).
- Comments in the examples mention `result.additionalUserInfo.profile`. The modular `UserCredential` has no such property; use `getAdditionalUserInfo(result)`.
- Adapted: `getRedirectResult` resolves to `null` when no redirect sign-in took place (<https://firebase.google.com/docs/reference/js/auth#getredirectresult_c35dc1f>), so the official redirect-result example throws on an ordinary page load.

## Related

- [SAML](./web-saml.md)
- [Configure OAuth providers with the REST API](./configure-oauth-rest-api.md)
