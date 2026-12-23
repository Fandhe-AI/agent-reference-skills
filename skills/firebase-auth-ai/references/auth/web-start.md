---
source: https://firebase.google.com/docs/auth/web/start
---

# Get Started with Firebase Authentication (Web)

Allow users to sign in with email and password or with federated identity providers. This tutorial path adds email address and password sign-in to a Web app.

## Signature / Usage

Install the Firebase JS SDK and [initialize Firebase](https://firebase.google.com/docs/web/setup#add-sdk-and-initialize), then initialize Firebase Authentication.

```javascript
import { initializeApp } from "firebase/app";
import { getAuth } from "firebase/auth";

// TODO: Replace the following with your app's Firebase project configuration
// See: https://firebase.google.com/docs/web/learn-more#config-object
const firebaseConfig = {
  // ...
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);


// Initialize Firebase Authentication and get a reference to the service
const auth = getAuth(app);
```

### Sign up new users

Validate the email address and password entered in your form, then call `createUserWithEmailAndPassword`.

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

### Sign in existing users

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

### Observe the authentication state

Attach an observer on every page that needs information about the signed-in user.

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

## Options / Props

| Function | Description |
| --- | --- |
| `getAuth(app)` | Get the `Auth` instance |
| `createUserWithEmailAndPassword(auth, email, password)` | Create a password-based account |
| `signInWithEmailAndPassword(auth, email, password)` | Sign in an existing user |
| `onAuthStateChanged(auth, observer)` | Called whenever the sign-in state changes |

## Notes

- Source: https://firebase.google.com/docs/auth/web/start (retrieved 2026-12-23)
- The Authentication emulator (part of the Firebase Local Emulator Suite) lets you test without live services: add a line that connects your app to the emulator in your test configuration and run `firebase emulators:start`. See [Connect your app to the Authentication emulator](https://firebase.google.com/docs/emulator-suite/connect_auth).

## Related

- [Password-based accounts](./web-password-auth.md)
- [Manage users](./web-manage-users.md)
- [Google Sign-In](./web-google-signin.md)
- [Anonymous sign-in](./web-anonymous-auth.md)
