---
source: https://firebase.google.com/docs/cloud-messaging, https://firebase.google.com/docs/cloud-messaging/get-started
---

# Firebase Cloud Messaging overview

Cross-platform messaging service for sending notification and data messages from a trusted environment to Apple, Android, and web client apps.

## Signature / Usage

Snippet taken from https://firebase.google.com/docs/cloud-messaging/send/admin-sdk

```javascript
// This installation ID comes from the client FCM SDKs.
const fid = 'YOUR_REGISTERED_FID';

const message = {
  data: {
    score: '850',
    time: '2:45'
  },
  fid: fid
};

// Send a message to the device corresponding to the provided FID.
getMessaging().send(message)
  .then((response) => {
    // Response is a message ID string.
    console.log('Successfully sent message:', response);
  })
  .catch((error) => {
    console.log('Error sending message:', error);
  });
```

## Options / Props

| Capability / component | Description |
| --- | --- |
| Notification or data messages | Notification messages are displayed to the user; data messages are handled entirely by your app code |
| Targeting | Single devices, groups of devices (deprecated device groups), or devices subscribed to topics |
| Payload size | Up to 4096 bytes to a client app (instant messaging and similar use cases) |
| Trusted environment | Cloud Functions for Firebase or an app server that builds, targets, and sends messages |
| Client app | Apple, Android, or web (JavaScript) app that receives messages through the platform transport |
| Sending options | Firebase Admin SDK, FCM HTTP v1 API, or the Notifications composer in the Firebase console |

## Notes

- Implementation path: (1) set up Firebase and the FCM SDK in the app, (2) add message handling and topic subscription logic in the client, (3) build the sending logic (authentication, send requests, response handling) on the server with the Admin SDK or the server protocol.
- Get-started guides exist per platform. This skill covers [web](./web-get-started.md); for Apple, Android, Flutter, Unity, and C++ use the official pages linked from [Get started](https://firebase.google.com/docs/cloud-messaging/get-started).
- Quickstart sample for web: [firebase/quickstart-js messaging](https://github.com/firebase/quickstart-js/tree/master/messaging).
- The Notifications composer is useful for test messages and for marketing or engagement messages with built-in targeting and analytics, or with imported segments.
- The code block above is borrowed because the overview and get-started pages contain no code.
- Source: https://firebase.google.com/docs/cloud-messaging (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/cloud-messaging/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [FCM architecture](./fcm-architecture.md)
- [Server environment](./server-environment.md)
- [Send with the Admin SDK](./send-admin-sdk.md)
