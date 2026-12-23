---
source: https://firebase.google.com/docs/crashlytics/cloud-logging-schema
---

# Cloud Logging schema

Fields of Crashlytics log entries: web events, mobile events, sessions, and device logs.

## Signature / Usage

Web event (`firebasetelemetry.googleapis.com/events`).

Adapted (not in the official docs): the entry is shortened; `otel` and several labels are left out.

```json
{
  "insertId": "insert_id",
  "jsonPayload": {
    "exception.stacktrace": "stacktrace",
    "exception.message": "test error",
    "exception.type": "Error"
  },
  "resource": {
    "type": "firebasetelemetry.googleapis.com/App",
    "labels": {
      "resource_container": "projects/PROJECT_ID",
      "location": "global",
      "app_id": "FIREBASE_APP_ID",
      "app_version": ""
    }
  },
  "timestamp": "2026-06-25T21:19:44.619Z",
  "severity": "ERROR",
  "labels": {
    "attr": "value",
    "app.installation.id": "INSTALLATION_ID",
    "exception.type": "Error",
    "session.id": "SESSION_ID",
    "session.sampling.rate": "0.25",
    "user_agent.version": "150",
    "os.version": "10_15_7",
    "browser.platform": "macintosh",
    "os.name": "intel mac os x",
    "user_agent.name": "chrome",
    "app.build_id": "unset"
  },
  "logName": "projects/PROJECT_ID/logs/firebasetelemetry.googleapis.com%2Fevents",
  "receiveTimestamp": "2026-06-25T21:19:45.105200710Z",
  "errorGroups": [
    {
      "id": "error_group_id"
    }
  ]
}
```

## Options / Props

### Web `LogEntry`

| Field | Description |
| --- | --- |
| `jsonPayload` | `exception.type`, `exception.message`, `exception.stacktrace` |
| `labels` | Event, session, browser, operating system, and custom attribute labels |
| `resource` | Type `firebasetelemetry.googleapis.com/App` with app ID, app version, location |
| `severity` | For example `ERROR` |
| `timestamp`, `receiveTimestamp` | Time on the client and in Cloud Logging |
| `httpRequest.userAgent` | Request metadata |
| `errorGroups[]` | Error group identifiers |
| `otel` | OpenTelemetry resource attributes, including `user_agent.original` |

### Mobile `Event`

| Field | Description |
| --- | --- |
| `name`, `eventId`, `sessionId`, `crashlyticsSessionId` | Identifiers |
| `platform`, `bundleOrPackage`, `version` | App |
| `eventTime`, `receivedTime` | RFC 3339 timestamps |
| `issue`, `issueVariant`, `issueTitle`, `issueSubtitle` | Issue |
| `blameFrame` | Frame blamed by the analysis |
| `exceptions[]` | Android and web: `type`, `exceptionMessage`, `nested`, `title`, `subtitle`, `blamed`, `frames[]` |
| `errors[]` | Apple non-fatal errors: `queue`, `code`, `title`, `subtitle`, `blamed`, `frames[]` |
| `threads[]` | `name`, `crashed`, `signal`, `signalCode`, `title`, `subtitle`, `blamed`, `frames[]`, `threadState` (ANR), and others |
| `customKeys`, `logs[]`, `breadcrumbs[]`, `user.id` | Data that you set or enable |
| `installationUuid` | Used to count affected users |
| `device`, `memory`, `storage`, `operatingSystem` | Device; `used` and `free` in bytes |
| `appOrientation`, `deviceOrientation`, `processState` | State |
| `crashlyticsSdkVersion`, `buildStamp` | SDK version and build metadata |
| `browser`, `routePath` | Browser, and the web route without query and fragment |

### Mobile sessions and device logs

| Type | Fields |
| --- | --- |
| `FirebaseSessionEvent` | `sessionId`, `eventType` (`SESSION_START`), `firstSessionId`, `sessionIndex`, `firebaseInstallationId`, `eventTime`, `version`, `device`, `operatingSystem` |
| `DeviceLog` | `eventId`, `sessionId`, and either `log` (`logTime`, `message`) or `breadcrumb` (`eventTime`, `title`, `params`) |
| `Frame` | `file`, `symbol`, `library`, `owner`, `line`, `offset`, `address`, `blamed` |

## Notes

- 64-bit integers such as `line`, `offset`, `used`, and `free` are strings.
- Debug sessions of web apps have `session.sampling.forced` set to `"true"` and `session.sampling.rate` to `"1.0"`.
- `labels` contains the custom attributes of `recordError()` as plain log data. Do not put secrets or personal data into them.
- The official `Event` table also lists `state_update_time`, `first_seen_version`, `last_seen_version`, `first_time_seen`, and `last_time_seen`, which its JSON representation lacks.
- Source: https://firebase.google.com/docs/crashlytics/cloud-logging-schema (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Filters and log-based metrics](./cloud-logging-filtering-and-log-based-metrics.md)
- [Export to Cloud Logging](./cloud-logging-export.md)
- [BigQuery dataset schema](./bigquery-dataset-schema.md)
