---
source: https://firebase.google.com/docs/auth/web/saml
---

# SAML (Web)

Authenticate users with a SAML identity provider. Requires Firebase Authentication with Identity Platform. Only the service-provider initiated SAML flow is supported.

## Signature / Usage

Collect the provider's **Entity ID**, **SSO URL**, **public key certificate**, and your app's Entity ID. In the console, add a **SAML** provider, note the provider ID (such as `saml.example-provider`), and add your app's domain to **Authorized domains**.

```javascript
import { SAMLAuthProvider } from "firebase/auth";

const provider = new SAMLAuthProvider('saml.example-provider');
```

Sign in with a redirect:

```javascript
import { getAuth, signInWithRedirect } from "firebase/auth";

const auth = getAuth();
signInWithRedirect(auth, provider);
```

Adapted (not in the official docs): return early when there is no redirect result.

```javascript
import { getAuth, getRedirectResult, SAMLAuthProvider } from "firebase/auth";

const auth = getAuth();
getRedirectResult(auth)
  .then((result) => {
    if (result === null) return;

    // User is signed in.

    // Provider data available using getAdditionalUserInfo()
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

    // Provider data available in result.additionalUserInfo.profile,
    // or from the user's ID token obtained from result.user.getIdToken()
    // as an object in the firebase.sign_in_attributes custom claim.
  })
  .catch((error) => {
    // Handle error.
  });
```

The ID token and `UserInfo` contain the email address only if the identity provider sends it in the `NameID` attribute:

```xml
<Subject>
  <NameID Format="urn:oasis:names:tc:SAML:1.1:nameid-format:emailAddress">test@email.com</NameID>
</Subject>
```

## Options / Props

| Name | Description |
| --- | --- |
| `new SAMLAuthProvider(providerId)` | Provider for the console-generated ID |
| `firebase.sign_in_attributes` | Custom claim of the ID token holding the SAML attributes |

## Notes

- Source: https://firebase.google.com/docs/auth/web/saml (retrieved 2026-12-23)
- The pop-up example imports `OAuthProvider` without using it; `provider` is the `SAMLAuthProvider` created above.
- A comment mentions `result.additionalUserInfo.profile`. The modular `UserCredential` has no such property; use `getAdditionalUserInfo(result)`, or read the ID token from `result.user.getIdToken()`.
- The same pattern links a SAML provider (`linkWithPopup`, `linkWithRedirect`) and re-authenticates a user.
- Verify the ID token on your server before trusting SAML attributes (see [verify ID tokens](./admin-verify-id-tokens.md)).
- Adapted: `getRedirectResult` resolves to `null` when no redirect sign-in took place (<https://firebase.google.com/docs/reference/js/auth#getredirectresult_c35dc1f>).

## Related

- [OpenID Connect](./web-openid-connect.md)
- [Account linking](./web-account-linking.md)
