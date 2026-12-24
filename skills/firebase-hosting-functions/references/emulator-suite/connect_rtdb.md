---
source: https://firebase.google.com/docs/emulator-suite/connect_rtdb
---

# Connect the Realtime Database emulator

Use the Realtime Database emulator from the web SDK and the Admin SDK, clear and seed data between tests, and view Security Rules coverage.

## Signature / Usage

### Web SDK

```javascript
import { getDatabase, connectDatabaseEmulator } from "firebase/database";

const db = getDatabase();
if (location.hostname === "localhost") {
  // Point to the RTDB emulator running on localhost.
  connectDatabaseEmulator(db, "127.0.0.1", 9000);
}
```

```javascript
var db = firebase.database();
if (location.hostname === "localhost") {
  // Point to the RTDB emulator running on localhost.
  db.useEmulator("127.0.0.1", 9000);
}
```

### Admin SDK

The Admin SDK connects automatically when this variable is set (no `http://`):

```bash
export FIREBASE_DATABASE_EMULATOR_HOST="127.0.0.1:9000"
```

The Functions emulator sets it automatically. For a shared emulator elsewhere, pass the project ID that the CLI uses.

Adapted (not in the official docs): the namespaced `admin.initializeApp` is changed to the modular import.

```javascript
import { initializeApp } from "firebase-admin/app";

initializeApp({ projectId: "your-project-id" });
```

```bash
export GCLOUD_PROJECT="your-project-id"
```

### Clear the database between tests

> [!CAUTION]
> Writing `null` to the root deletes **all data** in the database that the SDK is connected to. Keep this code in test files only, and connect to the emulator first.

Adapted (not in the official docs): the function connects to the emulator itself and uses a demo project, so that it cannot reach a production database. It also waits for the write.

```javascript
import { initializeApp } from "firebase/app";
import { getDatabase, connectDatabaseEmulator, ref, set } from "firebase/database";

const app = initializeApp({ projectId: "demo-test" }, "test");
const db = getDatabase(app);
connectDatabaseEmulator(db, "127.0.0.1", 9000);

export async function clearDatabase() {
  // With a database Reference, write null to clear the database.
  await set(ref(db), null);
}
```

The write is subject to your Security Rules. If they deny a write to the root, pass `{ mockUserToken: "owner" }` as the fourth argument of `connectDatabaseEmulator`.

### Export and import

```bash
firebase emulators:export ./dir
```

```bash
firebase emulators:start --import=./dir
```

```bash
firebase emulators:start --import=./dir --export-on-exit
```

These options also work with `emulators:exec`.

### Rules coverage report

After a test run, while the emulator runs (HTML, or JSON):

```text
http://localhost:9000/.inspect/coverage?ns=<database_name>
http://localhost:9000/.inspect/coverage.json?ns=<database_name>
```

## Options / Props

| Function | Signature |
| --- | --- |
| `connectDatabaseEmulator` | `(db: Database, host: string, port: number, options?: { mockUserToken?: EmulatorMockTokenOptions \| string }): void` |

## Notes

- With a real project, products that you do not emulate use live resources. Prefer a demo project (`demo-` prefix) ([project types](./connect_auth.md)).
- `ns` is the database name. When the app sets no `databaseURL`, the web SDK 13.5.1 uses `<project ID>-default-rtdb`.
- `--export-on-exit` without a path writes to the `--import` directory, so it replaces the baseline data. Give another path to keep the baseline.
- Never set the emulator variable in production.
- Functions with Realtime Database triggers work automatically when both emulators run.
- Source: https://firebase.google.com/docs/emulator-suite/connect_rtdb (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Install and configure](./install_and_configure.md)
- [Connect the Cloud Functions emulator](./connect_functions.md)
- [Realtime Database triggers](../functions/database-events.md)
