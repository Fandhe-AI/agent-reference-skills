---
source: https://firebase.google.com/docs/auth/web/get-started-react
---

# Get Started with Firebase Authentication in React

Build a minimal React single-page app that creates accounts, signs in, and signs out with email and password, then optionally deploy it to Firebase Hosting.

## Signature / Usage

You need Node.js with npm, the Firebase CLI, and a Google Account.

```bash
npm install -g firebase-tools@latest
```

Create the app:

```bash
npm create vite@latest auth-react-app -- --template react
cd auth-react-app
npm install
npm install firebase
```

Set up Authentication and register the web app. In `firebase init auth`, create or select a project, enable **Email/Password**, and accept the default Hosting site, so that `src/firebase-config.json` includes `authDomain`.

```bash
firebase login
firebase init auth
firebase apps:create web auth-react-app
firebase apps:sdkconfig web -o src/firebase-config.json
firebase deploy --only auth
```

`src/firebase.js` initializes Firebase once, outside React components:

```javascript
import { initializeApp } from 'firebase/app';
import { getAuth } from 'firebase/auth';
import firebaseConfig from './firebase-config.json';

const app = initializeApp(firebaseConfig);
export const auth = getAuth(app);
```

`src/useAuth.js`:

```javascript
import { createContext, useContext } from 'react';

export const AuthContext = createContext(null);

export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error('useAuth must be used inside AuthProvider');
  return ctx;
}
```

`src/AuthProvider.jsx` keeps one `onAuthStateChanged` subscription:

```jsx
import { useEffect, useState } from 'react';
import { onAuthStateChanged } from 'firebase/auth';
import { auth } from './firebase';
import { AuthContext } from './useAuth';

function toUser(firebaseUser) {
  return firebaseUser
    ? { uid: firebaseUser.uid, email: firebaseUser.email }
    : null;
}

export function AuthProvider({ children }) {
  const [authState, setAuthState] = useState(() => ({
    user: toUser(auth.currentUser),
    loading: !auth.currentUser,
  }));

  useEffect(() => {
    return onAuthStateChanged(auth, (firebaseUser) => {
      setAuthState({
        user: toUser(firebaseUser),
        loading: false,
      });
    });
  }, []);

  return <AuthContext value={authState}>{children}</AuthContext>;
}
```

`src/App.jsx`:

Adapted (not in the official docs): log only the error code.

```jsx
import { useState } from 'react';
import {
  createUserWithEmailAndPassword,
  signInWithEmailAndPassword,
  signOut,
} from 'firebase/auth';
import { auth } from './firebase';
import { AuthProvider } from './AuthProvider';
import { useAuth } from './useAuth';

const ERRORS = {
  'auth/invalid-credential': 'Invalid email or password.',
  'auth/email-already-in-use': 'Unable to create account with that email.',
  'auth/weak-password': 'Password must be at least 6 characters.',
};

function AuthForm() {
  const [isSignUp, setIsSignUp] = useState(false);
  const [error, setError] = useState('');
  const [submitting, setSubmitting] = useState(false);

  async function handleSubmit(event) {
    event.preventDefault();
    setError('');
    setSubmitting(true);
    const data = new FormData(event.currentTarget);
    const authFn = isSignUp
      ? createUserWithEmailAndPassword
      : signInWithEmailAndPassword;
    try {
      await authFn(auth, data.get('email'), data.get('password'));
    } catch (err) {
      console.error(err.code);
      setError(ERRORS[err.code] ?? 'Authentication failed. Try again.');
    } finally {
      setSubmitting(false);
    }
  }

  function toggleMode() {
    setIsSignUp((prev) => !prev);
    setError('');
  }

  return (
    <form onSubmit={handleSubmit}>
      <h1>{isSignUp ? 'Create account' : 'Sign in'}</h1>
      <p>
        <label>
          Email
          <input name="email" type="email" autoComplete="email" required />
        </label>
      </p>
      <p>
        <label>
          Password
          <input
            name="password"
            type="password"
            autoComplete={isSignUp ? 'new-password' : 'current-password'}
            minLength={isSignUp ? 6 : undefined}
            required
          />
        </label>
      </p>
      {error && <p role="alert">{error}</p>}
      <button type="submit" disabled={submitting}>
        {isSignUp ? 'Create account' : 'Sign in'}
      </button>
      <button type="button" onClick={toggleMode} disabled={submitting}>
        {isSignUp ? 'Have an account? Sign in' : 'Need an account? Sign up'}
      </button>
    </form>
  );
}

function SignedInUserContent({ user }) {
  const [error, setError] = useState('');

  async function handleSignOut() {
    try {
      await signOut(auth);
    } catch (err) {
      console.error(err.code);
      setError('Could not sign out. Try again.');
    }
  }

  return (
    <div>
      <h1>Signed in as {user.email}</h1>
      {error && <p role="alert">{error}</p>}
      <button type="button" onClick={handleSignOut}>Sign out</button>
    </div>
  );
}

function AppContent() {
  const { user, loading } = useAuth();
  if (loading) return <p>Loading...</p>;
  return user ? (
    <SignedInUserContent key={user.uid} user={user} />
  ) : (
    <AuthForm />
  );
}

export default function App() {
  return (
    <AuthProvider>
      <main>
        <AppContent />
      </main>
    </AuthProvider>
  );
}
```

Run it, and optionally deploy it (use `dist` as the public directory and configure a single-page app):

```bash
npm run dev
```

```bash
firebase init hosting
npm run build
firebase deploy --only hosting
```

## Options / Props

| Pattern | Description |
| --- | --- |
| Loading state | Sessions are restored asynchronously; distinguish loading from signed out to avoid flashing or early redirects |
| Plain user snapshot | Don't store the mutable `User` object (or a shallow copy, which drops methods such as `getIdToken`) in React state; call SDK methods on `auth.currentUser` |
| `key={user.uid}` | Resets user-scoped component state when the account changes |
| Route loaders | With React Router or TanStack Router, await `auth.authStateReady()` before reading `auth.currentUser` |

## Notes

- Source: https://firebase.google.com/docs/auth/web/get-started-react (retrieved 2026-12-23)
- Conditional rendering and client-side route guards control navigation only. Protect data with [Firebase Security Rules](https://firebase.google.com/docs/rules) or by [verifying ID tokens](./admin-verify-id-tokens.md) on your server.
- `onAuthStateChanged` fires only on sign-in and sign-out, and `onIdTokenChanged` does not fire after `updateProfile()`. Update React state yourself after profile changes; if the app depends on custom claims, switch to `onIdTokenChanged` and read claims with `getIdTokenResult()`.
- After sign-in and sign-out with a router, navigate or revalidate routes, because `authStateReady()` only waits for the initial state.
- The `auth/invalid-credential` error message works with email enumeration protection, which is enabled by default in new projects.
- The commands install the latest `firebase-tools` and Vite template; the versions this skill was verified against are listed in the skill's `SKILL.md`.
- Firebase automatically authorizes the default `web.app` and `firebaseapp.com` domains.
- Adapted: the official sign-up / sign-in and sign-out handlers log the whole error object, which can carry account data or credentials; only `err.code` is logged.

## Related

- [Get started (Web)](./web-start.md)
- [Password-based accounts](./web-password-auth.md)
- [Configure providers with the CLI](./configure-providers-cli.md)
