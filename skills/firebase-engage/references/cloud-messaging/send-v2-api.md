---
source: https://firebase.google.com/docs/cloud-messaging/send/v2-api
---

# Send with AndroidConfigV2 (preview)

Preview `android_v2` configuration with `remote_notification` and `background_sync` message types, and migration from `AndroidConfig`.

## Signature / Usage

Endpoint:

```http
POST https://fcm.googleapis.com/v1/projects/YOUR_PROJECT_ID/messages:send HTTP/1.1
Authorization: Bearer YOUR_OAUTH_ACCESS_TOKEN
Content-Type: application/json
```

Auto-rendered urgent notification:

```http
POST https://fcm.googleapis.com/v1/projects/myproject-b5ae1/messages:send HTTP/1.1
Content-Type: application/json
Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA

{
  "message": {
    "token": "bk3RNwTe3H0:CI2k_HHwgIpoDKCIZvvDMExUdFQ3P1...",
    "notification": {
      "title": "FCM Message",
      "body": "This is an FCM notification message!"
    },
    "android_v2": {
      "ttl": "3600s",
      "remote_notification": {
        "mutable_content": false,
        "notification": {
          "title": "Order update",
          "body": "Your order has been shipped!",
          "icon": "ic_notification_custom",
          "sound": "default",
          "tag": "alert_tag_1",
          "id": 100
        }
      }
    }
  }
}
```

Mutable notification (the app can modify it on device):

```http
POST https://fcm.googleapis.com/v1/projects/myproject-b5ae1/messages:send HTTP/1.1
Content-Type: application/json
Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA

{
  "message": {
    "token": "bk3RNwTe3H0:CI2k_HHwgIpoDKCIZvvDMExUdFQ3P1...",
    "data": {
      "encrypted_content": "U2FsdGVkX19vN2m+",
      "sender_id": "user_98124"
    },
    "android_v2": {
      "ttl": "3600s",
      "remote_notification": {
        "mutable_content": true,
        "use_as_v1_data_message": true,
        "notification": {
          "title": "New message",
          "body": "You have a new message",
          "tag": "chat_alert",
          "id": 1001
        }
      }
    }
  }
}
```

Non-urgent background sync:

```http
POST https://fcm.googleapis.com/v1/projects/myproject-b5ae1/messages:send HTTP/1.1
Content-Type: application/json
Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA

{
  "message": {
    "token": "bk3RNwTe3H0:CI2k_HHwgIpoDKCIZvvDMExUdFQ3P1...",
    "data": {
      "score": "FETCH_UPDATES",
      "sync_action": "FETCH_UPDATES"
    },
    "android_v2": {
      "ttl": "86400s",
      "collapse_key": "app_state_sync",
      "background_sync": {}
    }
  }
}
```

## Options / Props

| Feature | `AndroidConfig` (v1) | `AndroidConfigV2` |
| --- | --- | --- |
| Field | `message.android` | `message.android_v2` |
| Priority | Explicit `priority: "high"` or `"normal"` | Implied by the union: `remote_notification` (urgent) or `background_sync` (non-urgent) |
| Posting | App calls `NotificationManager.notify()` | FCM SDK and GMS Core post directly or via `NotificationResponse` |
| Client callbacks | `onMessageReceived`, `onDeletedMessages` | `onNotificationReceived`, `onBackgroundSyncReceived`, `onDeletedMessages` |
| Collapsibility | Varied; explicit setting | Both types can be collapsible; not collapsible by default |

| `android_v2` field | Description |
| --- | --- |
| `ttl`, `collapse_key`, `data`, `restricted_package_name` | Common parameters |
| `remote_notification.notification` | Recommended content; also the fallback notification when `mutable_content` is true |
| `remote_notification.mutable_content` | Default false (GMS Core renders without running app code); true invokes `onNotificationReceived()` |
| `remote_notification.use_as_v1_data_message` | Delivers a pure data message to older v1 client installations |
| `background_sync` | For silent sync; do not post user-visible notifications from it (may be batched or delayed) |

| Android client behavior (preview) | Detail |
| --- | --- |
| Callback deadline | `onNotificationReceived()` must return a `NotificationResponse` within 20 seconds, else GMS Core posts the fallback |
| Suppression | Up to 25% of background `RemoteNotification` traffic may be suppressed; above that GMS Core posts the fallback. Foreground suppressions and apps with unrestricted background usage are exempt |
| Unimplemented callbacks | Delivered through `onMessageReceived()` instead |

## Notes

- Preview: subject to the Pre-GA Offerings Terms; available as is with possibly limited support. The 20 second timeout and 25% threshold may change before GA.
- Backward compatible on all Android versions: FCM translates for older client SDKs, so server changes need not wait for client updates.
- Use `RemoteNotification` for every message that shows a user-visible notification.
- Grant a dedicated service account `roles/firebasecloudmessaging.admin` and request the `firebase.messaging` scope when minting tokens.
- End-to-end encrypted notifications: send `mutable_content: true` with ciphertext in `data` and a generic backup `notification`; the app decrypts in `onNotificationReceived()`.
- Omitted: Android client setup (EAP SDK `firebase-messaging:26.1.0-eap01`) and the Kotlin/Java callback code; see the official page.
- The official comparison table is broken in both renderings; it is rebuilt here with the official wording.
- Source: https://firebase.google.com/docs/cloud-messaging/send/v2-api (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Send with the HTTP v1 API](./send-v1-api.md)
- [Android message priority](./android-message-priority.md)
- [End-to-end encryption](./encryption.md)
