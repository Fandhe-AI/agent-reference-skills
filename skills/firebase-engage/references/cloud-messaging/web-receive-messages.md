---
source: https://firebase.google.com/docs/cloud-messaging/web/receive-messages, https://firebase.google.com/docs/cloud-messaging/receive-messages
---

# Receive messages on web

Handle FCM messages in the foreground with `onMessage` and in the background in the service worker.

## Signature / Usage

Foreground:

```javascript
// Handle incoming messages. Called when:
// - a message is received while the app has focus
// - the user clicks on an app notification created by a service worker
//   `messaging.onBackgroundMessage` handler.
import { getMessaging, onMessage } from "firebase/messaging";

const messaging = getMessaging();
onMessage(messaging, (payload) => {
  console.log('Message received. ', payload);
  // ...
});
```

Initialize Firebase in `firebase-messaging-sw.js` (requires bundling the service worker):

```javascript
import { initializeApp } from "firebase/app";
import { getMessaging } from "firebase/messaging/sw";

// Initialize the Firebase app in the service worker by passing in
// your app's Firebase config object.
// https://firebase.google.com/docs/web/setup#config-object
const firebaseApp = initializeApp({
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
const messaging = getMessaging(firebaseApp);
```

Without a bundler, use the compat scripts.

Adapted (not in the official docs): the SDK version in `importScripts` is raised from 13.0.0 to 13.5.1.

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

Customize the notification for background data messages:

```javascript
import { getMessaging } from "firebase/messaging/sw";
import { onBackgroundMessage } from "firebase/messaging/sw";

const messaging = getMessaging();
onBackgroundMessage(messaging, (payload) => {
  console.log('[firebase-messaging-sw.js] Received background message ', payload);
  // Customize notification here
  const notificationTitle = 'Background Message Title';
  const notificationOptions = {
    body: 'Background Message body.',
    icon: '/firebase-logo.png'
  };

  self.registration.showNotification(notificationTitle,
    notificationOptions);
});
```

Set a click link from the send request.

Adapted (not in the official docs): a stray line containing only a comma is removed from the `message` object.

```http
https://fcm.googleapis.com/v1/projects/<YOUR-PROJECT-ID>/messages:send
Content-Type: application/json
Authorization: bearer <YOUR-ACCESS-TOKEN>

{
  "message": {
    "notification": {
      "title": "Background Message Title",
      "body": "Background message body"
    },
    "webpush": {
      "fcm_options": {
        "link": "https://dummypage.com"
      }
    }
  }
}
```

## Options / Props

| App state | Notification | Data | Both |
| --- | --- | --- | --- |
| Foreground | `onMessage` | `onMessage` | `onMessage` |
| Background (service worker) | `onBackgroundMessage` (display notification automatically shown) | `onBackgroundMessage` | `onBackgroundMessage` (display notification automatically shown) |

## Notes

- The page must handle `onMessage` in all cases. To receive it, the app must define `firebase-messaging-sw.js`, or pass an existing service worker to `getToken()`.
- All messages received in the background trigger a display notification; set options in the send request or in the service worker.
- `webpush.fcm_options.link` sets the page opened on click (an already open tab is focused). Click actions support only secure HTTPS URLs. Data messages do not support it, so add a notification payload or handle clicks in the service worker.
- To customize click behavior, register the `notificationclick` handler before importing FCM, otherwise FCM may overwrite it.
- Practices: use `icon` for a recognizable image, make `title` specific, do not repeat the site name or domain, and add `fcm_options.link`.
- The send example is request lines plus JSON although the official page labels it JavaScript; the placeholder `link` value is the official one. The `message` needs a target (for example `fid`) before it can be sent.
- Official example correction: the `message` object of the send example starts with a line containing only `,`, which is not valid JSON.
- The official compat example loads SDK 13.0.0 and its comment says to replace it with the latest version; the two `importScripts` URLs and that comment use 13.5.1, the `firebase` version this skill pins.
- The platform-neutral [Receive messages](https://firebase.google.com/docs/cloud-messaging/receive-messages) page only links to per-platform guides and is merged here.
- Source: https://firebase.google.com/docs/cloud-messaging/web/receive-messages (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/cloud-messaging/receive-messages (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started on web](./web-get-started.md)
- [Message types](./customize-messages-set-message-type.md)
- [Topic messaging](./topic-messaging.md)
