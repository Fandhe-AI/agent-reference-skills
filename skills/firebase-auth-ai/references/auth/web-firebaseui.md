---
source: https://firebase.google.com/docs/auth/web/firebaseui
---

# FirebaseUI for Web

Libraries built on the Firebase Authentication JavaScript SDK that provide ready-made, composable authentication screens, forms, and buttons for React, Shadcn, and Angular, including email, email link, phone, OAuth, and multi-factor flows.

## Signature / Usage

Enable **Authentication** in the console, enable each provider you want under **Sign-in method**, then install the packages.

```bash
npm install firebase
```

```typescript
import { initializeApp } from 'firebase/app';

const app = initializeApp({
  /* your Firebase config */
});
```

React (without shadcn/ui):

```bash
npm install @firebase-oss/ui-react @firebase-oss/ui-styles
```

Shadcn: add the registry to `components.json`, then add the components you want; this installs the React FirebaseUI dependencies.

```json
{
  "registries": {
    "@firebase": "https://firebaseopensource.com/r/{name}.json"
  }
}
```

```bash
npx shadcn@latest add @firebase/sign-in-auth-screen @firebase/google-sign-in-button
```

Angular:

```bash
npm install @angular/fire @firebase-oss/ui-angular @firebase-oss/ui-core @firebase-oss/ui-styles
```

### Initialize

React and Shadcn use the same provider setup:

```tsx
import { initializeApp } from 'firebase/app';
import { initializeUI } from '@firebase-oss/ui-core';
import { FirebaseUIProvider } from '@firebase-oss/ui-react';

const app = initializeApp({
  /* your Firebase config */
});

const ui = initializeUI({
  app,
});

export function AppProviders({ children }: { children: React.ReactNode }) {
  return <FirebaseUIProvider ui={ui}>{children}</FirebaseUIProvider>;
}
```

Angular uses providers:

```typescript
import { type ApplicationConfig } from '@angular/core';
import { provideFirebaseApp, initializeApp } from '@angular/fire/app';
import { provideFirebaseUI } from '@firebase-oss/ui-angular';
import { initializeUI } from '@firebase-oss/ui-core';

export const appConfig: ApplicationConfig = {
  providers: [
    provideFirebaseApp(() =>
      initializeApp({
        /* your Firebase config */
      }),
    ),
    provideFirebaseUI((apps) =>
      initializeUI({
        app: apps[0],
      }),
    ),
  ],
};
```

### Styles

With Tailwind (React or Angular):

```css
@import 'tailwindcss';
@import '@firebase-oss/ui-styles/tailwind';
```

Otherwise:

```css
@import '@firebase-oss/ui-styles/dist.min.css';
```

The shadcn components use your existing shadcn styles, so you typically don't import this CSS with them.

### Sign in and sign out

Render a screen and handle success in its callback (React) or output (Angular). With Shadcn, import the component from your app (`@/components/sign-in-auth-screen`) instead of the package.

Adapted (not in the official docs): reassembled from the official page, which renders this example broken.

```tsx
import { SignInAuthScreen } from '@firebase-oss/ui-react';
import { useNavigate } from 'react-router';

export function SignInPage() {
  const navigate = useNavigate();

  return (
    <SignInAuthScreen
      onSignIn={() => {
        navigate('/dashboard');
      }}
    />
  );
}
```

```typescript
import { getAuth, signOut } from 'firebase/auth';

const auth = getAuth(app);
await signOut(auth);
```

### OAuth providers

```tsx
import {
  GitHubSignInButton,
  GoogleSignInButton,
  OAuthScreen,
} from '@firebase-oss/ui-react';

export function OAuthPage() {
  return (
    <OAuthScreen>
      <GoogleSignInButton />
      <GitHubSignInButton />
    </OAuthScreen>
  );
}
```

Angular uses `fui-oauth-screen` with `fui-*-sign-in-button` elements.

### Behaviors

Shared configuration goes in `behaviors` passed to `initializeUI(...)`. Popup is the default; configure redirect explicitly (see [the redirect best practices](./web-redirect-best-practices.md)):

```typescript
import { initializeUI, providerRedirectStrategy } from '@firebase-oss/ui-core';

const ui = initializeUI({
  app,
  behaviors: [providerRedirectStrategy()],
});
```

Phone sign-in options:

