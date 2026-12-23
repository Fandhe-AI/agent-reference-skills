---
source: https://firebase.google.com/docs/crashlytics/web/test-implementation
---

# Test the Crashlytics implementation on web

Force a test error and check the project configuration if no report appears.

## Signature / Usage

Uncaught error, captured automatically:

```typescript
// Trigger an unhandled exception on button click or route load
function handleTestCrash() {
  throw new Error("Crashlytics Web SDK Test Unhandled Error!");
}
```

Handled error with an immediate upload.

Adapted (not in the official docs): the log message does not claim success, because `flush()` never rejects, and the `priority` attribute is left out because the SDK gives it no meaning.

```typescript
import { recordError, flush, getCrashlytics } from '@firebase/crashlytics';
import { app } from './lib/firebase'; // Shared initialization script

const crashlytics = getCrashlytics(app);

async function triggerImmediateTestCrash() {
  const error = new Error("Crashlytics Web SDK Test Handled Error!");
  // Capture the error with custom diagnostic metadata
  recordError(crashlytics, error, {
    testEvent: true,
    environment: 'staging_verification'
  });
  // Force an immediate upload before the browser terminates or reloads
  await flush(crashlytics);
  console.log("Flush finished. Check the network panel and the dashboard.");
}
```

## Options / Props

| Check | Details |
| --- | --- |
| Setup | Run `firebase crashlytics:setup` again; it enables missing APIs and repairs the configuration |
| Billing and IAM | Blaze plan; Owner permissions for the setup step |
| API key restrictions | A restricted browser key must allow the telemetry API, otherwise uploads fail with HTTP 403 |
| Enabled APIs | `firebasetelemetry`, `firebasetelemetryadmin`, `logging`, `storage` (each `.googleapis.com`) |
| Log Analytics | Must be enabled for the project's Cloud Logging storage |

## Notes

- Reports appear in the Issues table within a few minutes. Start troubleshooting after five to ten minutes.
- API key: this page names `firebasetelemetry.googleapis.com`, while the get started guide says that the setup command adds `clienttelemetry.googleapis.com`. `@firebase/crashlytics` 0.2.1 sends its data to `clienttelemetry.googleapis.com`, so allow that API; running the setup command again does it for you.
- Official example corrections (SDK 0.2.1): `flush()` resolves even when the upload fails, and the upload error does not reach its `Error flushing logs from Firebase Crashlytics` handler, so the original message "flushed to Crashlytics successfully" can appear after a failure. `priority: 'IMMEDIATE'` is stored as an ordinary custom attribute and does not speed up the upload. The SDK also uploads queued records on its own, in batches; call `flush()` to start the upload at once.
- If you pass options to `getCrashlytics()` elsewhere, reuse that instance; a call with different options throws.
- Crashlytics for web is a preview.
- Source: https://firebase.google.com/docs/crashlytics/web/test-implementation (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started on web](./web-get-started.md)
- [Troubleshooting](./troubleshooting.md)
