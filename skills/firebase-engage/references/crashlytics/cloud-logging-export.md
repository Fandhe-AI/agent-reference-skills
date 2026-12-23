---
source: https://firebase.google.com/docs/crashlytics/cloud-logging-export
---

# Export Crashlytics data to Cloud Logging

Web apps send their logs to Cloud Logging automatically; mobile apps need the export to be enabled.

## Signature / Usage

Find the exported events of a mobile app version. Snippet taken from https://firebase.google.com/docs/crashlytics/cloud-logging-filtering-and-log-based-metrics

```text
logName="projects/PROJECT_ID/logs/firebasecrashlytics.googleapis.com%2Fevents"
jsonPayload.issue.errorType="FATAL"
jsonPayload.version.displayVersion="3.2.0"
```

## Options / Props

| Console action (Settings, Integrations, Cloud Logging card) | Effect |
| --- | --- |
| Link | Starts the export; choose the apps, with an estimate of the data volume |
| Manage, Include sessions | Exports Firebase sessions data; on by default during setup |
| Manage, unlink | Stops the export for the project, for Crashlytics, or for one app |

## Notes

- New events appear within a few minutes after Crashlytics receives them. Single entries can be delayed or, rarely, dropped.
- Logs are deleted after 30 days unless you set a custom retention.
- Unlinking the whole Firebase project stops the Cloud Logging export of all Firebase products except Cloud Functions. Existing logs stay and can still cost money.
- Costs: Cloud Logging has a monthly no-cost amount per project, shared by all products. Limit costs with exclusion filters on log sinks and with billing alerts.
- Sessions data needs Crashlytics SDK Apple 10.8.0, Android 18.6.0 (BoM 32.6.0), Flutter 3.4.5, or Unity 11.7.0.
- Source: https://firebase.google.com/docs/crashlytics/cloud-logging-export (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Cloud Logging schema](./cloud-logging-schema.md)
- [Filters and log-based metrics](./cloud-logging-filtering-and-log-based-metrics.md)
