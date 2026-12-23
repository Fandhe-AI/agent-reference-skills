---
source: https://firebase.google.com/docs/crashlytics/troubleshooting
---

# Crashlytics troubleshooting

Solutions for web setup errors, missing alerts and metrics, reopened issues, and BigQuery export changes.

## Signature / Usage

### `Component crashlytics has not been registered yet`

Import everything from one namespace, for example `@firebase/app` and `@firebase/crashlytics`. With Vite, also deduplicate the package:

```typescript
// vite.config.ts
import { defineConfig } from 'vite';

export default defineConfig({
  resolve: {
    dedupe: ['@firebase/app']
  }
});
```

### Compilation error with `verbatimModuleSyntax`

Import the interfaces as types:

```typescript
import { initializeApp, type FirebaseApp } from '@firebase/app';
import { getCrashlytics, type Crashlytics } from '@firebase/crashlytics';
```

## Options / Props

| Symptom | Check |
| --- | --- |
| No alerts | Required permissions (see [Alerts](./alerts.md)) and your alert settings. Emails do not go to Google Groups |
| No breadcrumb logs (mobile) | Google Analytics enabled in the project, data sharing enabled, Analytics SDK added, current SDK versions |
| No or unreliable crash-free metrics (mobile) | SDK version, opt-in reporting, `sendUnsentReports`; see [Crash-free metrics](./crash-free-metrics.md) |
| No crashes together with the Google Mobile Ads SDK | Turn off its crash reporting with `disableSDKCrashReporting` |
| Closed issue is open again | The event came from an app version that had never sent a report when you closed the issue. Mute the issue to keep it closed |
| Two formats in the Issues table | Issues created since early 2023 use a newer grouping with variants |
| New batch table in BigQuery | Table names now follow the app ID that is registered in Firebase, not the one in the binary |

| Signal | Meaning |
| --- | --- |
| Early crashes | Most crashes occur in the first five seconds of a session |
| Fresh issue | First seen within the last seven days |
| Repetitive crashes | Three or more crashes per affected user on average |
| Regressed | Closed issue that occurs in a version that Crashlytics had not seen before |
| GWP-ASan report | Native memory error in Android NDK or Unity apps |
| Heap dump | Memory snapshot of an Android app |

| Issue notes | Roles |
| --- | --- |
| View, write, delete | Owner, Editor, Firebase Admin, Quality Admin, Crashlytics Admin |
| View only | Viewer, Firebase Viewer, Quality Viewer, Crashlytics Viewer |

## Notes

- Notes show the email address of their author to everyone who can view them.
- Flutter web apps are not supported by Crashlytics.
- BigQuery batch export: all projects were moved to a new infrastructure by March 2, 2026. If the registered app ID differs from the ID in the binary, data goes to a new table and the old one is no longer filled. Either copy the old data into the new table and update dependent jobs, or set `client_namespace` of the app's `gmp_app_id` in the BigQuery data transfer config to the old table name and run a backfill.
- Several apps in the binary but one registered app: all data goes to one table; distinguish it by `bundle_identifier`.
- Not covered here: missing dSYM files, the Android Gradle plugin, NDK, and Unity. See the official page.
- Source: https://firebase.google.com/docs/crashlytics/troubleshooting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started on web](./web-get-started.md)
- [Test the implementation](./web-test-implementation.md)
- [Export to BigQuery](./bigquery-export.md)
