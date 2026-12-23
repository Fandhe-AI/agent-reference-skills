---
source: https://firebase.google.com/docs/cloud-messaging/send/admin-sdk
---

# Send with the Admin SDK

Send messages to a single device, many devices, or a list of different messages from Node.js.

## Signature / Usage

To a single device by FID (recommended):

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

By registration token (deprecated):

```javascript
// This registration token comes from the client FCM SDKs.
const registrationToken = 'YOUR_REGISTRATION_TOKEN';

const message = {
  data: {
    score: '850',
    time: '2:45'
  },
  token: registrationToken
};

// Send a message to the device corresponding to the provided
// registration token.
getMessaging().send(message)
  .then((response) => {
    // Response is a message ID string.
    console.log('Successfully sent message:', response);
  })
  .catch((error) => {
    console.log('Error sending message:', error);
  });
```

Same message to many devices.

Adapted (not in the official docs): each failure is reported by input index and error code instead of printing the registrations, and a rejected call is caught.

```javascript
// These Firebase Installation IDs (FIDs) come from the client FCM SDKs.
const fids = [
  'YOUR_REGISTERED_FID_1',
  // ...
  'YOUR_REGISTERED_FID_N'
];

const message = {
  data: {score: '850', time: '2:45'},
  fids: fids,
};

getMessaging().sendEachForMulticast(message)
  .then((response) => {
    console.log(response.successCount + ' messages were sent successfully');
    if (response.failureCount > 0) {
      const failedFids = [];
      response.responses.forEach((resp, idx) => {
        if (!resp.success) {
          failedFids.push(fids[idx]);
          console.error('Send failed, input index', idx, resp.error.code);
        }
      });
      // Use failedFids to retry or clean up; do not log the values.
    }
  })
  .catch((error) => {
    console.error('Error sending messages:', error);
  });
```

Different messages in one call.

Adapted (not in the official docs): failures are reported by input index and error code, and a rejected call is caught.

```javascript
// Create a list containing up to 500 messages.
const messages = [
  {
    notification: { title: 'Price drop', body: '5% off all electronics' },
    fid: 'YOUR_REGISTERED_FID', // Using FID (Recommended)
  },
  {
    notification: { title: 'Price drop', body: '2% off all books' },
    token: 'YOUR_REGISTRATION_TOKEN', // Using token (Deprecated)
  },
  {
    notification: { title: 'Price drop', body: '10% off all shoes' },
    topic: 'readers-club',
  }
];

getMessaging().sendEach(messages)
  .then((response) => {
    console.log(response.successCount + ' messages were sent successfully');
    response.responses.forEach((resp, idx) => {
      if (!resp.success) {
        console.error('Send failed, input index', idx, resp.error.code);
      }
    });
  })
  .catch((error) => {
    console.error('Error sending messages:', error);
  });
```

Send for a different project (sender project service account, target project ID):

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

| Method | Limit | Result |
| --- | --- | --- |
| `send(message)` | 1 target (`fid`, `token`, `topic`, or `condition`) | Message ID string |
| `sendEachForMulticast(message)` | Up to 500 FIDs and/or tokens (`fids`, `tokens`) | `successCount`, `failureCount`, `responses` in input order |
| `sendEach(messages)` | Up to 500 messages | `successCount`, `failureCount`, `responses` |

## Notes

- Import `getMessaging` from `firebase-admin/messaging`; the official snippets omit imports.
- Enable the Cloud Messaging API (V1) on the Cloud Messaging tab of the console settings.
- Cross-project sending: enable the API in the sender project, create a service account there, grant it the Firebase Cloud Messaging API Admin role (`roles/firebasecloudmessaging.admin`) in the target project, and initialize with the sender key and target project ID. Set up the Admin SDK with [the setup guide](https://firebase.google.com/docs/admin/setup).
- During the migration period `token` (and `tokens`) also accept FIDs, but `token` is deprecated; use `fid` once clients register with FIDs.
- The official multicast note says to use the `fid` field; the multicast message type takes `fids` (`FidMulticastMessage` in 14.7.0).
- If both tokens and FIDs are given to a multicast, tokens are processed first. Check `responses[idx].success` to find failed targets.
- Omitted: the token-only variants of the multicast and list examples.
- Source: https://firebase.google.com/docs/cloud-messaging/send/admin-sdk (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Error codes](./error-codes.md)
- [Send to topics](./send-topic-messages.md)
- [Cross-platform customization](./customize-messages-cross-platform.md)
