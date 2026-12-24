---
source: https://firebase.google.com/docs/functions/callable
---

# Callable Function for Signed-In Users

A web app calls a function that checks the user and the input, then writes to the Realtime Database.

## Signature / Usage

### 1. Function (`functions/index.js`)

Adapted (not in the official docs): the official snippets are combined into one file. The user is checked before the input, the error code is `unauthenticated`, the length is limited, and the external sanitizer is left out.

```javascript
const {onCall, HttpsError} = require("firebase-functions/https");
const {logger} = require("firebase-functions");
const {initializeApp} = require("firebase-admin/app");
const {getDatabase} = require("firebase-admin/database");

initializeApp();

// Example limit.
const MAX_LENGTH = 1000;

exports.addmessage = onCall(async (request) => {
  // Checking that the user is authenticated.
  if (!request.auth) {
    throw new HttpsError("unauthenticated", "Sign in first.");
  }
  const text = request.data?.text;
  if (typeof text !== "string" || text.length === 0 || text.length > MAX_LENGTH) {
    throw new HttpsError("invalid-argument", "Send a text of 1 to 1000 characters.");
  }

  await getDatabase().ref("/messages").push({text, uid: request.auth.uid});
  logger.info("New Message written");
  return {text};
});
```

### 2. Web app

Adapted (not in the official docs): the emulator is used only on `localhost`.

```javascript
import { initializeApp } from "firebase/app";
import { getFunctions, httpsCallable, connectFunctionsEmulator } from "firebase/functions";

// TODO: Replace the following with your app's Firebase configuration
const app = initializeApp({
  //...
});
const functions = getFunctions(app);
if (location.hostname === "localhost") {
  connectFunctionsEmulator(functions, "127.0.0.1", 5001);
}

const addMessage = httpsCallable(functions, "addmessage");

export async function sendMessage(text) {
  try {
    const result = await addMessage({ text });
    return result.data.text;
  } catch (error) {
    // For example functions/unauthenticated or functions/invalid-argument
    console.error(error.code, error.message);
    return null;
  }
}
```

### 3. Run and deploy

```bash
firebase emulators:start --only functions,database,auth
firebase deploy --only functions:addmessage
```

## Notes

- The function uses the Admin SDK, so Security Rules do not protect this write. The checks in the function are the only protection.
- Show the text with `textContent`, not `innerHTML`, because users write it.
- On `localhost`, connect [Authentication to its emulator](../references/emulator-suite/connect_auth.md) too. The functions emulator reads the ID token without checking its signature, so a local test does not prove that the check of the token works.
- To reject calls with a missing or invalid App Check token, add [App Check](https://firebase.google.com/docs/app-check/cloud-functions) and set `enforceAppCheck: true`; it does not eliminate all abuse.
- Source: https://firebase.google.com/docs/functions/callable (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Call functions from your app](../references/functions/callable.md)
- [Connect the functions emulator](../references/emulator-suite/connect_functions.md)
