---
source: https://firebase.google.com/docs/emulator-suite/connect_functions
---

# Connect the Cloud Functions emulator

Call emulated functions from your app and test code, and set local environment variables and secrets. The emulator is in beta. For supported triggers and logs, see [Run functions locally](../functions/local-emulator.md).

## Signature / Usage

### Callable functions

Web SDK, modular and namespaced.

Adapted (not in the official docs): the emulator is used only on `localhost`, so that a deployed app does not connect to it.

```javascript
import { getApp } from "firebase/app";
import { getFunctions, connectFunctionsEmulator } from "firebase/functions";

const functions = getFunctions(getApp());
if (location.hostname === "localhost") {
  connectFunctionsEmulator(functions, "127.0.0.1", 5001);
}
```

```javascript
if (location.hostname === "localhost") {
  firebase.functions().useEmulator("127.0.0.1", 5001);
}
```

### HTTPS functions

```text
http://$HOST:$PORT/$PROJECT/$REGION/$NAME
```

A `helloWorld` function with the default port and region:

Corrected: the official example uses `https`; the emulator serves unencrypted HTTP, as the URL format above shows.

```text
http://localhost:5001/$PROJECT/us-central1/helloWorld
```

### Task queue functions

The emulator creates the queues from the trigger definitions. The Admin SDK sends enqueued requests to the emulator when `CLOUD_TASKS_EMULATOR_HOST` is set. Rate limits act only as upper bounds, and the dispatch is simpler than in production.

### Background triggers and custom events

Change data in the Emulator UI, or through an SDK that is connected to the emulators. Handlers for custom events need the Functions and Eventarc emulators.

Corrected: the official page names the variable `EVENTARC_EMULATOR`. `firebase-tools` 16.0.1 sets, and `firebase-admin` 14.7.0 reads, `CLOUD_EVENTARC_EMULATOR_HOST`, with a protocol. The emulated functions get it automatically; set it only for code that runs outside them:

```bash
export CLOUD_EVENTARC_EMULATOR_HOST="http://127.0.0.1:9299"
```

### Local environment variables

`.env.local` takes precedence over `.env` and the project-specific `.env` file. With these files:

| `.env` | `.env.dev` | `.env.local` |
| --- | --- | --- |
| `PLANET=Earth`, `AUDIENCE=Humans` | `AUDIENCE=Dev Humans` | `AUDIENCE=Local Humans` |

```text
$ firebase emulators:start
i  emulators: Starting emulators: functions
# Starts emulator with following environment variables:
#  PLANET=Earth
#  AUDIENCE=Local Humans
```

### Local secrets

By default the emulator reads your **production** secrets with Application Default Credentials. Put test values in `.secret.local`, in the functions source directory, to override them. Do not commit this file.

## Options / Props

| Function | Signature |
| --- | --- |
| `connectFunctionsEmulator` | `(functionsInstance: Functions, host: string, port: number): void` |

| Behavior | Emulator |
| --- | --- |
| Memory and CPU limits | Not enforced |
| `timeoutSeconds` | Enforced |
| Retry on failure | Not supported |
| IAM | Not replicated; the account on your machine is used |
| Local files, state after a crash | Differ from the production container |

## Notes

- With a real project, products that you do not emulate use live resources. Prefer a demo project (`demo-` prefix), and use the same project ID in the CLI and in `initializeApp()` ([project types](./connect_auth.md)).
- Local tools (for example ImageMagick, `ls`, `mkdir`) can differ from the production versions. Use Node-only alternatives, or bundle Linux binaries with the deployment.
- Execution times differ from production. Run limited tests in production to confirm them.
- For interactive calls with mock data, use the [functions shell](../functions/local-shell.md); for automated tests, see [unit testing](../functions/unit-testing.md).
- Adapted: the official callable examples do not check where the app runs. The `location.hostname` check is the one that the official Realtime Database example uses.
- Corrected: the emulator also runs Cloud Storage triggers. The official list on this page omits them, but the official Storage emulator page and `firebase-tools` 16.0.1 support them.
- Source: https://firebase.google.com/docs/emulator-suite/connect_functions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Run functions locally](../functions/local-emulator.md)
- [Configure your environment](../functions/config-env.md)
- [Enqueue functions with Cloud Tasks](../functions/task-functions.md)
- [Evaluate extensions with the emulator](./use_extensions.md)
