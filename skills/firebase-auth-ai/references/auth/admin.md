---
source: https://firebase.google.com/docs/auth/admin
---

# Admin Authentication API

Integrate your own servers with Firebase Authentication through the Firebase Admin SDK: manage users, mint custom tokens, verify ID tokens, and set custom claims.

## Signature / Usage

Creating a custom token is one of the main tasks:

Snippet taken from <https://firebase.google.com/docs/auth/admin/create-custom-tokens>

```javascript
const uid = 'some-uid';

getAuth()
  .createCustomToken(uid)
  .then((customToken) => {
    // Send token back to client
  })
  .catch((error) => {
    console.log('Error creating custom token:', error);
  });
```

## Options / Props

| Area | Use for | Page |
| --- | --- | --- |
| User management | Retrieve, create, update, delete users without their credentials; more than the console offers (full user data, password, email, phone changes) | [Manage users](./admin-manage-users.md) |
| Custom tokens | Sign users in against an external or legacy system (LDAP, a provider Firebase does not support) | [Create custom tokens](./admin-create-custom-tokens.md) |
| ID token verification | Identify the signed-in user on your backend | [Verify ID tokens](./admin-verify-id-tokens.md) |
| Custom claims | Role-based access enforced by Security Rules | [Custom claims](./admin-custom-claims.md) |

## Notes

- Source: https://firebase.google.com/docs/auth/admin (retrieved 2026-12-23)
- To connect a server to the Realtime Database, do not use custom tokens; authenticate the Admin SDK with limited privileges instead. To emulate a user, verify their ID token first, then use `databaseAuthVariableOverride`.

## Related

- [Errors](./admin-errors.md)
- [Session cookies](./admin-manage-cookies.md)
