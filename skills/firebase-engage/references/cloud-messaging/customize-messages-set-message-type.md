---
source: https://firebase.google.com/docs/cloud-messaging/customize-messages/set-message-type
---

# Message types

Notification messages, data messages, and notification messages with a data payload.

## Signature / Usage

Notification message:

```json
{
  "message":{
    "token":"bk3RNwTe3H0:CI2k_HHwgIpoDKCIZvvDMExUdFQ3P1...",
    "notification":{
      "title":"Portugal vs. Denmark",
      "body":"great match!"
    }
  }
}
```

Data message:

```json
{
  "message":{
    "token":"bk3RNwTe3H0:CI2k_HHwgIpoDKCIZvvDMExUdFQ3P1...",
    "data":{
      "Nick" : "Mario",
      "body" : "great match!",
      "Room" : "PortugalVSDenmark"
    }
  }
}
```

Both:

```json
{
  "message":{
    "token":"bk3RNwTe3H0:CI2k_HHwgIpoDKCIZvvDMExUdFQ3P1...",
    "notification":{
      "title":"Portugal vs. Denmark",
      "body":"great match!"
    },
    "data" : {
      "Nick" : "Mario",
      "Room" : "PortugalVSDenmark"
    }
  }
}
```

## Options / Props

| Type | Handling | How to send |
| --- | --- | --- |
| Notification | FCM SDK displays it when the app is in the background; in the foreground your code decides. Always collapsible | Set `notification` (optional `data`) with the Admin SDK or HTTP v1, or use the Notifications composer |
| Data | Your app processes it; only custom key/value pairs | Set `data` |
| Both | Background: notification goes to the tray, data is handled when tapped. Foreground: app receives both | Set `notification` and `data` |

## Notes

- Maximum payload is 4096 bytes for both types; the Firebase console enforces a 1000 character limit.
- Reserved data keys: `from`, `message_type`, and any word starting with `google.`, `gcm.`, or `gcm.notification.`. [Error codes](./error-codes.md) is stricter; avoid every key that starts with `google` or `gcm`.
- The connection to FCM is encrypted but not end to end; see [end-to-end encryption](./encryption.md).
- On Android with `AndroidConfigV2`, use `RemoteNotification` for every user-visible notification; see [AndroidConfigV2](./send-v2-api.md).
- Official payload limits differ between pages: [error codes](./error-codes.md) says 2048 bytes for topic messages and [troubleshooting](./troubleshooting.md) lists notifications up to 2kb.
- Source: https://firebase.google.com/docs/cloud-messaging/customize-messages/set-message-type (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Message priority](./customize-messages-setting-message-priority.md)
- [Collapsible messages](./customize-messages-collapsible-message-types.md)
- [Receive messages on web](./web-receive-messages.md)
