---
source: https://firebase.google.com/docs/auth/web/password-auth
---

# Email and Password Accounts (Web)

Let users authenticate with their email addresses and passwords, and manage password-based accounts, including password policies and email enumeration protection.

## Signature / Usage

Enable the **Email/password** sign-in provider in the Firebase console (**Security > Authentication > Sign-in method**). With the Firebase CLI, run `firebase init auth` to configure providers, then `firebase deploy --only auth`.

### Create an account

The new user is signed in automatically.

```javascript
import { getAuth, createUserWithEmailAndPassword } from "firebase/auth";

const auth = getAuth();
createUserWithEmailAndPassword(auth, email, password)
  .then((userCredential) => {
    // Signed up
    const user = userCredential.user;
    // ...
  })
  .catch((error) => {
    const errorCode = error.code;
    const errorMessage = error.message;
    // ..
  });
```

### Sign in

```javascript
import { getAuth, signInWithEmailAndPassword } from "firebase/auth";

const auth = getAuth();
signInWithEmailAndPassword(auth, email, password)
  .then((userCredential) => {
    // Signed in
    const user = userCredential.user;
    // ...
  })
  .catch((error) => {
    const errorCode = error.code;
    const errorMessage = error.message;
  });
```

### Validate a password on the client

```javascript
import { getAuth, validatePassword } from "firebase/auth";
```

Adapted (not in the official docs): the official example uses `!== true`, which also flags a criterion that the policy doesn't require; compare with `=== false`.

```javascript
const status = await validatePassword(getAuth(), passwordFromUser);
if (!status.isValid) {
  // Password could not be validated. Use the status to show what
  // requirements are met and which are missing.

  // If a criterion is undefined, it is not required by policy. If the
  // criterion is defined but false, it is required but not fulfilled by
  // the given password. For example:
  const needsLowerCase = status.containsLowercaseLetter === false;
}
```

### Sign out

```javascript
import { getAuth, signOut } from "firebase/auth";

const auth = getAuth();
signOut(auth).then(() => {
  // Sign-out successful.
}).catch((error) => {
  // An error happened.
});
```

## Options / Props

Password policy requirements, set under **Security > Authentication > Settings > Password policy**:

| Requirement | Description |
| --- | --- |
| Lowercase / uppercase / numeric character | Optional requirement for each character class |
| Non-alphanumeric character | One of ``^ $ * . [ ] { } ( ) ? " ! @ # % & / \ , > < ' : ; \| _ ~ ` - `` |
| Minimum password length | 6 to 30 characters; defaults to 6 |
| Maximum password length | Maximum of 4096 characters |
| **Require** mode | New users: sign-up fails until the password complies with the policy. Existing users: a non-compliant password must be updated to sign in (force upgrade on sign-in) |
| **Notify** mode | New users: a compliant password is still required. Existing users: can sign in with a current non-compliant password; check compliance on the client and prompt them to update it |

## Notes

- Source: https://firebase.google.com/docs/auth/web/password-auth (retrieved 2026-12-23)
- New users are always required to choose a password that complies with the policy. If you have active users, don't enable force upgrade on sign-in unless you intend to block users whose passwords don't comply; use notify mode instead.
- Email enumeration protection is enabled by default for projects created on or after September 15, 2023, and it is recommended for all projects. It changes error reporting, so don't rely on specific errors that reveal whether an email address is registered. Check it under **Security > Authentication > Settings > User actions**.
- Firebase limits how many new email/password and anonymous sign-ups can come from one IP address in a short period. Temporary changes to this quota can be requested and scheduled in the Firebase console.
- Error codes are listed in the [Auth reference](https://firebase.google.com/docs/reference/js/auth#autherrorcodes).
- Client-side `validatePassword` does not enforce anything by itself; the enforced project policy rejects non-compliant passwords at sign-up, in either mode.
- Corrected from the official docs: the page says that in **Notify** mode users are allowed to sign up with a non-compliant password, and also that new users are always required to choose a compliant one. The table follows the latter: an enforced policy (`enforcementState: ENFORCE`) rejects non-compliant passwords, **Require** and **Notify** differ in `forceUpgradeOnSignin` (`true` / `false`), and that flag applies to sign-in. Sources: <https://docs.cloud.google.com/identity-platform/docs/password-policy> and <https://docs.cloud.google.com/identity-platform/docs/reference/rest/v2/projects.tenants#PasswordPolicyConfig> (retrieved 2026-12-23).
- Corrected from the official docs: the example computes `needsLowerCase` as `status.containsLowercaseLetter !== true`, which is `true` when the value is `undefined`, although the comment above it says an `undefined` criterion is not required by policy. This page uses `=== false`.

## Related

- [Manage users](./web-manage-users.md)
- [Account linking](./web-account-linking.md)
- [Customize authentication emails](./customize-auth-emails.md)
