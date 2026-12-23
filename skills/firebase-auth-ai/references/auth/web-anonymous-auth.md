---
source: https://firebase.google.com/docs/auth/web/anonymous-auth
---

# Anonymous Authentication (Web)

Create temporary anonymous accounts so users who have not signed up can work with data protected by security rules, and later convert them into permanent accounts.

## Signature / Usage

Enable the **Anonymous** provider under **Security > Authentication > Sign-in method**.

```javascript
import { getAuth, signInAnonymously } from "firebase/auth";

const auth = getAuth();
signInAnonymously(auth)
  .then(() => {
    // Signed in..
  })
  .catch((error) => {
    const errorCode = error.code;
    const errorMessage = error.message;
    // ...
  });
```

After success, the `onAuthStateChanged` observer fires with the anonymous user.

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

### Convert to a permanent account

Run the new provider's sign-in flow up to, but not including, the `signInWith*` call, build an `AuthCredential`, and link it to the current user. The anonymous account's data stays accessible.

```javascript
import { GoogleAuthProvider } from "firebase/auth";

const credential = GoogleAuthProvider.credential(
  googleUser.getAuthResponse().id_token);
```

```javascript
import { FacebookAuthProvider } from "firebase/auth";

const credential = FacebookAuthProvider.credential(
  response.authResponse.accessToken);
```

```javascript
import { EmailAuthProvider } from "firebase/auth";

const credential = EmailAuthProvider.credential(email, password);
```

Adapted (not in the official docs): don't log the user object, and log only the error code.

```javascript
import { getAuth, linkWithCredential } from "firebase/auth";

const auth = getAuth();
linkWithCredential(auth.currentUser, credential)
  .then((usercred) => {
    const user = usercred.user;
    // Anonymous account upgraded.
  }).catch((error) => {
    console.log("Error upgrading anonymous account", error.code);
  });
```

## Options / Props

| Credential factory | Input |
| --- | --- |
| `GoogleAuthProvider.credential(idToken)` | Google ID token |
| `FacebookAuthProvider.credential(accessToken)` | Facebook access token |
| `EmailAuthProvider.credential(email, password)` | Email and password |

## Notes

- Source: https://firebase.google.com/docs/auth/web/anonymous-auth (retrieved 2026-12-23)
- Firebase limits new email/password and anonymous sign-ups from the same IP address in a short period. Temporary quota changes can be requested in the console.
- Automatic clean-up of anonymous accounts older than 30 days requires upgrading to [Firebase Authentication with Identity Platform](https://firebase.google.com/docs/auth#identity-platform). With it enabled, anonymous authentication does not count toward usage limits or billing quotas. Accounts created before enabling become eligible 30 days after enabling; turning it off does not cancel already scheduled deletions; linked ("upgraded") accounts are not deleted.
- Linking also works for any two accounts: [account linking](./web-account-linking.md)
- Adapted: the official upgrade example logs the user object and the whole error. These can carry ID, refresh, or provider tokens, so only `error.code` is logged.

## Related

- [Auth state persistence](./web-auth-state-persistence.md)
