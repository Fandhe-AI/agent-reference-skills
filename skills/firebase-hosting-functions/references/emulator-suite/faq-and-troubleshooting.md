---
source: https://firebase.google.com/docs/emulator-suite/faq-and-troubleshooting
---

# Local Emulator Suite FAQ and troubleshooting

Resolve the message "Multiple projectIds are not recommended in single project mode".

## Signature / Usage

An emulator received requests for more than one project ID. Emulator data is stored per project ID, so data seems to be missing when the IDs differ, and emulators cannot work together.

Find the selected project, and pass the same ID everywhere:

```bash
firebase projects:list
```

If you use several project IDs on purpose, turn off single project mode in `firebase.json`.

Adapted (not in the official docs): the `...` placeholders are removed so that the file is valid JSON.

```json
{
  "emulators": {
    "singleProjectMode": false,
    "auth": {
      "port": 9099
    },
    "functions": {
      "port": 5001
    }
  }
}
```

## Options / Props

| Where to check | What |
| --- | --- |
| CLI default project | Set by `firebase init` or `firebase use` |
| `--project` flag | Overrides the default project |
| Unit tests | `initializeTestEnvironment` or `initializeTestApp` of the Rules Unit Testing library, `initializeApp(config)` |
| Web app | `projectId` in `firebaseConfig` |
| Admin SDK | `projectId` in `initializeApp`, or `GCLOUD_PROJECT` |

## Notes

- Single project mode is on when the key is absent. The official page says that an emulator can also throw a fatal error; `firebase-tools` 16.0.1 configures the Auth, Firestore, and Realtime Database emulators to warn only.
- Source: https://firebase.google.com/docs/emulator-suite/faq-and-troubleshooting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Install and configure](./install_and_configure.md)
- [Connect the Authentication emulator](./connect_auth.md)
