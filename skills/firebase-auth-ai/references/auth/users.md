---
source: https://firebase.google.com/docs/auth/users
---

# Users in Firebase Projects

A user object represents an account that has signed up for an app in your project. All apps in a project share the user database.

## Signature / Usage

Read the basic profile properties from the current user (Web).

Snippet excerpted and condensed from <https://firebase.google.com/docs/auth/web/manage-users>.

```javascript
const user = getAuth().currentUser;
if (user !== null) {
  // The user's ID, unique to the Firebase project.
  const uid = user.uid;
}
```

## Options / Props

| Token | Description |
| --- | --- |
| ID token | Signed JWT created on sign-in; identifies the user and carries basic profile information. Send it to your backend and [verify it](./admin-verify-id-tokens.md) |
| Identity provider token | Created by providers such as Google or Facebook, often an OAuth 2.0 access token; converted into a Firebase credential |
| Custom token | JWT [signed with a service account key](./admin-create-custom-tokens.md) by your own auth system |

## Notes

- Source: https://firebase.google.com/docs/auth/users (retrieved 2026-12-23)
- Users have a fixed set of basic properties (unique ID, primary email, name, photo URL). Store other properties in another service, such as Cloud Firestore.
- Email and password sign-up fills only the email; a federated provider fills the profile from its information; with custom auth you add the information yourself.
- The current user persists across page refreshes and restarts. After sign-out, references you keep to the user object remain functional.
- `onAuthStateChanged` reports the sign-in state: Auth initializing with a signed-in user (or after a redirect), sign-in, and sign-out.
- `onIdTokenChanged` reports ID token changes: sign-in, sign-out, and token refresh (for example after expiry, password change, or re-authentication). Expiry alone does not trigger it.
- Adapted: the official page says that an Auth listener is notified in all of these cases, token refresh included. On the Web, only `onIdTokenChanged` covers token refresh; see <https://firebase.google.com/docs/reference/js/auth> (retrieved 2026-12-23).
- You can disable end-user account creation and deletion in the console settings (per tenant with a REST request); end users then get `auth/admin-restricted-operation`, which your UI should handle.
- An email is verified if the user completes the verification flow or a trusted provider verified it. Trusted: Google (`@gmail.com`), Yahoo (`@yahoo.com`), Microsoft (`@outlook.com`, `@hotmail.com`), Apple. Untrusted: Facebook, Twitter, GitHub, Google, Yahoo, and Microsoft for domains they didn't issue, and unverified email and password.
- With the same email: untrusted then untrusted, or trusted then untrusted, throws an error that requires [account linking](./web-account-linking.md). Untrusted then trusted: the trusted provider overwrites the untrusted one, and signing in again with the untrusted one errors. Trusted then a different trusted: both are linked.
- You can mark an email verified with the Admin SDK, but only do so if you know the user owns it.
- **User account linking** setting: by default accounts with the same email are linked. If you allow multiple accounts per email, the email no longer identifies a user, and the Web SDK popup and redirect methods no longer retrieve basic profile information from the provider.

## Related

- [Manage users](./web-manage-users.md)
- [Account linking](./web-account-linking.md)
