---
source: https://firebase.google.com/docs/cloud-messaging/cloud-audit-logs
---

# Cloud Audit Logs for the Notifications console

Audit log service name, methods, and permissions of the Firebase Notifications Console API.

## Signature / Usage

Logs Explorer query:

```text
protoPayload.serviceName="gcmcontextualcampaign-pa.googleapis.com"
```

## Options / Props

All methods are `DATA_READ` Data Access logs, require `firebasenotifications.messages.list`, and are not long-running. Filter one method with `protoPayload.methodName="<full name>"`.

| Service (`google.internal.gcm.contextual.campaign.`) | Methods |
| --- | --- |
| `v1.CampaignService` | `GetAnalytics`, `GetAudiences`, `GetFcmStats`, `GetProjectTrackingInfo`, `GetTopicList` |
| `v2.FirebaseNotificationApiService` | `GetAnalyticsLabelList`, `ListCampaigns` |

## Notes

- `ADMIN_WRITE` methods would produce Admin Activity logs; `DATA_READ`, `DATA_WRITE`, and `ADMIN_READ` produce Data Access logs, which must be [enabled](https://cloud.google.com/logging/docs/audit/configure-data-access).
- These logs cover the console's campaign API; see the [IAM roles](./control-access.md) page for who can act.
- Source: https://firebase.google.com/docs/cloud-messaging/cloud-audit-logs (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Control access](./control-access.md)