```typescript
import {
  countryCodes,
  initializeUI,
  recaptchaVerification,
} from '@firebase-oss/ui-core';

const ui = initializeUI({
  app,
  behaviors: [
    countryCodes({
      allowedCountries: ['GB', 'US', 'FR'],
      defaultCountry: 'GB',
    }),
    recaptchaVerification({
      size: 'compact',
      theme: 'light',
    }),
  ],
});
```

Upgrade anonymous users and merge their data:

```typescript
import {
  autoUpgradeAnonymousUsers,
  initializeUI,
} from '@firebase-oss/ui-core';

const ui = initializeUI({
  app,
  behaviors: [
    autoUpgradeAnonymousUsers({
      async onUpgrade(ui, oldUserId, credential) {
        // Migrate or merge user data here if needed.
      },
    }),
  ],
});
```

```typescript
import { initializeUI, requireDisplayName } from '@firebase-oss/ui-core';

const ui = initializeUI({
  app,
  behaviors: [requireDisplayName()],
});
```

Google One Tap (enable Google sign-in and copy the web client ID from its provider settings):

```typescript
import { initializeUI, oneTapSignIn } from '@firebase-oss/ui-core';

const ui = initializeUI({
  app,
  behaviors: [
    oneTapSignIn({
      clientId: 'YOUR_GOOGLE_WEB_CLIENT_ID',
      autoSelect: false,
      cancelOnTapOutside: false,
    }),
  ],
});
```

### Email link completion

```typescript
import { completeEmailLinkSignIn } from '@firebase-oss/ui-core';

await completeEmailLinkSignIn(ui, window.location.href);
```

### Policies and translations

Adapted (not in the official docs): reassembled from the official page, which renders this example broken.

```tsx
import { FirebaseUIProvider } from '@firebase-oss/ui-react';

<FirebaseUIProvider
  ui={ui}
  policies={{
    termsOfServiceUrl: 'https://example.com/terms',
    privacyPolicyUrl: 'https://example.com/privacy',
  }}
>
  {children}
</FirebaseUIProvider>;
```

Angular uses `provideFirebaseUIPolicies` from `@firebase-oss/ui-angular` with the same two URLs.

```typescript
import { initializeUI } from '@firebase-oss/ui-core';
import { registerLocale } from '@firebase-oss/ui-translations';

const enUsCustom = registerLocale('en-US', {
  labels: {
    signIn: 'Continue',
  },
});

const ui = initializeUI({
  app,
  locale: enUsCustom,
});
```

## Options / Props

| Flow | React | Angular |
| --- | --- | --- |
| Email and password | `SignInAuthScreen`, `SignUpAuthScreen` | `fui-sign-in-auth-screen`, `fui-sign-up-auth-screen` |
| Email link | `EmailLinkAuthScreen` | `fui-email-link-auth-screen` |
| OAuth | `OAuthScreen` with `GoogleSignInButton`, `AppleSignInButton`, `FacebookSignInButton`, `GitHubSignInButton`, `MicrosoftSignInButton`, `TwitterSignInButton` | `fui-oauth-screen` with `fui-google-sign-in-button` and the other `fui-*-sign-in-button` elements |
| Phone | `PhoneAuthScreen`, `PhoneAuthForm` | `fui-phone-auth-screen` |

## Notes

- Source: https://firebase.google.com/docs/auth/web/firebaseui (retrieved 2026-12-23)
- Email link sign-in needs both **Email/Password** and **Email link (passwordless sign-in)** enabled. Phone and OAuth need your app's domain in **Authorized domains**.
- The package versions are not covered by the version pins of this skill; check the [FirebaseUI repository](https://github.com/firebase/firebaseui-web) for the API of the version you install. `shadcn@latest` is used as written in the official page.
- Migrating from FirebaseUI v6 or earlier: read the [migration guide](https://github.com/firebase/firebaseui-web/blob/main/MIGRATION.md).
- Theming is done with CSS variable overrides ([theming](https://github.com/firebase/firebaseui-web#theming)).
- `YOUR_GOOGLE_WEB_CLIENT_ID` and the Firebase config are placeholders.
- Adapted: the official page's React sign-in and policy examples are rendered as broken Markdown; the code here is rebuilt from that text without changing its behavior.

## Related

- [Phone sign-in](./web-phone-auth.md)
- [Anonymous sign-in](./web-anonymous-auth.md)
- [Where to start](./where-to-start.md)
