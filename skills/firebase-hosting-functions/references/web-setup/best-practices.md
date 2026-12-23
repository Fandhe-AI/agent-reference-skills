---
source: https://firebase.google.com/docs/web/best-practices
---

# Best practices and troubleshooting

Typical problems with the JavaScript SDK: mixed SDKs, mixed versions, service workers, and server-side rendering.

## Signature / Usage

### Find conflicting versions

```bash
npm ls firebase --all
```

Example output with a conflict:

```text
your-app@0.0.0
├── firebase@11.2.0
├─┬ @angular/fire@19.0.0
│ ├── firebase@11.2.0 deduped
│ └─┬ rxfire@6.1.0
│   └── firebase@10.14.1 deduped
└─┬ package-using-older-firebase@0.1.0
  └─── firebase@10.14.1
```

Update the package that needs the old version. If the lock file is inconsistent, delete `node_modules` and the lock file, and install again. This can also change the versions of other packages, so commit the lock file first and review the difference.

### Bundle a service worker

```bash
npx esbuild ./src/firebase-sw.js --bundle --minify --main-fields=webworker,browser,module,main,default --outfile=public/firebase-sw.js
```

### Service worker without a bundler

Adapted (not in the official docs): version 13.5.1 instead of 10.13.2, and a comment instead of `...` in the configuration.

```javascript
// Give the service worker access to Firebase Messaging.
importScripts('https://www.gstatic.com/firebasejs/13.5.1/firebase-app-compat.js');
importScripts('https://www.gstatic.com/firebasejs/13.5.1/firebase-messaging-compat.js');

// Initialize the Firebase app in the service worker by passing in
// your app's Firebase config object.
firebase.initializeApp({
  // ...
});

// Retrieve an instance of Firebase Messaging so that it can handle
// background messages.
const messaging = firebase.messaging();
```

## Options / Props

| Error or symptom | Cause | Fix |
| --- | --- | --- |
| `TypeError: Cannot read properties of undefined (reading 'getProvider')` | An app of `firebase-admin` is passed to a function of `firebase` | Use the functions of one SDK only |
| `Component data-connect has not been registered yet` | Several versions of `firebase` | Find them with `npm ls` |
| Service worker does not start, often without an error | It imports modules but is not bundled | Bundle it, or load the `compat` scripts |
| Features fail in server-side rendering | IndexedDB, sign-in windows, and App Check need a browser | [`FirebaseServerApp`](./ssr-apps.md) |

## Notes

- Types are not interchangeable either. For example, do not pass a `Timestamp` of `firebase/firestore` to the Admin SDK.
- Mixing `import` and `require` creates two instances of the SDK, which do not work together. Analyze the bundle to find them.
- Update all Firebase packages together. Automatic update tools sometimes change only some of them.
- Source: https://firebase.google.com/docs/web/best-practices (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Module bundling](./module-bundling.md)
- [Alternative ways to add the SDK](./alt-setup.md)
