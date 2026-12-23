---
source: https://firebase.google.com/docs/emulator-suite/install_and_configure
---

# Install and configure the Local Emulator Suite

Install the emulators, set ports and rules, and run them interactively or around a test script.

## Signature / Usage

Requirements: Node.js 22.0.0 or later, Java JDK 25 or later (for the Realtime Database, Firestore, and Storage emulators), and Firebase CLI 8.14.0 or later.

```bash
firebase --version
```

```bash
firebase init
```

```bash
firebase init emulators
```

Emulators that are not configured use default ports. Without a rules file, Firestore and Realtime Database run with **open rules**; Storage does so only for `demo-` projects, and does not start for other projects. Configure rules and ports in `firebase.json`:

Corrected: the official sample writes `port` values as strings (the CLI schema requires numbers), has no comma after the `storage` block, and contains a stray `// ...` line; all three are fixed.
```json
{
  // Existing firebase configuration ...
  "database": {
    "rules": "database.rules.json"
  },
  "firestore": {
    "rules": "firestore.rules"
  },
  "storage": {
    "rules": "storage.rules"
  },

  // Optional emulator configuration. Default
  // values are used if absent.
  "emulators": {
    "singleProjectMode": false, // do not warn on detection of multiple project IDs
    "firestore": {
      "port": 8080
    },
    "ui": {
      "enabled": true,      // Default is `true`
      "port": 4000          // If unspecified, see CLI log for selected port
    },
    "auth": {
      "port": 9099
    },
    "pubsub": {
      "port": 8085
    }
  }
}
```

For Java heap errors in the Java-based emulators:

```bash
export JAVA_TOOL_OPTIONS="-Xmx4g"
firebase emulators:start
```

### Start

- `firebase emulators:start` runs the configured emulators until you stop it, downloading missing ones to `~/.cache/firebase/emulators/`.
- `firebase emulators:exec PATH/TO/SCRIPT` runs a script against them and then stops; prefer it in CI.
- `firebase emulators:export export_directory` saves data (`firebase-export-metadata.json` is the manifest); `--force` skips the overwrite prompt.

### Emulator Hub REST API

```bash
curl localhost:4400/emulators
```

Corrected: the official response sample is missing the comma after the `functions` object.
```json
{
  "hub":{
    "name": "hub",
    "host": "localhost",
    "port": 4400
  },
  "functions": {
    "name": "functions",
    "host": "localhost",
    "port": 5001
  },
  "firestore": {
    "name": "firestore",
    "host": "localhost",
    "port": 8080
  }
}
```

Disable and re-enable local background triggers, for example while wiping data:

```bash
curl -X PUT localhost:4400/functions/disableBackgroundTriggers
```

```bash
curl -X PUT localhost:4400/functions/enableBackgroundTriggers
```

The response is `{"enabled": false}` or `{"enabled": true}`.

## Options / Props

| Flag | Command | Description |
| --- | --- | --- |
| `--only` | start, exec | Comma-separated emulators to start |
| `--inspect-functions DEBUG_PORT` | start, exec | Breakpoint debugging (default `9229`); functions run sequentially in one process |
| `--import=DIR` | start, exec | Load exported data, overwriting what is in memory (Auth, Firestore, Realtime Database, Storage, Data Connect) |
| `--export-on-exit=DIR` | start, exec | Export on shutdown; defaults to the `--import` path |
| `--log-verbosity=VERBOSITY` | start, exec | `DEBUG`, `INFO`, `QUIET`, `SILENT` |
| `--ui` | exec | Run the Emulator UI during the script |

| Emulator | Default port |
| --- | --- |
| Authentication | 9099 |
| App Hosting | 5002 |
| Emulator Suite UI | 4000 |
| Cloud Functions | 5001 |
| Eventarc | 9299 |
| Realtime Database | 9000 |
| Cloud Firestore | 8080 |
| Cloud Storage | 9199 |
| Hosting | 5000 |
| Pub/Sub | 8085 |

## Notes

- Corrected: the official `--only` lists name only some emulators (`auth`, `database`, `firestore`, `functions`, `hosting`, `pubsub`). `firebase-tools` 16.0.1 accepts `apphosting`, `auth`, `functions`, `firestore`, `database`, `hosting`, `pubsub`, `storage`, `eventarc`, `dataconnect`, and `tasks`.
- Corrected: the official page says that Storage also runs with open rules when it is not configured. `firebase-tools` 16.0.1 does that only for `demo-` projects and otherwise stops with an error that asks for a rules file.
- Ports missing from the official table (from `firebase-tools` 16.0.1): Data Connect 9399, Cloud Tasks 9499, Emulator Hub 4400, logging 4500.
- CI: the official page says that only the Hosting emulator requires login for `emulators:exec`; if you do not need it, exclude it with `--only`. `firebase-tools` 16.0.1 only warns when you are not logged in. Without a `firebase.json`, `--only` is required. Cache `~/.cache/firebase/emulators/`.
- `firebase login:ci` tokens, `--token`, and `FIREBASE_TOKEN` are deprecated in `firebase-tools` 16.0.1. Use a service account key with `GOOGLE_APPLICATION_CREDENTIALS`, kept in the CI secret store. The official instructions to put a token in the build script are omitted.
- No update checks run for an installed emulator until you update the CLI.
- Project ID mismatches between the CLI (`firebase use`, `--project`), tests (`initializeTestEnvironment`), and app config trigger warnings.
- Corrected: the `firebase.json` sample and the Emulator Hub response are not valid as published (missing commas, a stray `// ...` line, and string ports where the CLI schema requires numbers); they are fixed here.
- Source: https://firebase.google.com/docs/emulator-suite/install_and_configure (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Connect your app and prototype](./connect_and_prototype.md)
- [Prototype with the Hosting emulator](./use_hosting.md)
