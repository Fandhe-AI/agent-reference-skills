---
source: https://firebase.google.com/docs/crashlytics/web/get-started
---

# Get started with Crashlytics on web

Enable Crashlytics (preview) for a web app, capture errors in your framework, set the app version, and force a test error.

## Signature / Usage

### Enable and install

```bash
firebase crashlytics:setup \
  --app FIREBASE_APP_ID \
  --project PROJECT_ID
```

```bash
npm install firebase
```

Shared initialization:

```typescript
// src/lib/firebase.ts
import { initializeApp, getApps, getApp } from '@firebase/app';

const firebaseConfig = {
  apiKey: "API_KEY",
  authDomain: "AUTH_DOMAIN",
  projectId: "PROJECT_ID",
  storageBucket: "STORAGE_BUCKET",
  messagingSenderId: "MESSAGING_SENDER_ID",
  appId: "FIREBASE_APP_ID"
};

// Guarantee singleton initialization across renders or module refreshes
export const app = getApps().length === 0
  ? initializeApp(firebaseConfig)
  : getApp();
```

### Next.js

Version 15.3 or later:

```typescript
// src/instrumentation-client.ts
import { getCrashlytics } from '@firebase/crashlytics';
import { app } from './lib/firebase'; // Shared initialization script

getCrashlytics(app);
```

Earlier versions: a Client Component that wraps the children of the root layout.

```tsx
// src/components/CrashlyticsProvider.tsx
'use client';

import React from 'react';
import { FirebaseCrashlytics } from '@firebase/crashlytics/react';
import { app } from '../lib/firebase'; // Shared initialization script

export function CrashlyticsProvider({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <>
      <FirebaseCrashlytics firebaseApp={app} />
      {children}
    </>
  );
}
```

### React

Without React Router:

```tsx
// src/App.tsx
import React from 'react';
import { FirebaseCrashlytics } from '@firebase/crashlytics/react';
import { app } from './lib/firebase'; // Shared initialization script

export default function App() {
  return (
    <>
      <FirebaseCrashlytics firebaseApp={app} />
      {/* Your app components */}
    </>
  );
}
```

With React Router 6 or later, `CrashlyticsRoutes` replaces `Routes`:

```tsx
// src/App.tsx
import React from 'react';
import { BrowserRouter, Route } from 'react-router-dom';
import { CrashlyticsRoutes } from '@firebase/crashlytics/react-router';
import { app } from './lib/firebase'; // Shared initialization script
import Home from './pages/Home';
import Profile from './pages/Profile';
import Product from './pages/Product';

export default function App() {
  return (
    <BrowserRouter>
      <CrashlyticsRoutes firebaseApp={app}>
        <Route path="/" element={<Home />} />
        <Route path="/profile/:userId" element={<Profile />} />
        <Route path="/product/:productId/details" element={<Product />} />
      </CrashlyticsRoutes>
    </BrowserRouter>
  );
}
```

### TanStack Router

```typescript
import { recordError, getCrashlytics } from '@firebase/crashlytics';
import { app } from './lib/firebase'; // Shared initialization script

import { createRouter } from '@tanstack/react-router';
import { routeTree } from './routeTree.gen';

const crashlytics = getCrashlytics(app);

const router = createRouter({
  routeTree,
  defaultOnCatch: (error, errorInfo) => {
    recordError(crashlytics, error, errorInfo);
  },
});
```

### Angular

```typescript
// src/app/app.config.ts
import { ApplicationConfig } from '@angular/core';
import { provideRouter } from '@angular/router';
import { provideCrashlytics } from '@firebase/crashlytics/angular';
import { app } from '../lib/firebase'; // Shared initialization script
import { routes } from './app.routes';

export const appConfig: ApplicationConfig = {
  providers: [
    provideRouter(routes),
    provideCrashlytics(() => app)
  ]
};
```

### Set the app version at build time

Next.js:

```typescript
// next.config.ts
import { execSync } from 'node:child_process';
import type { NextConfig } from 'next';

const getAppVersion = () => {
  try {
    // Replace with your app version logic
    return execSync('git rev-parse HEAD').toString().trim();
  } catch {
    // Version may not be available in some build environments
    return 'unknown';
  }
};

const nextConfig: NextConfig = {
  env: {
    NEXT_PUBLIC_CRASHLYTICS_APP_VERSION: getAppVersion(),
  },
  // ... rest of your Next.js configuration
};

export default nextConfig;
```

