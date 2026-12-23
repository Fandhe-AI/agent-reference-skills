---
source: https://firebase.google.com/docs/hosting/reserved-urls
---

# Reserved URLs

Hosting reserves URLs that begin with `/__`, available when deployed and on a local server. Loading the Firebase SDKs from them is a legacy workflow (namespaced or compat CDN SDK) that is not recommended for new apps; use the [modular SDK](https://firebase.google.com/docs/web/setup).

## Signature / Usage

### SDK scripts

The namespaced SDK is served from `/__/firebase/JS_SDK_VERSION/FIREBASE_SDK_NAME.js`. Load only the libraries that you use, `firebase-app.js` first:

```
<body>
  <!-- Insert these scripts at the bottom of the HTML, but before you use any Firebase services -->
  <!-- Firebase App (the core Firebase SDK) is always required and must be listed first -->
  <script src="/__/firebase/8.10.1/firebase-app.js"></script>

  <!-- Add Firebase products that you want to use -->
  <script src="/__/firebase/8.10.1/firebase-auth.js"></script>
  <script src="/__/firebase/8.10.1/firebase-firestore.js"></script>
</body>
```

### SDK auto-configuration

The reserved namespace also provides the project's Firebase configuration, so one codebase can deploy to multiple projects. This script configures and initializes the SDK for the [active project](https://firebase.google.com/docs/cli#project_aliases):

```
<!-- Load the Firebase SDKs before loading this file -->
<script src="/__/firebase/init.js"></script>
```

The configuration is also available as JSON, if you initialize yourself:

```
fetch('/__/firebase/init.json').then(async response => {
  firebase.initializeApp(await response.json());
});
```

### Auth helpers

[Firebase Authentication](https://firebase.google.com/docs/auth) uses the reserved namespace to complete OAuth sign-in. With a [custom domain](./custom-domain.md) you can use it as the `authDomain`; see [best practices for `signInWithRedirect`](https://firebase.google.com/docs/auth/web/redirect-best-practices#update-authdomain).

### Service workers

Disable navigation fallbacks for the `/__` namespace in Progressive Web Apps. With `sw-precache`:

```
{
  navigateFallbackWhitelist: [/^(?!\/__).*/]
}
```

In general, do not intercept requests to the double-underscore namespace in your service worker.

## Options / Props

Libraries at `/__/firebase/8.10.1/<file>`:

| Product | File |
|---|---|
| Core (required) | `firebase-app.js` |
| Analytics | `firebase-analytics.js` |
| App Check | `firebase-app-check.js` |
| Authentication | `firebase-auth.js` |
| Cloud Firestore | `firebase-firestore.js` |
| Cloud Functions | `firebase-functions.js` |
| Firebase installations | `firebase-installations.js` |
| Cloud Messaging | `firebase-messaging.js` |
| Cloud Storage | `firebase-storage.js` |
| Performance Monitoring (beta) | `firebase-performance.js` |
| Realtime Database | `firebase-database.js` |
| Remote Config (beta) | `firebase-remote-config.js` |
| Entire SDK | `firebase.js` |

## Notes

- Version `8.10.1` is the last namespaced SDK line shown by the official page; current modular apps install `firebase` from npm instead.
- [`sw-precache`](https://github.com/GoogleChrome/sw-precache) is an old library; with another service worker tool, apply the same `/__` exclusion.
- The configuration returned by these URLs is public app configuration, not a secret; protect data with Security Rules and App Check.
- Source: https://firebase.google.com/docs/hosting/reserved-urls (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Configure hosting behavior](./full-config.md)
- [Connect a custom domain](./custom-domain.md)
