---
source: https://firebase.google.com/docs/firestore/security/test-rules-emulator
---

# Test Security Rules with the emulator

The Firestore emulator runs unit tests of Security Rules locally. Server client libraries bypass rules (they use Application Default Credentials), so restrict them with IAM.

## Signature / Usage

Install and start the emulator (`firebase-tools`):

```bash
firebase setup:emulators:firestore
```

```bash
firebase init
```

```bash
firebase emulators:start --only firestore
```

Run a test script and shut the emulator down afterwards:

```bash
firebase emulators:exec --only firestore "./my-test-script.sh"
```

Change the port in `firebase.json`:

```
{
  // ...
  "emulators": {
    "firestore": {
      "port": "YOUR_PORT"
    }
  }
}
```

Import the testing library (`@firebase/rules-unit-testing`):

```javascript
import {
  assertFails,
  assertSucceeds,
  initializeTestEnvironment
} from "@firebase/rules-unit-testing"

// Use `const { ... } = require("@firebase/rules-unit-testing")` if imports are not supported
// Or we suggest `const testing = require("@firebase/rules-unit-testing")` if necessary.
```

Create the environment:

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

Act as a signed-in user:

Adapted (not in the official docs): the `setDoc` call is rewritten to take a document reference made with `doc()`, and the `{ ... }` placeholders are written as comments.

```javascript
// Assuming a Firestore app and the Firestore emulator for this example
import { doc, setDoc } from "firebase/firestore";

const alice = testEnv.authenticatedContext("alice", { /* ... */ });
// Use the Firestore instance associated with this context
await assertSucceeds(setDoc(doc(alice.firestore(), '/users/alice'), { /* ... */ }));
```

Assertions:

Adapted (not in the official docs): the parentheses and `doc()` argument of the official `setDoc` calls are fixed, and the `{ ... }` placeholders are written as comments.

```javascript
await assertSucceeds(setDoc(doc(alice.firestore(), '/users/alice'), { /* ... */ }));
await assertFails(setDoc(doc(alice.firestore(), '/users/bob'), { /* ... */ }));
```

## Options / Props

| API | Purpose |
| --- | --- |
| `initializeTestEnvironment(config)` | Create a `RulesTestEnvironment` (project ID, emulator settings); emulators must be running |
| `authenticatedContext(user_id, tokenOptions?)` | Context that behaves like a signed-in user with mock token claims |
| `unauthenticatedContext()` | Context with no Auth token |
| `withSecurityRulesDisabled(callback)` | Run setup code that bypasses rules; context is destroyed when the promise settles |
| `clearFirestore()` | Delete data of the configured `projectId` |
| `cleanup()` | Destroy contexts; does not change emulator state |
| `RulesTestContext.firestore(settings?)` | JS client SDK instance (modular or compat) |
| `assertSucceeds(promise)` / `assertFails(promise)` | Assert the operation passes or is rejected by rules |

## Notes

- Adapted: the official environment example calls `fs.readFileSync()` without importing `fs`.
- Adapted: the official `setDoc(alice.firestore(), '/users/alice')` and `setDoc(alice.firestore().doc(...), ...)` calls have misplaced parentheses or arguments. The modular form is `setDoc(doc(firestore, path), data)`, and the 6.0.0 type comments use `doc(alice.firestore(), path)`.
- The official heading writes `authenticatedContext({ user_id, tokenOptions })`; in `@firebase/rules-unit-testing` 6.0.0 the signature is `authenticatedContext(user_id: string, tokenOptions?: TokenOptions)`, used above.
- Data persists between test runs on one emulator process; clear it between tests (`clearFirestore()`; the official note mentions `clearFirestoreData`, which 6.0.0 does not export) or use unique project IDs / collections.
- Rules come from `firestore.rules` in `firebase.json`; without a rules file or `loadFirestoreRules`, the emulator treats projects as open.
- The emulator also accepts production Auth tokens from client SDKs. Only `@firebase/rules-unit-testing` can mock `auth` in rules.
- A `demo-*` project ID is strongly recommended, especially for unit testing (6.0.0 type documentation).
- Coverage report: `http://localhost:8080/emulator/v1/projects/<project_id>:ruleCoverage.html` (raw JSON without `.html`). The Emulator UI shows request evaluation traces.
- Differences from production: projects need not be created; the normal Auth flow is not used (the official text mentions `initializeTestApp()` with an `auth` field, which 6.0.0 does not export; use `authenticatedContext`).
- Flaky tests: check that asynchronous setup and assertions are awaited. `ECONNREFUSED` or timeouts: the emulator is not running.
- Source: https://firebase.google.com/docs/firestore/security/test-rules-emulator (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Fix insecure rules](./security-insecure-rules.md)
