---
source: https://firebase.google.com/docs/crashlytics/web/customize-crash-reports
---

# Customize crash reports for web

Custom keys, forced upload, session sampling, and switching telemetry collection off and on.

## Signature / Usage

### Force an upload

Adapted (not in the official docs): the `priority: 'IMMEDIATE'` attribute is replaced by a real custom key.

```typescript
import { recordError, flush, getCrashlytics } from '@firebase/crashlytics';
import { app } from './lib/firebase';

const crashlytics = getCrashlytics(app);

async function handleApplicationCrash(error: Error) {
  recordError(crashlytics, error, { lastAction: 'Click Checkout Button' });
  // Force an immediate upload before the process terminates or reloads
  await flush(crashlytics);
  // Safe to terminate or refresh the current execution context
  window.location.reload();
}
```

### Find the telemetry config of an app

Adapted (not in the official docs): `--fail-with-body` is added so that HTTP errors stop the command.

```bash
PROJECT_ID="PROJECT_ID"
LOCATION="LOCATION"  # for example, global
APP_ID="FIREBASE_APP_ID"  # for example, 1:1234567890:web:abcdef123456
TOKEN=$(gcloud auth application-default print-access-token)

curl --fail-with-body -G \
  -H "Authorization: Bearer $TOKEN" \
  --data-urlencode "filter=app_id=\"${APP_ID}\"" \
  "https://firebasetelemetryadmin.googleapis.com/v1alpha/projects/${PROJECT_ID}/locations/${LOCATION}/configs"
```

Copy the `name` field of the response (`projects/PROJECT_ID/locations/LOCATION/configs/<CONFIG_ID>`):

```bash
CONFIG_NAME="CONFIG_NAME"
```

### Set the sampling rate

Adapted (not in the official docs): `--fail-with-body` is added.

```bash
# Example: Set sampling rate to 25%
curl --fail-with-body -X PATCH \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d "{
    \"sampling_rate\": 0.25,
    \"app_id\": \"${APP_ID}\"
  }" \
  "https://firebasetelemetryadmin.googleapis.com/v1alpha/${CONFIG_NAME}?updateMask=sampling_rate"
```

### Disable or re-enable collection

`:disable` stops error collection for every user of the app. Check `CONFIG_NAME` before you run it.

Adapted (not in the official docs): `--fail-with-body` is added. To turn collection on again, call `:enable` instead of `:disable`.

```bash
curl --fail-with-body -X POST \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{}' \
  "https://firebasetelemetryadmin.googleapis.com/v1alpha/${CONFIG_NAME}:disable"
```

### Collect the current session in full

```javascript
self.FIREBASE_TELEMETRY_DEBUG = true;
```

For another person's session, open the app with `?firebase_telemetry_debug=true`.

## Options / Props

| Way to reduce volume | Where data is dropped | Dashboard counts |
| --- | --- | --- |
| **Configure sampling** in the Crashlytics dashboard (recommended) | On the device | Extrapolated |
| Firebase Telemetry Admin API | On the device | Extrapolated |
| Exclusion filter on the Cloud Logging sink | After the upload, before storage | Not extrapolated |

| Change | Takes effect |
| --- | --- |
| Lower rate, rate `0.0`, or disabled | Server drops data within about 5 minutes; devices follow within about 16 minutes |
| Higher rate | Only sessions that start after the change reaches the device |
| Debug session | Next export; collected even at rate `0.0`, but not when collection is disabled |

| Permission | Needed for |
| --- | --- |
| `firebasetelemetryadmin.configs.list` | Finding the config |
| `firebasetelemetryadmin.configs.update` | Sampling rate, disable, enable |

## Notes

- The sampling rate is between `0.0` and `1.0` (default `1.0`). The decision applies to a whole session and survives page reloads.
- Records of sampled sessions carry `session.sampling.rate`; debug sessions also carry `session.sampling.forced = true`.
- The Owner and Editor roles include both permissions.
- For an exclusion filter, the official page shows `sample(insert_id, 0.5)`. The Logging query language names this field `insertId`: use `severity=ERROR AND sample(insertId, 0.5)`, and test it in Logs Explorer first.
- Official example correction (SDK 0.2.1): `priority: 'IMMEDIATE'` is stored as an ordinary custom attribute and does not change the upload. Records are uploaded in batches automatically; call `flush()` to upload at once. `flush()` also resolves when the upload fails.
- Do not reload unconditionally after a startup error; the page can end up in a reload loop.
- Handled exceptions and custom keys: [Customize crash reports](./customize-crash-reports.md).
- `--fail-with-body` needs curl 7.76.0 or later. Paths, methods, and `updateMask` match the v1alpha discovery document (revision 20261213). The commands were not run.
- Crashlytics for web is a preview.
- Source: https://firebase.google.com/docs/crashlytics/web/customize-crash-reports (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started on web](./web-get-started.md)
- [Cloud Logging schema](./cloud-logging-schema.md)
