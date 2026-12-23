---
source: https://firebase.google.com/docs/cloud-messaging/send/firebase-console, https://firebase.google.com/docs/cloud-messaging/ai-insights
---

# Send from the Firebase console

Notifications composer fields, the keys that the console uses for them, and AI campaign insights.

## Signature / Usage

Payload shape corresponding to the composer's title, text, and custom data fields. Snippet taken from https://firebase.google.com/docs/cloud-messaging/customize-messages/set-message-type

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

| Key | Console field label | Description |
| --- | --- | --- |
| `notification.title` | Notification title | Notification title |
| `notification.body` | Notification text | Notification body text |
| `data` | Custom data | Your key/value pairs, delivered as a data payload for the app to handle |
| `sound` (console name; see Notes for the API fields) | Sound | Sound to play when the device receives a notification |
| `time_to_live` (console name; see Notes for the API fields) | Expires | How long in seconds the message is kept in FCM storage while the device is offline |

## Notes

- The composer offers less flexibility and scale than the Admin SDK or HTTP v1 API, but suits testing and targeted marketing; A/B testing is available in the console. Non-technical users can send messages with it once the app handles them.
- Some composer targeting (app version, language, browser type and version, user properties) is not available through the server API.
- Scheduled messages that are not yet in progress can be cancelled. Once a fanout is in progress it cannot be cancelled by you or by Firebase support.
- AI insights: requires Gemini in Firebase enabled, FCM or In-App Messaging enabled, and at least one campaign. In DevOps & Engagement, Messaging, click Generate AI insights after campaign data loads. See [pricing](https://firebase.google.com/docs/ai-assistance/gemini-in-firebase#pricing).
- `sound` and `time_to_live` are the key names in the official console table, not fields of the HTTP v1 `Message`. When you send with the API, set the sound in `android.notification.sound` or `apns.payload.aps.sound`, and the lifespan in `android.ttl`, the `apns-expiration` header in `apns.headers`, or the `TTL` header in `webpush.headers` (see [Message lifespan](./customize-messages-setting-message-lifespan.md)).
- The official key table is broken in both renderings; it is rebuilt here with the official wording.
- Neither source page contains code; the payload above is borrowed.
- Source: https://firebase.google.com/docs/cloud-messaging/send/firebase-console (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/cloud-messaging/ai-insights (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Message types](./customize-messages-set-message-type.md)
- [Message lifespan](./customize-messages-setting-message-lifespan.md)
- [Control access](./control-access.md)
