---
source: https://firebase.google.com/docs/cloud-messaging/server-environment
---

# Server environment

Requirements, credentials, and server options for sending FCM messages.

## Signature / Usage

Snippet taken from https://firebase.google.com/docs/cloud-messaging/send/admin-sdk

```javascript
import { initializeApp, applicationDefault } from 'firebase-admin/app';

initializeApp({
  // The credential is configured to be the sender project's service
  // account key via the environment variable GOOGLE_APPLICATION_CREDENTIALS
  credential: applicationDefault(),
  projectId: '<TARGET_PROJECT_ID>',
});
```

## Options / Props

| Credential | Description |
| --- | --- |
| Project ID | Unique identifier of the Firebase project, used in requests to the v1 HTTP endpoint. Found in Firebase console Settings, General |
| Registration token | Unique string identifying each client app instance; required for single app instance and device group messaging. Keep it secret |
| Sender ID | Unique number created with the project (same as the project number), shown on the Cloud Messaging tab; identifies senders allowed to message the client app |
| Access token | Short-lived OAuth 2.0 token of a service account of the project that authorizes HTTP v1 requests |

| Server option | Notes |
| --- | --- |
| Firebase Admin SDK (recommended) | Handles authentication and authorization; sends to single instances, topics, conditions, and device groups; manages topic subscriptions; builds platform-specific payloads. Node.js, Java, Python, C#, Go |
| FCM HTTP v1 API | Raw REST protocol: an authorized `POST` with a JSON body. The Admin SDK is built on it |

## Notes

- A trusted environment (for example Cloud Functions for Firebase or a Google-managed cloud environment) must send properly formatted requests, retry with exponential back-off, and store server credentials and client registration tokens securely.
- Targets: topic name, condition, FCM registration token, or device group name (deprecated, removed on September 29, 2027). Payloads can be a notification, data, or both.
- Enable the Firebase Cloud Messaging API (V1) in the Cloud Messaging settings of the project before using the Admin SDK.
- Both the Admin SDK and the v1 protocol require the project ID and authorized send requests; see [HTTP v1 authorization](./send-v1-api.md).
- The official credential table is broken in both the Markdown and HTML renderings; it is rebuilt here with the official wording.
- The server environment page contains no code; the initialization above is borrowed (it also shows the cross-project `projectId` option).
- Source: https://firebase.google.com/docs/cloud-messaging/server-environment (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Send with the Admin SDK](./send-admin-sdk.md)
- [Network configuration](./network-configuration.md)
- [Control access](./control-access.md)
