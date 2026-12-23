---
source: https://firebase.google.com/docs/cloud-messaging/troubleshooting
---

# Troubleshooting and FAQ

Delivery problems, quota questions, legacy API deprecations, and `AndroidConfigV2` FAQ.

## Signature / Usage

The legacy Instance ID topic APIs stop working after September 29, 2027; the replacement is the v1 topic subscription API. Snippet taken from https://firebase.google.com/docs/cloud-messaging/manage-topic-subscriptions

```http
POST https://fcm.googleapis.com/v1/projects/${PROJECT_ID}/registrations/${REGISTRATION_ID}/topicSubscriptions?topicName=${TOPIC_NAME}

Content-Type: application/json
Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA

{}
```

## Options / Props

| Deprecated API | Action (deadline: September 29, 2027) |
| --- | --- |
| Instance ID info `iid.googleapis.com/iid/info` | Validate tokens with v1 send and `validate_only` true; read subscriptions with the topic subscription API |
| Instance ID topic subscription (`/iid/v1/.../rel/topics`, `batchAdd`, `batchRemove`) | Use the v1 topic subscription API |
| Instance ID `batchImport` (FCM tokens for iOS) | Send with APNs directly, or use the FCM iOS SDK |
| Device group management (`/fcm/notification` and variants) | [Migrate off device groups](./migrate-off-device-groups.md) |
| Device group send through `messages:send` | Endpoint keeps working but rejects group tokens |

| Admin SDK to upgrade for topic management | Impacted | Upgrade to |
| --- | --- | --- |
| Node.js | 14.4.0 and earlier | 14.5.0+ |
| Python | 7.6.0 and earlier | 7.7.0+ |
| Java | 9.10.0 and earlier | 9.11.0+ |
| Go | 4.21.0 and earlier | 4.22.0+ |
| .NET | 3.6.0 and earlier | 3.7.0+ |

## Notes

- Messages not received: check foreground handling of notification messages and firewall restrictions (ports 5228, 5229, 5230; no fixed IPs, allow Google ASN 15169). Use the [FCM troubleshooter](https://firebase.google.com/support/troubleshooter/fcm) and the [status dashboard](https://status.firebase.google.com/cloud-messaging/).
- A backgrounded Android app does not call `onMessageReceived` for notification messages; data arrives with the launch intent when tapped.
- A 404 for an active instance restored from backup: the restored and original instances share a FID, so exclude the Firebase installation file from backup. Android backup rules do not support wildcards: name the exact `PersistedInstallation.<suffix>.json` file found in the app's files directory (the official page writes `PersistedInstallation*.json`).
- FCM can be used standalone. The composer supports audience targeting and analytics but not device groups or data messages; this page lists notifications up to 2kb for both, and data messages up to 4kb for Cloud Messaging only.
- Quota: traffic for a large audience cannot be delivered within 2 minutes; spread over 5 minutes, and start event notifications at least 5 minutes early. No 429 exemptions; quota requests usually take a few business days, mostly within 2 weeks. Temporary events: up to 1 month, file 1 month ahead ([throttling](./throttling-and-quotas.md) states 15 or 30 days).
- Deprecation timeline: 12 months without downgrade, errors after September 29, 2027. New users can onboard the deprecated APIs before January 1, 2027 ([device groups](./device-group.md) says new projects cannot after December 1, 2026).
- Upgraded Admin SDKs need `cloudmessaging.topicSubscriptions.create` and `.delete` (`roles/firebasecloudmessaging.admin`).
- `AndroidConfigV2`: legacy `AndroidConfig` stays supported for multiple years after GA; all Android versions that Google supports; older clients get `onMessageReceived()`; with `mutable_content: true`, return `NotificationResponse` within 20 seconds; background suppression up to 25%; `createCancel(tag, id)` and `FcmNotificationManager` handle cancel or multiple posts; custom `RemoteViews` work.
- The page has no code; the request above is borrowed.
- Percent-encode `REGISTRATION_ID` and `TOPIC_NAME` in the request above; see [topic subscriptions](./manage-topic-subscriptions.md).
- Source: https://firebase.google.com/docs/cloud-messaging/troubleshooting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Error codes](./error-codes.md)
- [Throttling and quotas](./throttling-and-quotas.md)
- [Send with AndroidConfigV2](./send-v2-api.md)
