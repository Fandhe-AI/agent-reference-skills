---
source: https://firebase.google.com/docs/rules/unit-tests
---

# Unit test Security Rules

`@firebase/rules-unit-testing` runs tests against the local emulators, mocks `auth`, and never touches production.

## Signature / Usage

```javascript
import {
  assertFails,
  assertSucceeds,
  initializeTestEnvironment
} from "@firebase/rules-unit-testing"

// Use `const { ... } = require("@firebase/rules-unit-testing")` if imports are not supported
// Or we suggest `const testing = require("@firebase/rules-unit-testing")` if necessary.
```

Adapted (not in the official docs): the `node:fs` import is added.

```javascript
import fs from "node:fs";

let testEnv = await initializeTestEnvironment({
  projectId: "demo-project-1234",
  firestore: {
    rules: fs.readFileSync("firestore.rules", "utf8"),
  },
});
```

A signed-in context:

Adapted (not in the official docs): the `setDoc` call is rewritten to take a document reference made with `doc()`, and the `{ ... }` placeholders are written as comments.

```javascript
// Assuming a Firestore app and the Firestore emulator for this example
import { doc, setDoc } from "firebase/firestore";

const alice = testEnv.authenticatedContext("alice", { /* ... */ });
// Use the Firestore instance associated with this context
await assertSucceeds(setDoc(doc(alice.firestore(), '/users/alice'), { /* ... */ }));
```

A signed-out context with Cloud Storage:

```javascript
// Assuming a Cloud Storage app and the Storage emulator for this example
import { getStorage, ref, deleteObject } from "firebase/storage";

const alice = testEnv.unauthenticatedContext();

// Use the Cloud Storage instance associated with this context
const desertRef = ref(alice.storage(), 'images/desert.jpg');
await assertSucceeds(deleteObject(desertRef));
```

## Options / Props

| API | Purpose |
| --- | --- |
| `initializeTestEnvironment(config)` | Creates the test environment; emulators must be running |
| `authenticatedContext(user_id, tokenOptions?)` | Context behaving as a signed-in user with mock claims |
| `unauthenticatedContext()` | Context without a token |
| `withSecurityRulesDisabled(callback)` | Set up data while bypassing rules |
| `cleanup()` | Destroys contexts; does not change emulator state |
| `assertSucceeds(promise)` / `assertFails(promise)` | Assert the operation passes or is rejected |
| `clearFirestore()` / `clearDatabase()` / `clearStorage()` | Delete the emulator data of the configured project |
| `firestore(settings?)` / `database(databaseURL?)` / `storage(bucketUrl?)` | SDK instances of a context; `storage` accepts a `gs://` URL |

## Notes

- `@firebase/rules-unit-testing` 6.0.0 requires Node.js `>=24.12.0` and peer `firebase` `^13.0.0`.
- Adapted: the official setup example calls `fs.readFileSync` without importing `fs`.
- Adapted: the official `setDoc(alice.firestore().doc(...), ...)` call has misplaced arguments; the modular form is `setDoc(doc(firestore, path), data)`.
- Without `firestore.rules` / `storage.rules` in `firebase.json` and without loading rules, the emulators treat projects as open.
- A new Realtime Database emulator instance starts closed to non-admin users. The emulator applies Spark limits (100 concurrent connections) and accepts `"owner"` as an admin token.
- Emulator data persists between test runs; clear it between tests. Timeouts or `ECONNREFUSED` mean the emulator is not running.
- The Realtime Database emulator REST URL is `http://localhost:9000/path/to/my/data.json?ns=<database_name>`.
- The page also documents the version 8 testing API (`initializeTestApp` and related). Version 6.0.0 does not export it, so it is not included here.
- The official text writes `authenticatedContext({ user_id, tokenOptions })` and types `database()` with a Firestore settings argument; the signatures above follow the 6.0.0 type declarations.
- Source: https://www.npmjs.com/package/@firebase/rules-unit-testing/v/6.0.0 (signatures and requirements, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/rules/unit-tests (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Test rules with the emulator](../firestore/security-test-rules-emulator.md)
- [Emulator setup](./emulator-setup.md)
- [Emulator reports](./emulator-reports.md)
