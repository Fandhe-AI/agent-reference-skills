---
source: https://firebase.google.com/docs/emulator-suite/connect_storage
---

# Connect the Cloud Storage for Firebase emulator

Use the Storage emulator from the web SDK and the Admin SDK, and know which Google Cloud Storage features it does not emulate.

## Signature / Usage

### Web SDK

Adapted (not in the official docs): `require` in the modular example is changed to `import`, as on the other emulator pages.

```javascript
import { getStorage, connectStorageEmulator } from "firebase/storage";

const storage = getStorage();
if (location.hostname === "localhost") {
  // Point to the Storage emulator running on localhost.
  connectStorageEmulator(storage, "127.0.0.1", 9199);
}
```

```javascript
var storage = firebase.storage();
if (location.hostname === "localhost") {
  // Point to the Storage emulator running on localhost.
  storage.useEmulator("127.0.0.1", 9199);
}
```

### Admin SDK

The Admin SDK connects automatically when this variable is set. With `http://` in the value, `firebase-admin` throws an error.

```bash
export FIREBASE_STORAGE_EMULATOR_HOST="127.0.0.1:9199"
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

## Options / Props

| Function | Signature |
| --- | --- |
| `connectStorageEmulator` | `(storage: FirebaseStorage, host: string, port: number, options?: { mockUserToken?: EmulatorMockTokenOptions \| string }): void` |

| Feature | Emulator |
| --- | --- |
| Client SDK operations | Expected to work as in production |
| Admin SDK: upload, delete, get and set metadata | Supported |
| Admin SDK: other operations | Generally not supported |
| Objects API | `copy`, `delete`, `get`, `insert`, `list`, `patch`, `rewrite`, `update` |
| Create, list, get, or delete buckets | Not supported |
| Storage class, bucket CORS, labels, retention policies | Not supported |
| Pub/Sub notifications for object changes | Not supported; use Cloud Functions Storage triggers |
| IAM | Not replicated |

## Notes

- With a real project, products that you do not emulate use live resources. Prefer a demo project (`demo-` prefix) ([project types](./connect_auth.md)).
- With a demo project, `firebase-tools` 16.0.1 uses **open rules** when `firebase.json` has no `storage` section, or when a `target` in it has no resource in `.firebaserc` for that project. Check the startup log before you rely on such a run to test Security Rules.
- `--export-on-exit` without a path writes to the `--import` directory, so it replaces the baseline data. Give another path to keep the baseline.
- Never set the emulator variable in production.
- Functions with Storage triggers work automatically when both emulators run.
- Source: https://firebase.google.com/docs/emulator-suite/connect_storage (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Install and configure](./install_and_configure.md)
- [Connect the Cloud Functions emulator](./connect_functions.md)
- [Cloud Storage triggers](../functions/gcp-storage-events.md)
- [Deploy targets](../cli/targets.md)