Vite:

```typescript
// vite.config.ts
import { execSync } from 'node:child_process';
import { defineConfig } from 'vite';

const getAppVersion = () => {
  try {
    // Replace with your app version logic
    return execSync('git rev-parse HEAD').toString().trim();
  } catch {
    // Version may not be available in some build environments
    return 'unknown';
  }
};

export default defineConfig({
  define: {
    'process.env.CRASHLYTICS_APP_VERSION': JSON.stringify(getAppVersion()),
  },
  // ... rest of your Vite configuration
});
```

Angular 17 or later with the `application` builder:

```bash
ng build --define process.env.CRASHLYTICS_APP_VERSION="\"$(git rev-parse HEAD 2>/dev/null || echo unknown)\""
```

### Force a test error

```typescript
// Trigger an unhandled exception on button click or route load
function handleTestCrash() {
  throw new Error("Crashlytics Web SDK Test Unhandled Error!");
}
```

## Options / Props

| `CrashlyticsOptions` | Description |
| --- | --- |
| `appVersion` | Version string of the build; takes precedence over the environment variables |
| `customAttributes` | Attributes sent with all errors; attributes of `recordError()` take precedence |
| `captureUnhandledErrors` | Capture `error` and `unhandledrejection` window events. Default `true` |
| `region` | Google Cloud region for the data. Default `global` |
| `endpointUrl` | Endpoint in OpenTelemetry format. Default: Firebase |
| `registerGlobalLoggerProvider` | Register the logger provider with the OpenTelemetry API. Default `false` |
| `features` | Experimental features such as `breadcrumbs()` |

| Entry point | Pass the options as |
| --- | --- |
| `getCrashlytics(app, options)` | Second argument |
| `<FirebaseCrashlytics>`, `<CrashlyticsRoutes>` | `crashlyticsOptions` prop |
| `provideCrashlytics(() => app, options)` | Second argument |

| Requirement | Details |
| --- | --- |
| Billing | Blaze plan. Cloud Logging and Cloud Storage are paid products with a no-cost tier |
| Permissions | Owner, or the roles for enabling APIs, checking API keys, and managing telemetry configuration (`roles/firebasetelemetryadmin.admin`) |
| CLI | Firebase CLI 15.35.0 or later. The console alternative is Crashlytics, Set up Crashlytics |

## Notes

- The setup command checks the billing plan, enables the required APIs, adds `clienttelemetry.googleapis.com` to a restricted API key, configures telemetry, and offers email alerts for new and regressed issues.
- Call `getCrashlytics()` with the same options everywhere. In `@firebase/crashlytics` 0.2.1 a later call with different or missing options throws `getCrashlytics() cannot be called with different options`. Export one shared instance if you pass options.
- Do not mix `firebase/...` and `@firebase/...` imports; two registries lead to `Component crashlytics has not been registered yet`. See [Troubleshooting](./troubleshooting.md).
- The official guide installs `firebase` but imports `@firebase/app` and `@firebase/crashlytics`, which are dependencies of it. Package managers that do not expose transitive dependencies need them installed directly. `firebase` 13.5.1 also exports `firebase/crashlytics`, `/react`, `/react-router`, `/angular`, and `/next-navigation`; the type definitions use those paths. Choose one style for the whole app.
- `<FirebaseCrashlytics>` captures only uncaught errors. Call `recordError()` in the error handler of a React error boundary.
- `CrashlyticsRoutes` and `provideCrashlytics()` report route templates such as `/profile/:userId` instead of the literal URL.
- `ng serve` has no `--define` flag; use `define` in the development configuration of `angular.json`, or `appVersion`. `vite dev` caches pre-bundled dependencies; run `vite --force` after a version change.
- Webpack: define the same key with `DefinePlugin`. Rollup: use `@rollup/plugin-replace`.
- The test error appears in the Issues table within a few minutes. If not, see [Test the implementation](./web-test-implementation.md).
- The React Router example is labeled `tsx` here because it contains JSX.
- Option names and defaults come from the `@firebase/crashlytics` 0.2.1 type definitions.
- Source: https://firebase.google.com/docs/crashlytics/web/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Readable stack traces](./web-get-deobfuscated-reports.md)
- [Customize crash reports](./customize-crash-reports.md)
- [Alerts](./alerts.md)
