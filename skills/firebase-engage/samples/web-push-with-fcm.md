---
source: https://firebase.google.com/docs/cloud-messaging/web/get-started
---

# Web push with FCM

Register a browser by its Firebase installation ID (FID), receive messages in the foreground and background, and send one from Node.js.

## Signature / Usage

### 1. Service worker

Save this as `firebase-messaging-sw.js` in the root of your domain. It shows messages with a `notification` payload while the page is in the background. Snippet taken from https://firebase.google.com/docs/cloud-messaging/web/receive-messages

```javascript
// Give the service worker access to Firebase Messaging.
// Note that you can only use Firebase Messaging here. Other Firebase libraries
// are not available in the service worker.
// Replace 13.5.1 with latest version of the Firebase JS SDK.
importScripts('https://www.gstatic.com/firebasejs/13.5.1/firebase-app-compat.js');
importScripts('https://www.gstatic.com/firebasejs/13.5.1/firebase-messaging-compat.js');

// Initialize the Firebase app in the service worker by passing in
// your app's Firebase config object.
// https://firebase.google.com/docs/web/setup#config-object
firebase.initializeApp({
  apiKey: 'api-key',
  authDomain: 'project-id.firebaseapp.com',
  databaseURL: 'https://project-id.firebaseio.com',
  projectId: 'project-id',
  storageBucket: 'project-id.appspot.com',
  messagingSenderId: 'sender-id',
  appId: 'app-id',
  measurementId: 'G-measurement-id',
});

// Retrieve an instance of Firebase Messaging so that it can handle background
// messages.
const messaging = firebase.messaging();
```

### 2. Page

Adapted (not in the official docs): the separate excerpts are combined into one module with one click handler, and the FID is sent to a placeholder endpoint of your own server.

```javascript
import { initializeApp } from "firebase/app";
import { getMessaging, onMessage, onRegistered, register } from "firebase/messaging";

const firebaseConfig = {
  // ...
};

const app = initializeApp(firebaseConfig);
const messaging = getMessaging(app);

// Set the handler before register(); otherwise register() rejects
onRegistered(messaging, async (installationId) => {
  const response = await fetch('/api/push-registrations', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ installationId }),
  });
  if (!response.ok) {
    console.error('The server did not store the registration', response.status);
  }
});

onMessage(messaging, (payload) => {
  console.log('Message received. ', payload);
});

// Call this from a click handler
export async function enablePush() {
  const permission = await Notification.requestPermission();
  if (permission !== 'granted') {
    return false;
  }
  await register(messaging, { vapidKey: '<YOUR_PUBLIC_VAPID_KEY_HERE>' });
  return true;
}
```

### 3. Server

Adapted (not in the official docs): the send example uses a notification payload and lets errors reach the caller.

```javascript
const { initializeApp } = require('firebase-admin/app');
const { getMessaging } = require('firebase-admin/messaging');

initializeApp();

async function sendToInstallation(fid) {
  const messageId = await getMessaging().send({
    fid: fid,
    notification: {
      title: 'Background Message Title',
      body: 'Background message body',
    },
  });
  console.log('Successfully sent message:', messageId);
  return messageId;
}
```

## Notes

- Use the same Firebase config object in the page and in the service worker. The values above are placeholders.
- The page and the service worker need HTTPS, except on `localhost`.
- `/api/push-registrations` is not part of Firebase. Authenticate the request and store the FID with the user and a timestamp.
- In the foreground no notification appears; `onMessage()` has to update the page.
- Remove stored FIDs that FCM reports as unregistered. See [Error codes](../references/cloud-messaging/error-codes.md).
- The code was checked against the `firebase` 13.5.1 and `firebase-admin` 14.7.0 types but not run.
- Source: https://firebase.google.com/docs/cloud-messaging/web/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/cloud-messaging/web/receive-messages (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/cloud-messaging/send/admin-sdk (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started with FCM for web](../references/cloud-messaging/web-get-started.md)
- [Send with the Admin SDK](../references/cloud-messaging/send-admin-sdk.md)
