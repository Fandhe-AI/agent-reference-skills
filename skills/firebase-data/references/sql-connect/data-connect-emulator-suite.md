---
source: https://firebase.google.com/docs/sql-connect/data-connect-emulator-suite
---

# Local emulator

Runs SQL Connect on your machine with a built-in PGlite database or your own PostgreSQL server.

## Signature / Usage

```bash
firebase init emulators
```

```bash
firebase emulators:start
```

For tests:

```bash
firebase emulators:exec ./path/to/test-script.sh
```

Connect the app:

Adapted (not in the official docs): the generated package name is used.

```js
import { initializeApp } from "firebase/app";
import { connectorConfig } from "@dataconnect/generated";
import { connectDataConnectEmulator, getDataConnect } from 'firebase/data-connect';

// TODO: Replace the following with your app's Firebase project configuration
const firebaseConfig = {
  //...
};

const app = initializeApp(firebaseConfig);

const dataConnect = getDataConnect(app, connectorConfig);
connectDataConnectEmulator(dataConnect, "localhost", 9399);

// Make calls from your app
```

Use your own PostgreSQL server:

Adapted (not in the official docs): the connection URI is shown without the user name and the password.

```bash
export FIREBASE_DATACONNECT_POSTGRESQL_STRING="postgresql://localhost:5432?sslmode=disable"
firebase emulators:start --only dataconnect
```

## Options / Props

| | Built-in PGlite | Own PostgreSQL |
| --- | --- | --- |
| Version | 17 | Yours |
| Extensions | `uuid-ossp` and `pgvector` included | Install them on the server and allow `CREATE EXTENSION`, or install them in the database beforehand |
| Data | `emulators.dataconnect.dataDir`, `--import`, `--export-on-exit`, `emulators:export` | Managed by your server; these options have no effect |
| Reset | Delete `dataDir`, or run teardown mutations | In PostgreSQL, or teardown mutations |

| Item | Value |
| --- | --- |
| Port | 9399 by default, set in `firebase.json` |
| Database name | `schema.datasource.postgresql.database` in `dataconnect.yaml`, not the URI |
| Download cache | `~/.cache/firebase/emulators/` |

## Notes

- **Never point the connection string at a production database.** On start and on reload, the emulator migrates it, and drops tables and columns that are not in the schema unless `schemaValidation` is `COMPATIBLE`.
- The official form of the URI also has the role name and the password before the host. The CLI prints the whole value at startup, so keep it out of shared CI logs, and use a test account.
- `sslmode=disable` is for a local server without SSL only.
- With an own server there is no fallback to PGlite: a wrong URI stops the start, and an unreachable server fails after three attempts.
- If you do not use embeddings, run the emulator with a `demo-` project ID, so that a mistake cannot reach production.
- Embeddings (`_embed`) call the real Vertex AI, which costs money. They need a real project; a `demo-` project does not work.
- The official page asks for Node.js 18, but `firebase-tools` 16.0.1 needs 22 or later.
- Source: https://github.com/firebase/firebase-tools/blob/v16.0.1/src/emulator/dataconnectEmulator.ts (startup message, retrieved 2026-12-23)
- Source: https://github.com/firebase/firebase-tools/blob/v16.0.1/package.json (Node.js version, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/data-connect-emulator-suite (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Seed and bulk data](./data-seeding-bulk-operations.md)
- [Configuration files](./configuration-reference.md)
- [Web SDK](./web-sdk.md)
