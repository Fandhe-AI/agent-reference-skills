---
source: https://firebase.google.com/docs/firestore/client/libraries
---

# Client libraries, samples and integrations

Firestore offers mobile / web SDKs and server client libraries. HTTP and RPC calls are possible, but the client libraries implement best practices for you.

## Signature / Usage

Web SDK initialization. Snippet taken from <https://firebase.google.com/docs/firestore/quickstart>.

```javascript
import { initializeApp } from "firebase/app";
import { getFirestore } from "firebase/firestore";

// TODO: Replace the following with your app's Firebase project configuration
// See: https://support.google.com/firebase/answer/7015592
const firebaseConfig = {
    FIREBASE_CONFIGURATION
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);

// Initialize Cloud Firestore and get a reference to the service
const db = getFirestore(app);
```

Admin SDK (Node.js) initialization. Snippet taken from <https://firebase.google.com/docs/firestore/extend-with-functions-2nd-gen>.

```javascript
const { initializeApp } = require('firebase-admin/app');
const { getFirestore, Timestamp, FieldValue } = require('firebase-admin/firestore');

initializeApp();
const db = getFirestore();
```

### Server client libraries

- Available for C#, Go, Java, Node.js, PHP, Python and Ruby, as Firebase Admin SDKs or Google Cloud client libraries. Both provide the same Firestore features.
- The Admin SDKs bundle the Google Cloud client libraries for Firestore with other Firebase products (for example Auth and Cloud Messaging) and support Java, Python, Node.js and Go.
- Google Cloud client libraries support Java, Python, Node.js, Go, PHP, C# and Ruby.
- They create a privileged environment with full access: requests are not evaluated against Security Rules and are secured with IAM. Use them for administrative tasks or when you want an intermediary server between users and the database.

### Mobile and web SDKs

- Android, iOS and web. Combined with Security Rules and Firebase Auth they support serverless architectures where clients connect directly to the database.
- They support realtime updates and offline data persistence.
- Firestore Lite is an additional lightweight, REST-only SDK.

### Sample app

The [friendlyeats-web](https://firebaseopensource.com/projects/firebase/friendlyeats-web/) sample builds a restaurant recommendation service with compound queries, client-side transactions, subcollections and offline persistence.

### Framework integrations

Implemented in partnership with the Cloud Firestore team:

| Library | Platforms | Notes |
| --- | --- | --- |
| [AngularFire](https://github.com/angular/angularfire2) | Web | Angular library; add data, query data and enable offline access |
| [React Native Firebase](https://rnfirebase.io/) | Android, Apple | Officially recommended React Native library; not covered by Firebase support |

## Notes

- This page merges three official pages (client libraries, web samples, library integrations). The latter two have no code.
- FirebaseUI (Android / iOS only) is out of scope here.
- Source: https://firebase.google.com/docs/firestore/client/libraries (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/firestore/client/samples-web (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/firestore/library-integrations (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Overview](./overview.md)
- [Add data](./manage-data-add-data.md)
