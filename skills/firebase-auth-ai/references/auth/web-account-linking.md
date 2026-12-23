---
source: https://firebase.google.com/docs/auth/web/account-linking
---

# Account Linking (Web)

Link multiple authentication providers to one Firebase user, so that the user keeps the same user ID whichever provider they sign in with, and unlink providers.

## Signature / Usage

Sign the user in with any method, then link another provider with a pop-up window or a redirect.

```javascript
import { GoogleAuthProvider, FacebookAuthProvider, TwitterAuthProvider, GithubAuthProvider } from "firebase/auth";

const googleProvider = new GoogleAuthProvider();
const facebookProvider = new FacebookAuthProvider();
const twitterProvider = new TwitterAuthProvider();
const githubProvider = new GithubAuthProvider();
```

```javascript
import { getAuth, linkWithPopup, GoogleAuthProvider } from "firebase/auth";
const provider = new GoogleAuthProvider();

const auth = getAuth();
linkWithPopup(auth.currentUser, provider).then((result) => {
  // Accounts successfully linked.
  const credential = GoogleAuthProvider.credentialFromResult(result);
  const user = result.user;
  // ...
}).catch((error) => {
  // Handle Errors here.
  // ...
});
```

```javascript
import { getAuth, linkWithRedirect, GoogleAuthProvider } from "firebase/auth";
const provider = new GoogleAuthProvider();

const auth = getAuth();
linkWithRedirect(auth.currentUser, provider)
  .then(/* ... */)
  .catch(/* ... */);
```

Retrieve the redirect result when the page loads:

Adapted (not in the official docs): return early when there is no redirect result.

```javascript
import { getRedirectResult } from "firebase/auth";
getRedirectResult(auth).then((result) => {
  if (result === null) return;

  const credential = GoogleAuthProvider.credentialFromResult(result);
  if (credential) {
    // Accounts successfully linked.
    const user = result.user;
    // ...
  }
}).catch((error) => {
  // Handle Errors here.
  // ...
});
```

### Merge accounts

Linking fails if the credential already belongs to another user. Merge the accounts and their data as your app requires:

Adapted (not in the official docs): don't log the sign-in result, and log only the error code.

```javascript
import { getAuth, signInWithCredential, deleteUser } from "firebase/auth";

// The implementation of how you store your user data depends on your application
const repo = new MyUserDataRepo();

// Get reference to the currently signed-in user
const auth = getAuth();
const prevUser = auth.currentUser;

// Get the data which you will want to merge. This should be done now
// while the app is still signed in as this user.
const prevUserData = repo.get(prevUser);

try {
  // Sign in user with the account you want to link to
  const result = await signInWithCredential(auth, newCredential);
  const currentUser = result.user;
  const currentUserData = repo.get(currentUser);

  // Merge prevUser and currentUser data stored in Firebase.
  // Note: How you handle this is specific to your application
  const mergedData = repo.merge(prevUserData, currentUserData);

  // Save the merged data to the new user
  repo.set(currentUser, mergedData);

  // Delete the previous user's Firebase Auth account first
  await deleteUser(prevUser);
  repo.delete(prevUser);
} catch (error) {
  console.log("Sign In Error", error.code);
}
```

### Link an email address and password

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
    // Account linking succeeded.
  }).catch((error) => {
    console.log("Account linking error", error.code);
  });
```

### Unlink a provider

```javascript
import { getAuth, unlink } from "firebase/auth";

const auth = getAuth();
unlink(auth.currentUser, providerId).then(() => {
  // Auth provider unlinked from account
  // ...
}).catch((error) => {
  // An error happened
  // ...
});
```

## Options / Props

| Function | Description |
| --- | --- |
| `linkWithPopup` / `linkWithRedirect` | Link a federated provider with a pop-up or redirect flow |
| `linkWithCredential(user, credential)` | Link a credential, such as one from `EmailAuthProvider.credential` |
| `unlink(user, providerId)` | Unlink a provider; get provider IDs from `user.providerData` |

## Notes

- Source: https://firebase.google.com/docs/auth/web/account-linking (retrieved 2026-12-23)
- The official page reports a [known issue](https://github.com/firebase/firebase-js-sdk/issues/7675) that prevents linking with a credential from working correctly in some projects; see the issue for a workaround and status.
- If a user signs in again with a provider after it has been unlinked, Firebase creates a new, separate user account instead of restoring the link.
- `MyUserDataRepo` and `newCredential` are placeholders. The merge example deletes the previous account: verify that the merged data is saved before deleting it.
- `deleteUser(prevUser)` also signs out the current user: in the Web SDK (`@firebase/auth` 1.13.13), `User.delete()` ends with `auth.signOut()`, even when the deleted user is no longer the current one. After the merge example, the account you merged into is signed out, and `repo.delete(prevUser)` runs signed out. Either sign the user in again, or delete the previous account on the server with the [Admin SDK](./admin-manage-users.md), after [verifying](./admin-verify-id-tokens.md) the previous user's ID token and taking the UID from it (never delete a UID just because the client sends it).
- Follow the [redirect best practices](./web-redirect-best-practices.md) when using `linkWithRedirect`.
- Adapted: `getRedirectResult` resolves to `null` when no redirect took place (<https://firebase.google.com/docs/reference/js/auth#getredirectresult_c35dc1f>).
- See [verified email addresses](./users.md) if linking accounts causes errors.
- Adapted: the official examples log the sign-in result, the user object, and the whole error. These can carry ID, refresh, or provider tokens, so they are removed from the logs and only `error.code` is logged.

## Related

- [Anonymous sign-in](./web-anonymous-auth.md)
- [Google Sign-In](./web-google-signin.md)
- [Users in Firebase projects](./users.md)
