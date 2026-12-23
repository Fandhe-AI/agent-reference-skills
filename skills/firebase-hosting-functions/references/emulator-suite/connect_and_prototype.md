---
source: https://firebase.google.com/docs/emulator-suite/connect_and_prototype
---

# Connect your app and prototype

The workflow is: prototype in the Emulator Suite UI, connect the app to the emulators, then automate tests.

## Signature / Usage

Install the CLI and initialize the project, selecting Cloud Functions and Cloud Firestore or Realtime Database:

Adapted (not in the official docs): the official page pipes a remote script into a shell; the npm installation from the CLI documentation is used instead.
```bash
npm install -g firebase-tools
```

```bash
firebase init
```

```bash
firebase emulators:start
```

A sample function that uppercases new messages (`functions/index.js`):

Adapted (not in the official docs): `original` is checked to be a string before it is converted.
```javascript
  const functions = require('firebase-functions/v1');

  exports.makeUppercase = functions.firestore.document('/messages/{documentId}')
      .onCreate((snap, context) => {
        const original = snap.data().original;
        if (typeof original !== 'string') {
          return null;
        }
        console.log('Uppercasing', context.params.documentId, original);
        const uppercase = original.toUpperCase();
        return snap.ref.set({uppercase}, {merge: true});
      });
```

Open `http://localhost:4000` (the default UI port). Under **Firestore > Data**, create a document in `messages` with `original: "test"`; `uppercase` appears. Inspect Rules evaluations under **Firestore > Requests** and errors under **Logs**.

Connect the web app (modular API).

Adapted (not in the official docs): the emulator is used only on `localhost`, so that a deployed app does not connect to it.

```javascript
import { getFirestore, connectFirestoreEmulator } from "firebase/firestore";

// firebaseApps previously initialized using initializeApp()
const db = getFirestore();
if (location.hostname === "localhost") {
  connectFirestoreEmulator(db, '127.0.0.1', 8080);
}
```

Namespaced API:

```javascript
// Firebase previously initialized using firebase.initializeApp().
var db = firebase.firestore();
if (location.hostname === "localhost") {
  db.useEmulator("127.0.0.1", 8080);
}
```

Automate tests, starting and stopping the emulators around a script:

```bash
firebase emulators:exec "./testdir/test.sh"
```

## Notes

- The sample uses the 1st gen API (`firebase-functions/v1`). For 2nd gen triggers see [Firestore events](../functions/firestore-events.md).
- Install the CLI and SDKs first. Writes to production databases do not trigger local functions.
- The Firestore emulator clears data on shutdown, but the SDK offline cache is not cleared; persistence is off by default in the Web SDK.
- The npm installation command follows the [CLI documentation](https://firebase.google.com/docs/cli).
- Adapted: the official modular example does not check where the app runs. The `location.hostname` check is the one that the official namespaced Firestore example uses.
- Adapted: `makeUppercase` returns early when `original` is not a string, because `toUpperCase()` throws on a missing or non-string field.
- Source: https://firebase.google.com/docs/emulator-suite/connect_and_prototype (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Connect the Cloud Firestore emulator](./connect_firestore.md)
- [Connect the Authentication emulator](./connect_auth.md)
- [Run functions locally](../functions/local-emulator.md)
