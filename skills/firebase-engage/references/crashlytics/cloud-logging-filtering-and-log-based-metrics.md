---
source: https://firebase.google.com/docs/crashlytics/cloud-logging-filtering-and-log-based-metrics
---

# Filters and log-based metrics

Logging Query Language (LQL) filters for Crashlytics logs, and metrics built on them for charts and alerts.

## Signature / Usage

Mobile, crashes on a device model:

```text
logName="projects/PROJECT_ID/logs/firebasecrashlytics.googleapis.com%2Fevents"
jsonPayload.device.model="Pixel 6a"
```

Mobile, a specific error among fatal events:

```text
logName="projects/PROJECT_ID/logs/firebasecrashlytics.googleapis.com%2Fevents"
jsonPayload.issue.errorType="FATAL"
jsonPayload.issue.subtitle="java.lang.OutOfMemoryError"
```

Mobile, one issue:

```text
logName="projects/PROJECT_ID/logs/firebasecrashlytics.googleapis.com%2Fevents"
jsonPayload.issue.id="ISSUE_ID"
```

Web, all errors. Snippet taken from https://firebase.google.com/docs/crashlytics/cloud-logging-custom-alerts

```text
logName="projects/PROJECT_ID/logs/firebasetelemetry.googleapis.com%2Fevents"
severity=ERROR
```

## Options / Props

| Log | `logName` suffix |
| --- | --- |
| Web events | `firebasetelemetry.googleapis.com%2Fevents` |
| Mobile events | `firebasecrashlytics.googleapis.com%2Fevents` |
| Mobile sessions | `firebasecrashlytics.googleapis.com%2Fsession_events` |

| Example metric | Label | Filter |
| --- | --- | --- |
| `firebase/crashlytics_events` | `errorType` | `logName` of mobile events |
| `firebase/session_events` | `eventType` | `logName` of mobile sessions |

## Notes

- Lines without an operator between them are combined with AND.
- `=` compares the whole value. If the subtitle contains more than the exception name, the `OutOfMemoryError` filter does not match; use the substring operator `:` instead.
- Predefined system metrics count log events; user-defined metrics count matching entries or extract values, and can cost money.
- The [schema](./cloud-logging-schema.md) lists the fields. The official schema page does not describe the fields of `issue`, `version`, and `device`.
- Source: https://firebase.google.com/docs/crashlytics/cloud-logging-filtering-and-log-based-metrics (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Custom alerts](./cloud-logging-custom-alerts.md)
- [Custom dashboards](./cloud-logging-custom-dashboards.md)
- [Cloud Logging schema](./cloud-logging-schema.md)
