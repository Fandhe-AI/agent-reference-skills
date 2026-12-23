---
source: https://firebase.google.com/docs/crashlytics/alerts
---

# Crashlytics alerts

Default alerts by event type, their channels, the permissions they need, and velocity alert thresholds.

## Signature / Usage

Web apps can alert on error spikes with a log-based metric that uses this filter. Snippet taken from https://firebase.google.com/docs/crashlytics/alerts-advanced

```text
logName="projects/PROJECT_ID/logs/firebasetelemetry.googleapis.com%2Fevents"
severity=ERROR
```

## Options / Props

| Alert | Trigger | Web | Mobile email default |
| --- | --- | --- | --- |
| New fatal issue | Crash or ANR not seen before | Email, off by default | Off |
| New non-fatal issue | Non-fatal issue not seen before | Email, off by default | Off |
| Regressed issue | A closed issue occurs again | Email, off by default | On |
| Trending issue | Issue is emerging or trending | No | On |
| Increasing velocity | One issue affects a share of users within 30 minutes | No | Off |

| Channel | Web | Mobile |
| --- | --- | --- |
| Email | New and regressed issues | All alerts |
| Firebase console | No | Regressed and increasing-velocity issues |
| Slack, Jira, PagerDuty (basic integrations) | No | Yes |
| Cloud Monitoring (custom alerts) | Yes | Yes, after export to Cloud Logging |

| Basic integration | Setup in Settings, Integrations | Sent automatically |
| --- | --- | --- |
| Slack | Incoming webhook URL, default channel, posting user | Regressed, increasing velocity |
| Jira | Project URL, login email, API token (Jira Cloud), an issue type named Bug | Nothing |
| PagerDuty | On-screen instructions | Increasing velocity |

| To do this | You need |
| --- | --- |
| Receive mobile alerts | `firebase.projects.update` (Owner, Editor, or Firebase Admin) |
| Receive and configure web alerts | `monitoring.alertPolicies.*` and `monitoring.notificationChannels.*` permissions for list, create, and update (also `alertPolicies.get`), plus `firebasecrashlytics.config.update`. Owner and Editor have them; or combine Monitoring Editor with Firebase Crashlytics Admin |
| Change alert settings | `firebasecrashlytics.config.update` (Crashlytics Admin, Quality Admin, Firebase Admin, Owner, or Editor) |

## Notes

- Configure alerts in the Firebase console, Settings, Alerts page. You can turn alerts on or off for your own account without affecting others.
- Emails go only to individual addresses, not to Google Groups.
- Velocity alerts (mobile only): the alert fires when, within 30 minutes, an issue exceeds the percentage and the minimum number of users, the app has at least 10 users, and no alert was raised before for that issue and version. Defaults: 1% of sessions and 25 users; the minimum is 10 users.
- Velocity alerts need Crashlytics SDK Apple 10.8.0, Android 18.6.0 (BoM 32.6.0), Flutter 3.4.5, or Unity 11.7.0.
- Jira: on-premise installations are not supported. Issues can be linked and unlinked on the issue page. Keep the API token and the Slack webhook URL secret.
- The official pages disagree on which mobile alerts appear in the console: one passage names regressed and increasing-velocity issues, another one trending issues.
- The official pages for default alerts and basic integrations are merged here, because they contain only console steps.
- Source: https://firebase.google.com/docs/crashlytics/alerts-default (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/crashlytics/alerts-basic-integrations (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/crashlytics/alerts (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Advanced alerts](./alerts-advanced.md)
- [Custom alerts with Cloud Monitoring](./cloud-logging-custom-alerts.md)
- [Troubleshooting](./troubleshooting.md)
