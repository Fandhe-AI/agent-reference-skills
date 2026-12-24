---
source: https://firebase.google.com/docs/web/setup
---

# Add Firebase to a JavaScript project

Install the `firebase` package, initialize an app, and call a Firebase service. The SDK is for web apps and for clients of end users, such as Node.js desktop or IoT apps. For servers with administrative access, use the [Admin SDK](../admin-setup/setup.md).

## Signature / Usage

### 1. Register the app

Create a project in the [Firebase console](https://console.firebase.google.com/), or [add Firebase to a Google Cloud project](../projects/use-firebase-with-existing-cloud-project.md), then click the **Web** icon on the project overview page. The console shows the configuration object of the app.

The project ID **cannot be changed** after you create the project. Edit it during the creation if you want another one.

### 2. Install and initialize

```bash
npm install firebase
```

```javascript
import { initializeApp } from 'firebase/app';

// TODO: Replace the following with your app's Firebase configuration
const firebaseConfig = {
  //...
};

const app = initializeApp(firebaseConfig);
```

### 3. Use a service

```javascript
import { initializeApp } from 'firebase/app';
import { getFirestore, collection, getDocs } from 'firebase/firestore/lite';
// Follow this pattern to import other Firebase services
// import { } from 'firebase/<service>';

// TODO: Replace the following with your app's Firebase configuration
const firebaseConfig = {
  //...
};

const app = initializeApp(firebaseConfig);
const db = getFirestore(app);

// Get a list of cities from your database
async function getCities(db) {
  const citiesCol = collection(db, 'cities');
  const citySnapshot = await getDocs(citiesCol);
  const cityList = citySnapshot.docs.map(doc => doc.data());
  return cityList;
}
```

## Options / Props

| Service | Import |
| --- | --- |
| AI Logic | `firebase/ai` |
| Analytics | `firebase/analytics` |
| App Check | `firebase/app-check` |
| Authentication | `firebase/auth` |
| Cloud Firestore | `firebase/firestore`, `firebase/firestore/lite` |
| Cloud Functions | `firebase/functions` |
| Cloud Messaging | `firebase/messaging`, `firebase/messaging/sw` |
| Cloud Storage | `firebase/storage` |
| Crashlytics (preview) | `firebase/crashlytics` |
| Installations | `firebase/installations` |
| Performance Monitoring | `firebase/performance` |
| Realtime Database | `firebase/database` |
| Remote Config | `firebase/remote-config` |
| SQL Connect | `firebase/data-connect` |

## Notes

- The configuration object is not a secret, but it gives everyone the address of your backend. Protect the data with [Security Rules](https://firebase.google.com/docs/rules) and [App Check](https://firebase.google.com/docs/app-check) before you launch. The example can read `cities` only if the rules allow it.
- Use a [module bundler](./module-bundling.md) for production, so that unused code is removed. Frameworks such as Next.js and Angular already do it.
- For server-side rendering, use [`FirebaseServerApp`](./ssr-apps.md).
- To load the SDK without a bundler, see [alternative ways](./alt-setup.md).
- AI Logic was formerly `firebase/vertexai`, and SQL Connect was formerly called Firebase Data Connect.
- Before you launch, set [budget alerts](../projects/billing-budget-alerts.md) and use the [launch checklist](https://firebase.google.com/support/guides/launch-checklist).
- Source: https://firebase.google.com/docs/web/setup (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Understand Firebase for web](./learn-more.md)
- [Supported environments](./environments-js-sdk.md)
- [Upgrade to the modular API](./modular-upgrade.md)
