---
source: https://firebase.google.com/docs/rules/unit-tests
---

# Security Rules: unit test

Tests the rules of the [owner data sample](./firestore-owner-data.md) against the Firestore emulator.

Adapted (not in the official docs): combines the official snippets into one complete file and adds the cases that must fail.

`rules.test.mjs`:

```js
import fs from "node:fs";
import { after, beforeEach, test } from "node:test";
import {
  assertFails,
  assertSucceeds,
  initializeTestEnvironment
} from "@firebase/rules-unit-testing";
import { doc, getDoc, setDoc, updateDoc } from "firebase/firestore";

const testEnv = await initializeTestEnvironment({
  projectId: "demo-project-1234",
  firestore: {
    rules: fs.readFileSync("firestore.rules", "utf8"),
  },
});

beforeEach(async () => {
  await testEnv.clearFirestore();
  await testEnv.withSecurityRulesDisabled(async (context) => {
    await setDoc(doc(context.firestore(), "carts/c1"), { ownerUID: "alice", item: "pen" });
  });
});
after(() => testEnv.cleanup());

test("the owner can read and create a cart", async () => {
  const db = testEnv.authenticatedContext("alice").firestore();
  await assertSucceeds(getDoc(doc(db, "carts/c1")));
  await assertSucceeds(setDoc(doc(db, "carts/c2"), { ownerUID: "alice", item: "ink" }));
});

test("other users and signed-out users are rejected", async () => {
  const bob = testEnv.authenticatedContext("bob").firestore();
  const guest = testEnv.unauthenticatedContext().firestore();
  await assertFails(getDoc(doc(bob, "carts/c1")));
  await assertFails(setDoc(doc(bob, "carts/c3"), { ownerUID: "alice", item: "ink" }));
  await assertFails(getDoc(doc(guest, "carts/c1")));
});

test("the owner cannot give the cart to another user", async () => {
  const db = testEnv.authenticatedContext("alice").firestore();
  await assertFails(updateDoc(doc(db, "carts/c1"), { ownerUID: "bob" }));
});
```

Run it with the emulator:

```bash
firebase emulators:exec --only firestore --project demo-project-1234 "node --test rules.test.mjs"
```

## Notes

- A project ID that starts with `demo-` cannot reach a real project.
- `@firebase/rules-unit-testing` 6.0.0 needs Node.js 24.12 or later and `firebase` 13. The Firestore emulator needs Java.
- Source: https://www.npmjs.com/package/@firebase/rules-unit-testing/v/6.0.0 (signatures and requirements, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/firestore/security/test-rules-emulator (emulators:exec, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/rules/unit-tests (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Unit tests](../references/rules/unit-tests.md)
- [Emulator reports](../references/rules/emulator-reports.md)
