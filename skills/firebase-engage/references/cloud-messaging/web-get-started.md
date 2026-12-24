---
source: https://firebase.google.com/docs/cloud-messaging/web/get-started
---

# Get started with FCM for web

Add the FCM JavaScript SDK, configure VAPID web credentials, request permission, and register the app instance.

## Signature / Usage

Initialize (modular API; the compat namespaced variant is not copied):

```javascript
import { initializeApp } from "firebase/app";
import { getMessaging } from "firebase/messaging";

// TODO: Replace the following with your app's Firebase project configuration
// See: https://firebase.google.com/docs/web/learn-more#config-object
const firebaseConfig = {
  // ...
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);


// Initialize Firebase Cloud Messaging and get a reference to the service
const messaging = getMessaging(app);
```

Request notification permission:

```javascript
function requestPermission() {
  console.log('Requesting permission...');
  Notification.requestPermission().then((permission) => {
    if (permission === 'granted') {
      console.log('Notification permission granted.');
    }
  });
}
```

Register and receive the Firebase Installation ID (FID):

```javascript
import { getMessaging, onRegistered, register } from "firebase/messaging";

const messaging = getMessaging();

// 1. Implement callback to receive the Firebase installation ID upon registration.
// This is triggered every time a manual register() finishes, a FID change
// is detected, or a pushsubscriptionchange event is fired.
onRegistered(messaging, (installationId) => {
  console.log('Registered installation ID:', installationId);

  // Send the Firebase Installation ID to your app server and update the UI if needed.
  sendRegistrationToServer(installationId);
});

// 2. You can also manually trigger registration (recommended on app startup)
register(messaging, {
  vapidKey: '<YOUR_PUBLIC_VAPID_KEY_HERE>'
}).then(() => {
  // Success! The Firebase Installation ID can be used to target messages to this app
  // instance and will be delivered asynchronously to your onRegistered() callback.
}).catch((err) => {
  console.error('An error occurred while registering', err);
});
```

Pass the public VAPID key to `register()`.

Adapted (not in the official docs): the `onRegistered()` handler is set before `register()`, and rejections are handled.

```javascript
import { getMessaging, onRegistered, register } from "firebase/messaging";

const messaging = getMessaging();
onRegistered(messaging, (installationId) => sendRegistrationToServer(installationId));
// Add the public key generated from the Firebase console here.
register(messaging, {vapidKey: "BKagOny0KF_2pCJQ3m....moL0ewzQ8rZu"})
  .catch((err) => console.error('An error occurred while registering', err));
```

Deprecated registration token API:

```javascript
import { getMessaging, getToken } from "firebase/messaging";

// Get registration token. Initially this makes a network call, once retrieved
// subsequent calls to getToken will return from cache.
const messaging = getMessaging();
getToken(messaging, { vapidKey: '<YOUR_PUBLIC_VAPID_KEY_HERE>' }).then((currentToken) => {
  if (currentToken) {
    // Send the token to your server and update the UI if necessary
    // ...
  } else {
    // Show permission request UI
    console.log('No registration token available. Request permission to generate one.');
    // ...
  }
}).catch((err) => {
  console.log('An error occurred while retrieving token. ', err);
  // ...
});
```

## Options / Props

| Item | Description |
| --- | --- |
| Browser support | Browsers with the Push API, including Chrome extensions using it |
| HTTPS | The SDK works only on pages served over HTTPS (service workers). Firebase App Hosting provides a no-cost HTTPS tier |
| `firebase-messaging-sw.js` | Create it (may be empty) in the root of your domain before registering. Not needed if you pass your own `serviceWorkerRegistration` to `register()` or `getToken()` |
| `vapidKey` | Public key of the Web Push certificate key pair |
| `onRegistered(messaging, callback)` | Called when `register()` finishes, the FID changes, or a `pushsubscriptionchange` event fires |
| `register(messaging, options)` | Triggers registration; recommended on app startup. Needs an `onRegistered()` handler set first. Asks for notification permission if it is still undecided |
| `getToken(messaging, options)` | Deprecated token retrieval (first call hits the network, later calls use the cache) |

## Notes

- Do not use both the FID APIs and the deprecated registration token APIs for registration management at the same time.
- Send the FID (or token) to your app server and store it; see [Manage registrations](./manage-tokens.md).
- With the deprecated token APIs, pass the VAPID key to `getToken()` instead of `register()`.
- Upgrading to Web SDK 6.7.0 or later requires enabling the FCM Registration API (`fcmregistrations.googleapis.com`); new projects have it enabled.
- VAPID keys: in the console, Cloud Messaging tab, Web configuration, Web Push certificates, click Generate Key Pair, or import an existing pair (owner-level access required, base64 URL-safe form).
- Test message: keep the app in the background, then create a notification campaign in the Messaging page and use Send test message with the registration token.
- Migration to FIDs: [Migrate from registration tokens to FIDs](./migrate-tokens-to-fids.md).
- Official example correction: the VAPID snippet calls `register()` without an `onRegistered()` handler. `@firebase/messaging` 0.13.4 (`firebase` 13.5.1) then rejects with `messaging/invalid-on-registered-handler` once notification permission is granted (without permission it rejects with `messaging/permission-blocked` first).
- `register()` calls `Notification.requestPermission()` when the permission is `default`, and rejects with `messaging/permission-blocked` when it is not granted. Browsers may require a user gesture for the prompt, so request permission from a click handler first.
- `sendRegistrationToServer()` is your own function, as in the official example.
- Source: https://firebase.google.com/docs/cloud-messaging/web/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Receive messages on web](./web-receive-messages.md)
- [Manage registrations](./manage-tokens.md)
- [Topic subscriptions](./manage-topic-subscriptions.md)
