---
source: https://firebase.google.com/docs/cloud-messaging/control-access
---

# Control who can send messages

IAM roles for people and service accounts that use FCM.

## Signature / Usage

Backends should use Application Default Credentials instead of downloaded keys. Snippet taken from https://firebase.google.com/docs/cloud-messaging/send/admin-sdk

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

| Role | Send | Campaigns | Server topic subscriptions | Delete installations | APNs/Web Push credentials | Create service account keys |
| --- | --- | --- | --- | --- | --- | --- |
| `roles/owner`, `roles/editor` | Yes | Yes | Yes | Yes | Yes | Yes |
| `roles/firebase.admin` | Yes | Yes | Yes | Yes | Yes | No |
| `roles/firebasemessagingcampaigns.admin` | No | Yes, with Firebase Viewer | No | No | No | No |
| `roles/firebasecloudmessaging.admin` | Yes | No | Yes | No | No | No |
| `roles/viewer`, `roles/firebase.viewer`, `roles/firebasecloudmessaging.viewer` | No | View only | View only | No | No | No |
| `roles/firebasemessagingcampaigns.viewer` | No | View only | No | No | No | No |

| Who | Roles |
| --- | --- |
| Campaign authors | Firebase messaging campaigns Admin and Firebase Viewer |
| Campaign viewers | Firebase Viewer |
| Sending backends | Firebase Cloud Messaging API Admin on a dedicated service account |

## Notes

- Grant the narrowest role; reserve Owner, Editor, and Firebase Admin for project administrators, and do not use the default Admin SDK service account for sending.
- Do not grant the deprecated `roles/firebasenotifications.admin` or `.viewer`; they cannot send or publish.
- Use a separate test project, and send test messages to individual devices, not to topics.
- Prefer ADC or test sends over downloaded keys; if a key is needed, keep it secret and follow key management practices. Removing a person's roles does not revoke downloaded keys.
- When someone leaves: remove IAM roles (including service accounts), delete or rotate keys, keep at least two Owners, and review campaigns and push credentials.
- The page has no code; the initialization above is borrowed.
- Source: https://firebase.google.com/docs/cloud-messaging/control-access (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Audit logs](./cloud-audit-logs.md)
- [Server environment](./server-environment.md)
