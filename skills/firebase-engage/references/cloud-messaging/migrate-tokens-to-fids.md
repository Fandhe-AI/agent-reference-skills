---
source: https://firebase.google.com/docs/cloud-messaging/migrate/tokens-to-fids
---

# Migrate from registration tokens to Firebase installation IDs

Replace the deprecated FCM registration token APIs with FID-based registration and sending, including setups with several sender projects.

## Signature / Usage

Web: replace `deleteToken()` with `unregister()`:

```javascript
import { getMessaging, onUnregistered, unregister } from "firebase/messaging";

const messaging = getMessaging();

onUnregistered(messaging, (installationId) => {
  console.log("Unregistered installation ID:", installationId);
  removeRegistrationFromServer(installationId);
});

// Trigger unregistration (replaces deleteToken(messaging)):
await unregister(messaging);
```

HTTP v1 body for `POST https://fcm.googleapis.com/v1/projects/PROJECT_ID/messages:send`.

Adapted (not in the official docs): the request line is moved out of the JSON.

```json
{
  "message": {
    "fid": "YOUR_REGISTERED_FID",
    "notification": {
      "title": "FCM Message",
      "body": "Sent targeting a Firebase Installation ID (FID)"
    }
  }
}
```

Node.js, while both kinds of identifiers are in use (`getMessaging` comes from `firebase-admin/messaging`):

```javascript
// Passed from the client app (either an FID or a legacy registration token):
const messagingTarget = 'MESSAGING_TARGET';
// Use your own custom signal to check whether messagingTarget is an FID:
const isFid = checkCustomFidSignal(messagingTarget);

// Recommended: use `fid` for FIDs and `token` for legacy tokens using your own
// `isFid` signal (or pass `token: messagingTarget` for both during transition):
await getMessaging().send({
  ...(isFid ? { fid: messagingTarget } : { token: messagingTarget }),
  data: { score: '850', time: '2:45' },
});
```

Backend of a secondary project that sends everything through the primary project:

```javascript
import { initializeApp, applicationDefault } from 'firebase-admin/app';
import { getMessaging } from 'firebase-admin/messaging';

initializeApp({
  // Secondary project's service account credential
  // (configured using GOOGLE_APPLICATION_CREDENTIALS)
  credential: applicationDefault(),
  // Primary project's ID
  projectId: 'PRIMARY_PROJECT_ID',
});

// Send messages using getMessaging().send(...) as shown in Step 3.
```

Variant that keeps the secondary project's sender ID for legacy tokens:

```javascript
import { initializeApp, applicationDefault } from 'firebase-admin/app';
import { getMessaging } from 'firebase-admin/messaging';

const credential = applicationDefault();
const secondaryApp = initializeApp({
  credential,
  projectId: 'SECONDARY_PROJECT_ID',
});
const primaryApp = initializeApp({
  credential,
  projectId: 'PRIMARY_PROJECT_ID',
}, 'primary');

// Passed from the client app (either an FID or a legacy registration token):
const messagingTarget = 'MESSAGING_TARGET';
// Use your own custom signal to check whether messagingTarget is an FID:
const isFid = checkCustomFidSignal(messagingTarget);

if (isFid) {
  await getMessaging(primaryApp).send({ fid: messagingTarget, data: { key: 'value' } });
} else {
  await getMessaging(secondaryApp).send({ token: messagingTarget, data: { key: 'value' } });
}
```

## Options / Props

| Feature | Legacy (deprecated) | New |
| --- | --- | --- |
| Target identifier | Registration token | Firebase installation ID (FID) |
| Client registration | `getToken()` returns the token | `register()` returns no FID; `onRegistered()` is required and delivers it |
| Client unregistration | `deleteToken()` | `unregister()`, optional `onUnregistered()` |
| Rotation | `deleteToken()`, then `getToken()` | Delete the FID with the Firebase Installations API; `unregister()` and `register()` reuse the same FID |
| Backend target | `token` / `tokens` | `fid` / `fids` |
| Several senders | One token per sender project | One FID of the primary project, plus cross-project IAM |

| Component | Minimum version |
| --- | --- |
| Web JS SDK (`firebase/messaging`) | 12.14.0 |
| Admin SDK for Node.js | 14.1.0 |

| Step | What to do |
| --- | --- |
| 1. Client registration | Add `onRegistered()`, then replace `getToken()` with `register()`; see [Get started on web](./web-get-started.md) |
| 2. Unregistration | Replace `deleteToken()` with `unregister()` |
| 3. Backend | Store the type of each identifier; send FIDs in `fid` / `fids` and tokens in `token` / `tokens` |
| 4. Several senders | Pick the primary project (the one that the default client app uses), grant each secondary service account `roles/firebasecloudmessaging.admin` on the primary project, and send to `projects/PRIMARY_PROJECT_ID/messages:send` |

## Notes

- Do not call the FID APIs and `getToken()` in the same application.
- Upload the FID on every `onRegistered()` call, even if it did not change. A permanent client-side "already uploaded" flag can make the backend lose the FID; if you must reduce uploads, repeat them after a period such as a week.
- `unregister()` does not delete the FID or its data. The next `register()` normally uses the same FID.
- `fid` and `fids` accept only FIDs and return an error for legacy tokens. The deprecated `token` and `tokens` accept both during the transition but will be removed.
- Tell the two kinds apart with your own signal, such as a type stored at upload time. Do not guess from length or format. `checkCustomFidSignal()` and `removeRegistrationFromServer()` are your own functions.
- When an instance registers with an FID, its legacy tokens stop working in all projects, and sends to them fail with `UNREGISTERED` (HTTP 404). Delete them then.
- Sending through the primary project changes the sender fields, such as `MessagePayload.from` on web, to the primary project's sender ID for non-topic messages. If clients depend on it, use the last example; otherwise put the sender in `data`.
- Sends through the primary project count against its quota; request an increase if needed.
- In a multi-sender setup, share the FID from `onRegistered()` with every backend that sends to the app.
- Omitted: Android, Apple, Flutter, Unity, C++, Java, Python, Go, and C# instructions.
- Source: https://firebase.google.com/docs/cloud-messaging/migrate/tokens-to-fids (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started on web](./web-get-started.md)
- [Manage registrations](./manage-tokens.md)
- [Send with the Admin SDK](./send-admin-sdk.md)
- [Send with the HTTP v1 API](./send-v1-api.md)
