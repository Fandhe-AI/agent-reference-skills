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
| Android | `android.ttl` | Duration from 0 to 2,419,200 seconds (28 days). REST: string such as `4500s`; Admin SDK: number of milliseconds |
| Web | `webpush.headers.TTL` | Seconds |
| Apple | `apns.headers.apns-expiration` | Expiration date as UNIX seconds in the future; see Apple's APNs documentation |

## Notes

- Without the field, messages are kept up to four weeks on Android and web; for Apple the backend sets `apns-expiration` to 30 days (REST reference, `ApnsConfig`). A `ttl` of 0 is discarded if it cannot be delivered immediately, is not subject to collapsible throttling, and gives the best latency.
- A returned message ID means accepted for delivery, not delivered.
- A connected device in Doze holds low priority messages until it leaves Doze. With a `collapse_key`, a newer message replaces a waiting one.
- If the app was uninstalled when FCM delivers, the message is discarded, the token invalidated, and later sends return `UNREGISTERED` (HTTP 404; `messaging/registration-token-not-registered` or `messaging/installation-id-not-registered` in the Admin SDK). The official page uses the legacy name `NotRegistered`.
- Android devices not connected for over a month: FCM accepts and immediately discards; if the device connects within four weeks of the last data message, `onDeletedMessages()` is called.
- At most 100 non-collapsible messages are stored per Android device; see [collapsible messages](./customize-messages-collapsible-message-types.md).
- The `apns-expiration` value in the example (`1604750400`) is in November 2020. Replace it with a future UNIX timestamp in seconds: APNs stores and retries a notification only until that date.
- Source: https://firebase.google.com/docs/cloud-messaging/customize-messages/setting-message-lifespan (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Collapsible messages](./customize-messages-collapsible-message-types.md)
- [Message priority](./customize-messages-setting-message-priority.md)
