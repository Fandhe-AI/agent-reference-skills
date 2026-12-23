---
source: https://firebase.google.com/docs/cloud-messaging/customize-messages/collapsible-message-types
---

# Collapsible messages

A newer collapsible message replaces an undelivered older one.

## Signature / Usage

A preview `AndroidConfigV2` background sync request that sets `collapse_key`. Snippet taken from https://firebase.google.com/docs/cloud-messaging/send/v2-api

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

| Type | Behavior | How to set |
| --- | --- | --- |
| Non-collapsible | Every message is delivered (order not guaranteed). Android stores at most 100; beyond that all are discarded and the app is told | Default for all messages except notification messages |
| Collapsible | A newer message replaces an older related one | `collapseKey` (Admin SDK) or `collapse_key` (REST) in AndroidConfig, `apns-collapse-id` (ApnsConfig), `Topic` (WebpushConfig) |

## Notes

- At most four different collapse keys per device at once; which ones are kept beyond that is undetermined. The default key is the app package name.
- Topic messages with no payload are collapsible by default. Notification messages are always collapsible and ignore `collapse_key`.
- Throttling of collapsible messages: burst of 20 messages per app per device, refill of 1 every 3 minutes.
- Collapsible messages are preferred for performance when no message must be kept. The page has no code; the request above is borrowed.
- Source: https://firebase.google.com/docs/cloud-messaging/customize-messages/collapsible-message-types (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Message lifespan](./customize-messages-setting-message-lifespan.md)
- [Throttling and quotas](./throttling-and-quotas.md)
