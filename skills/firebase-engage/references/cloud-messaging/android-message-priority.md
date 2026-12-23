---
source: https://firebase.google.com/docs/cloud-messaging/android-message-priority
---

# Android message priority

High versus normal priority on Android, deprioritization, and notification delegation.

## Signature / Usage

Adapted (not in the official docs): a `fid` target is added, because the API rejects a message without one.

```json
{
  "message": {
      "fid": "YOUR_REGISTERED_FID",
      "notification": {
          "body": "Purchase exceeding $500 detected",
          "title": "Credit card purchase"
      },
      "data": {
          "purchaser": "Your child",
          "items": "Gravity Defier Sneakers"
      },
      "android": {
          "priority": "high"
      },
      "apns": {
          "headers": {
              "apns-priority": "5"
          }
      }
  }
}
```

## Options / Props

| Priority | Behavior |
| --- | --- |
| Normal (default for data messages) | Immediate when awake; in Doze delivery may be delayed until the device exits Doze |
| High (default for notification messages) | Attempted immediately, may wake the device; should result in user-facing notifications |

| Opt out of delegation | How |
| --- | --- |
| App level | Manifest `<meta-data android:name="firebase_messaging_notification_delegation_enabled" android:value="false"/>` |
| App instance | `setNotificationDelegationEnabled(...)` |
| Per message | `AndroidNotification.proxy` set to `DENY` (REST) or `'deny'` (Node.js Admin SDK) |

## Notes

- With `AndroidConfigV2`, urgency comes from the message type instead of `priority`; use `RemoteNotification` for user-visible notifications.
- Deprioritization: if high priority messages do not lead to visible notifications, FCM may lower them to normal or delegate them to Google Play services, judged over 7 days per app instance.
- Delegation (Beta, subject to change) applies on Android Q+ with Google Play services 19054000+, to HTTP v1 messages only, not console or legacy sends. Analytics of proxied notifications need FCM SDK 24.0.0+ and are reported only once the app starts.
- Measure with `getPriority()` against `getOriginalPriority()`, or with the FCM Data API; delivery metrics may drop by up to 15% because proxied notifications are not counted.
- In `onMessageReceived` show the notification immediately; for longer work use `WorkManager` (expedited job for high priority) or a foreground service, and avoid network calls before display.
- Test high priority in Doze with the official Doze testing instructions. Sends from the console cannot set Android-specific fields.
- The official app-level opt-out names the BigQuery export key `delivery_metrics_exported_to_big_query_enabled`; it is corrected to the delegation key defined in firebase-android-sdk `ProxyNotificationInitializer.java` (commit `21a9f912862bfbd801690a9f88dce22366bec8ac`).
- The official page calls normal the default priority without a condition. The REST reference (`AndroidMessagePriority`) gives `NORMAL` for data messages and `HIGH` for notification messages. Set `priority` explicitly.
- Source: https://firebase.google.com/docs/cloud-messaging/android-message-priority (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Message priority](./customize-messages-setting-message-priority.md)
- [Message delivery reports](./understand-delivery.md)
- [Send with AndroidConfigV2](./send-v2-api.md)
