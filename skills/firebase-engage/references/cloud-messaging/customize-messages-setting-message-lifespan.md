---
source: https://firebase.google.com/docs/cloud-messaging/customize-messages/setting-message-lifespan
---

# Message lifespan (TTL)

Control how long FCM stores an undelivered message.

## Signature / Usage

```json
{
  "message":{
    "token":"bk3RNwTe3H0:CI2k_HHwgIpoDKCIZvvDMExUdFQ3P1...",
    "data":{
      "Nick" : "Mario",
      "body" : "great match!",
      "Room" : "PortugalVSDenmark"
    },
    "apns":{
      "headers":{
        "apns-expiration":"1604750400"
      }
    },
    "android":{
      "ttl":"4500s"
    },
    "webpush":{
      "headers":{
        "TTL":"4500"
      }
    }
  }
}
```

## Options / Props

| Platform | Field | Value |
| --- | --- | --- |
| Android | `android.ttl` | Duration from 0 to 2,419,200 seconds (28 days) |
| Web | `webpush.headers.TTL` | Seconds |
| Apple | `apns.headers.apns-expiration` | Expiration date; see Apple's APNs documentation |

## Notes

- Without the field, messages are kept up to four weeks. A `ttl` of 0 is discarded if it cannot be delivered immediately, is not subject to collapsible throttling, and gives the best latency.
- A returned message ID means accepted for delivery, not delivered.
- A connected device in Doze holds low priority messages until it leaves Doze. With a `collapse_key`, a newer message replaces a waiting one.
- If the app was uninstalled when FCM delivers, the message is discarded, the token invalidated, and later sends return `NotRegistered`.
- Android devices not connected for over a month: FCM accepts and immediately discards; if the device connects within four weeks of the last data message, `onDeletedMessages()` is called.
- At most 100 non-collapsible messages are stored per Android device; see [collapsible messages](./customize-messages-collapsible-message-types.md).
- Source: https://firebase.google.com/docs/cloud-messaging/customize-messages/setting-message-lifespan (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Collapsible messages](./customize-messages-collapsible-message-types.md)
- [Message priority](./customize-messages-setting-message-priority.md)
