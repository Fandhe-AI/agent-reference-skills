---
source: https://firebase.google.com/docs/functions/get-started
---

# Firestore Trigger, Tested with the Emulators

A function reacts to new documents. A script checks it against the emulators, on your computer and in CI.

## Signature / Usage

### 1. Function (`functions/index.js`)

Adapted (not in the official docs): only the trigger of the official sample, with a check of the type.

```javascript
const {onDocumentCreated} = require("firebase-functions/firestore");

exports.makeuppercase = onDocumentCreated("/messages/{documentId}", (event) => {
  // Grab the current value of what was written to Firestore.
  const original = event.data?.data().original;
  if (typeof original !== "string") {
    return null;
  }
  // You must return a Promise when performing
  // asynchronous tasks inside a function
  return event.data.ref.set({uppercase: original.toUpperCase()}, {merge: true});
});
```

### 2. Test script (`functions/check.js`)

Adapted (not in the official docs): a test that writes a document and waits for the result.

```javascript
const {initializeApp} = require("firebase-admin/app");
const {getFirestore} = require("firebase-admin/firestore");

if (!process.env.FIRESTORE_EMULATOR_HOST) {
  throw new Error("Run this script with firebase emulators:exec.");
}
initializeApp({projectId: process.env.GCLOUD_PROJECT});

async function main() {
  const ref = await getFirestore().collection("messages").add({original: "hello"});
  for (let i = 0; i < 20; i++) {
    const uppercase = (await ref.get()).data()?.uppercase;
    if (uppercase === "HELLO") return;
    await new Promise((resolve) => setTimeout(resolve, 500));
  }
  throw new Error("The function did not write the field uppercase.");
}

main().then(() => process.exit(0), (error) => {
  console.error(error);
  process.exit(1);
});
```

### 3. Run

```bash
firebase emulators:exec --project demo-test --only functions,firestore "node functions/check.js"
```

## Notes

- A project ID that starts with `demo-` has no real resources, so the test cannot change production data.
- The script stops if `FIRESTORE_EMULATOR_HOST` is not set. `emulators:exec` sets it.
- The trigger uses `onDocumentCreated`, so its own write does not start it again. With `onDocumentWritten`, check that the value changed, or the function runs in a loop.
- The Firestore emulator needs a Java JDK.
- Source: https://firebase.google.com/docs/functions/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Firestore events](../references/functions/firestore-events.md)
- [Install and configure the emulators](../references/emulator-suite/install_and_configure.md)
- [Unit testing](../references/functions/unit-testing.md)
