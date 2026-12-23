---
source: https://firebase.google.com/docs/cloud-messaging/customize-messages/setting-message-priority
---

# Message priority

Normal and high delivery priority across platforms.

## Signature / Usage

Adapted (not in the official docs): the trailing comma after `title` is removed.

```json
{
  "message":{
    "topic":"subscriber-updates",
    "notification":{
      "body" : "This week's edition is now available.",
      "title" : "NewsMagazine.com"
    },
    "data" : {
      "volume" : "3.21.15",
      "contents" : "http://www.news-magazine.com/world-week/21659772"
    },
    "android":{
      "priority":"normal"
    },
    "apns":{
      "headers":{
        "apns-priority":"5"
      }
    },
    "webpush": {
      "headers": {
        "Urgency": "high"
      }
    }
  }
}
```

## Options / Props

| Priority | Behavior | APNs `apns-priority` |
| --- | --- | --- |
| Normal | Immediate in the foreground; may be delayed for background apps | `5` |
| High | Attempted immediately even in Doze; for time-sensitive, user-visible content | `10` |
| APNs `1` (Apple only) | Prioritizes device power over all else; does not wake the device | `1` |

## Notes

- Data messages sent to Apple devices should use `apns-priority` `5` or `1`; `10` is degraded to `5` by the FCM backend.
- Web push uses the `Urgency` header; platform fields are `android.priority`, `apns.headers`, and `webpush.headers`.
- FCM APIs are not designed for emergency alerts or other life-critical use; such use is prohibited by the terms of service.
- Official example correction: the JSON example has a trailing comma after `"title" : "NewsMagazine.com"`, which is not valid JSON.
- Source: https://firebase.google.com/docs/cloud-messaging/customize-messages/setting-message-priority (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Android message priority](./android-message-priority.md)
- [Message lifespan](./customize-messages-setting-message-lifespan.md)
