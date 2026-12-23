---
source: https://firebase.google.com/docs/auth/web/manage-users
---

# Manage Users (Web)

Create users, read and update profiles, send verification and password reset emails, delete accounts, and re-authenticate with the modular Web SDK.

## Signature / Usage

Users are created by `createUserWithEmailAndPassword`, by a first sign-in with a federated provider, or in the Firebase console.

### Get the current user

Setting an observer is the recommended way:

```javascript
import { getAuth, onAuthStateChanged } from "firebase/auth";

const auth = getAuth();
onAuthStateChanged(auth, (user) => {
  if (user) {
    // User is signed in, see docs for a list of available properties
    // https://firebase.google.com/docs/reference/js/auth.user
    const uid = user.uid;
    // ...
  } else {
    // User is signed out
    // ...
  }
});
```

Or use `currentUser`, which is `null` if no user is signed in:

```javascript
import { getAuth } from "firebase/auth";

const auth = getAuth();
const user = auth.currentUser;

if (user) {
  // User is signed in, see docs for a list of available properties
  // https://firebase.google.com/docs/reference/js/auth.user
  // ...
} else {
  // No user is signed in.
}
```

### Read the profile

```javascript
import { getAuth } from "firebase/auth";

const auth = getAuth();
const user = auth.currentUser;
if (user !== null) {
  // The user object has basic properties such as display name, email, etc.
  const displayName = user.displayName;
  const email = user.email;
  const photoURL = user.photoURL;
  const emailVerified = user.emailVerified;

  // The user's ID, unique to the Firebase project. Do NOT use
  // this value to authenticate with your backend server, if
  // you have one. Use User.getToken() instead.
  const uid = user.uid;
}
```

Provider-specific profile information is in `providerData`:

```javascript
import { getAuth } from "firebase/auth";

const auth = getAuth();
const user = auth.currentUser;

if (user !== null) {
  user.providerData.forEach((profile) => {
    console.log("Sign-in provider: " + profile.providerId);
    console.log("  Provider-specific UID: " + profile.uid);
    console.log("  Name: " + profile.displayName);
    console.log("  Email: " + profile.email);
    console.log("  Photo URL: " + profile.photoURL);
  });
}
```

### Update the profile, email, and password

```javascript
import { getAuth, updateProfile } from "firebase/auth";
const auth = getAuth();
updateProfile(auth.currentUser, {
  displayName: "Jane Q. User", photoURL: "https://example.com/jane-q-user/profile.jpg"
}).then(() => {
  // Profile updated!
  // ...
}).catch((error) => {
  // An error occurred
  // ...
});
```

```javascript
import { getAuth, updateEmail } from "firebase/auth";
const auth = getAuth();
updateEmail(auth.currentUser, "user@example.com").then(() => {
  // Email updated!
  // ...
}).catch((error) => {
  // An error occurred
  // ...
});
```

```javascript
import { getAuth, updatePassword } from "firebase/auth";

const auth = getAuth();

const user = auth.currentUser;
// Add your own function here to read the user's entered password, or generate a new one
const newPassword = getASecureRandomPassword();

updatePassword(user, newPassword).then(() => {
  // Update successful.
}).catch((error) => {
  // An error ocurred
  // ...
});
```

### Send emails

```javascript
import { getAuth, sendEmailVerification } from "firebase/auth";

const auth = getAuth();
sendEmailVerification(auth.currentUser)
  .then(() => {
    // Email verification sent!
    // ...
  });
```

```javascript
import { getAuth, sendPasswordResetEmail } from "firebase/auth";

const auth = getAuth();
sendPasswordResetEmail(auth, email)
  .then(() => {
    // Password reset email sent!
    // ..
  })
  .catch((error) => {
    const errorCode = error.code;
    const errorMessage = error.message;
    // ..
  });
```

To localize these emails, set the language code on the Auth instance before sending:

```javascript
import { getAuth } from "firebase/auth";

const auth = getAuth();
auth.languageCode = 'it';
// To apply the default browser preference instead of explicitly setting it.
// auth.useDeviceLanguage();
```

### Delete and re-authenticate

```javascript
import { getAuth, deleteUser } from "firebase/auth";

const auth = getAuth();
const user = auth.currentUser;

deleteUser(user).then(() => {
  // User deleted.
}).catch((error) => {
  // An error ocurred
  // ...
});
```

```javascript
import { getAuth, reauthenticateWithCredential } from "firebase/auth";

const auth = getAuth();
const user = auth.currentUser;

// TODO(you): prompt the user to re-provide their sign-in credentials
const credential = promptForCredentials();

reauthenticateWithCredential(user, credential).then(() => {
  // User re-authenticated.
}).catch((error) => {
  // An error ocurred
  // ...
});
```

## Options / Props

| Function | Requires recent sign-in | Description |
| --- | --- | --- |
| `updateProfile` | — | Update `displayName` and `photoURL` |
| `updateEmail` | Yes | Set the primary email address (deprecated; see Notes) |
| `updatePassword` | Yes | Set the password |
| `deleteUser` | Yes | Delete the account |
| `reauthenticateWithCredential` | — | Provide fresh credentials after a recent-sign-in error |
| `sendEmailVerification` | — | Send an address verification email |
| `sendPasswordResetEmail` | — | Send a password reset email |

## Notes

- Source: https://firebase.google.com/docs/auth/web/manage-users (retrieved 2026-12-23)
- `currentUser` can also be `null` because the Auth object has not finished initializing. With an observer you don't need to handle this case. With `signInWithRedirect`, `onAuthStateChanged` waits until `getRedirectResult` resolves.
- `displayName` and `photoURL` are not filtered. Escape or validate them before displaying them, to prevent XSS-type attacks.
- A comment in the official profile example says to use `User.getToken()` for backend authentication. In the modular SDK the method is `getIdToken()`; verify the token on the server (see [verify ID tokens](./admin-verify-id-tokens.md)) instead of trusting the `uid` sent by the client.
- `updateEmail` is deprecated in the Web SDK and throws `auth/operation-not-allowed` when [email enumeration protection](./web-password-auth.md) is enabled, which is the default for projects created on or after September 15, 2023. Use `verifyBeforeUpdateEmail(user, newEmail)` instead: it sends a verification email to the new address, and the email is updated after the user verifies it. Source: the `updateEmail` and `verifyBeforeUpdateEmail` type documentation in `@firebase/auth` 1.13.13.
- `getASecureRandomPassword()` and `promptForCredentials()` are placeholders you implement.
- Email templates are customized in **Security > Authentication > Templates**; a [continue URL](./web-passing-state-in-email-actions.md) can carry state back to the app.
- Accounts can be imported in bulk with the CLI command [`auth:import`](./import-export-users-cli.md).

## Related

- [Users in Firebase projects](./users.md)
- [Password-based accounts](./web-password-auth.md)
- [Manage users (Admin SDK)](./admin-manage-users.md)
