---
source: https://firebase.google.com/docs/emulator-suite/connect_firestore
---

# Connect the Cloud Firestore emulator

Use the Firestore emulator from the web SDK, Admin SDK, or REST. It needs Java JDK 25 or later.

## Signature / Usage

The emulator creates the default database and a named database per `firestore` entry in `firebase.json`. Referencing another name in an SDK or REST call creates it implicitly with **open rules**. To browse one in the UI, edit the URL, for example `localhost:4000/firestore/ecommerce/data`.

The edition comes from `firestore.edition`, or `emulators.firestore.edition` which takes precedence (`standard` or `enterprise`):

```json
    {
      ...
      "firestore": {
        "rules": "firestore.rules",
        "indexes": "firestore.indexes.json",
        "edition": "enterprise"
      },
      "emulators": {
        "firestore": {
          "port": 8080,
          "edition": "enterprise" // Takes precedence over `firestore.edition`
        }
      },
      ...
    }
```

Web SDK, modular and namespaced.

Adapted (not in the official docs): the emulator is used only on `localhost`, so that a deployed app does not connect to it.

```javascript
import { getFirestore, connectFirestoreEmulator } from "firebase/firestore";

// firebaseApps previously initialized using initializeApp()
const db = getFirestore();
if (location.hostname === "localhost") {
  connectFirestoreEmulator(db, '127.0.0.1', 8080);
}
```

```javascript
// Firebase previously initialized using firebase.initializeApp().
var db = firebase.firestore();
if (location.hostname === "localhost") {
  db.useEmulator("127.0.0.1", 8080);
}
```

Admin SDKs connect automatically when this variable is set (no `http://`):

```bash
export FIRESTORE_EMULATOR_HOST="127.0.0.1:8080"
```

Set the CLI project ID for a shared emulator:

```javascript
admin.initializeApp({ projectId: "your-project-id" });
```

```bash
export GCLOUD_PROJECT="your-project-id"
```

REST base `http://localhost:8080/v1`:

```text
http://localhost:8080/v1/projects/{project_id}/databases/{database_id}/documents/{document_path}
```

```bash
curl -X GET "http://localhost:8080/v1/projects/my-project-id/databases/(default)/documents/users"
```

### Clear data between tests

Send a `DELETE` to this endpoint and wait for the response:

Adapted (not in the official docs): the `$` prompt and the comment are removed.
```bash
curl -v -X DELETE "http://localhost:8080/emulator/v1/projects/firestore-emulator-example/databases/(default)/documents"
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

### Rules coverage report

View coverage after a test run (HTML, or JSON without `.html`):

Corrected: the official URLs use `<database_name>` in the project segment; the Rules testing documentation uses the project ID.
```text
http://localhost:8080/emulator/v1/projects/<project_id>:ruleCoverage.html
http://localhost:8080/emulator/v1/projects/<project_id>:ruleCoverage
```

The **Firestore > Requests** tab shows each request's Rules evaluation.

## Notes

- With a real project, products that you do not emulate use live resources. Demo projects (`demo-`) never touch live resources ([project types](./connect_auth.md)).
- Do not add the variable for the emulator to production environments.
- The clear-data request in the official example sends no credentials; do not expose the emulator to untrusted networks.
- The UI supports only the default database for editing, request monitoring, and Rules visualization.
- Transactions are not fully emulated: concurrent writes can be slow, and locks may take up to 30 seconds. Raise test timeouts if needed.
- Compound indexes are not tracked, and not all production limits are enforced. Test indexes and limits against a real instance ([quotas](https://firebase.google.com/docs/firestore/quotas)).
- Firestore triggers work automatically when both emulators run.
- The corrected coverage report URLs follow [Test your Cloud Firestore Security Rules](https://firebase.google.com/docs/firestore/security/test-rules-emulator).
- Adapted: the official modular example does not check where the app runs. The `location.hostname` check is the one that the official namespaced Firestore example uses.
- Adapted: the clear-data command is shown without the `$` prompt and the comment so that it can be pasted.
- Source: https://firebase.google.com/docs/emulator-suite/connect_firestore (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Connect your app and prototype](./connect_and_prototype.md)
- [Connect the Authentication emulator](./connect_auth.md)
- [Cloud Firestore triggers](../functions/firestore-events.md)
