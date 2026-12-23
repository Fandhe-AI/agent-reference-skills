---
source: https://firebase.google.com/docs/cloud-messaging/fcm-architecture
---

# FCM architecture

Components that build, transport, and receive messages, and the lifecycle of a message.

## Signature / Usage

Snippet taken from https://firebase.google.com/docs/cloud-messaging/send/v1-api

```http
POST https://fcm.googleapis.com/v1/projects/myproject-b5ae1/messages:send HTTP/1.1

Content-Type: application/json
Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA

{
   "message":{
      "token":"bk3RNwTe3H0:CI2k_HHwgIpoDKCIZvvDMExUdFQ3P1...",
      "notification":{
        "body":"This is an FCM notification message!",
        "title":"FCM Message"
      }
   }
}
```

On success the backend answers with the message ID it generated. Snippet taken from https://firebase.google.com/docs/cloud-messaging/send/v1-api

```json
{
  "name":"projects/myproject-b5ae1/messages/0:1500415314455276%31bd1c9631bd1c96"
}
```

## Options / Props

| Component | Role |
| --- | --- |
| Composing tools | The Notifications composer creates notification requests in a GUI. Full automation and all message types need a trusted server environment with the Admin SDK or the server protocol (Cloud Functions for Firebase, App Engine, or your own server) |
| FCM backend | Accepts message requests, fans out topic messages, and generates metadata such as the message ID |
| Platform transport layer | Routes to the device and applies platform configuration: Android transport layer (ATL), Apple Push Notification service (APNs), or the Web push protocol |
| FCM SDK on the device | Displays the notification or handles the message depending on foreground/background state and app logic |

## Notes

- Lifecycle flow: (1) the client app instance registers to receive messages, (2) a message is composed and a send request goes to the FCM backend, (3) the backend generates the message ID and passes the message to the platform transport layer, (4) when the device is online the transport delivers it, (5) the client app receives the message or notification.
- ATL is restricted to approved Android devices with Google Play services, Chrome browsers, and specific Google hardware offerings.
- Platform-level transport layers are outside the core FCM product and may be subject to their own terms; Android routing through ATL falls under the Google APIs terms of service.
- The official page describes registration as obtaining a registration token; registration is moving to Firebase Installation IDs (FIDs), see [Manage registrations](./manage-tokens.md).
- The architecture page contains no code, so the request and response above are borrowed from the v1 API page.
- Source: https://firebase.google.com/docs/cloud-messaging/fcm-architecture (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Overview](./overview.md)
- [Send with the HTTP v1 API](./send-v1-api.md)
- [Message delivery reports](./understand-delivery.md)
