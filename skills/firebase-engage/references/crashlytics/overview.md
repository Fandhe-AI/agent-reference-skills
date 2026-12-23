---
source: https://firebase.google.com/docs/crashlytics
---

# Firebase Crashlytics overview

Crash and error reporting that groups events into issues. Web support is a preview: no SLA or deprecation policy applies.

## Signature / Usage

Web (Next.js 15.3 or later). Snippet taken from https://firebase.google.com/docs/crashlytics/web/get-started

```typescript
// src/instrumentation-client.ts
import { getCrashlytics } from '@firebase/crashlytics';
import { app } from './lib/firebase'; // Shared initialization script

getCrashlytics(app);
```

## Options / Props

| Capability | Description |
| --- | --- |
| Issues | Events with the same point of failure, ranked by impact. The analysis uses stack frames, exception message, error code, and other traits |
| Variants | Events of an issue that also have a similar stack trace; different variants can have different root causes |
| Crash Insights | Tips for common stability problems |
| Alerts | New, regressed, and growing issues; see [Alerts](./alerts.md) |
| Analytics | Errors can be recorded as `app_exception` events in Google Analytics |
| Export | BigQuery (mobile apps) and Cloud Logging; see [Export data](./export-data-to-cloud.md) |

| Platform | Start here |
| --- | --- |
| Web | [web-get-started.md](./web-get-started.md) |
| Apple, Android, NDK, Flutter, Unity | [Official get started guides](https://firebase.google.com/docs/crashlytics/get-started) |

## Notes

- Web apps differ from mobile apps: no crash-free metrics (the dashboard shows errors per session and error trends), no velocity or trending alerts, no direct BigQuery export, and logs always go to Cloud Logging.
- Flutter web apps are not supported.
- Android: link the app to Google Play (Settings, Integrations, Google Play card) to filter reports by Play track in the Versions filter. The package name must be the same in both, and the app must be distributed to at least one track. See [Integrate with Google Play](https://firebase.google.com/docs/crashlytics/integrate-with-google-play).
- Do not log personally identifiable information through Crashlytics APIs.
- The official get started and Google Play pages are merged here, because they contain only links and console steps.
- Source: https://firebase.google.com/docs/crashlytics/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/crashlytics/integrate-with-google-play (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/crashlytics (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started on web](./web-get-started.md)
- [Customize crash reports](./customize-crash-reports.md)
- [Troubleshooting](./troubleshooting.md)
