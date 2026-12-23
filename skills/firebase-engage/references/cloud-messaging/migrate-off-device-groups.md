---
source: https://firebase.google.com/docs/cloud-messaging/migrate-off-device-groups
---

# Migrate off device groups

Device group messaging stops working after September 29, 2027; keep your own group-to-token mapping and multicast to it.

## Signature / Usage

1. Export existing tokens before the deadline. Snippet taken from https://firebase.google.com/docs/cloud-messaging/device-group

```http
https://fcm.googleapis.com/fcm/notification?notification_key=APA91bGHXQBB...9QgnYOEURwm0I3lmyqzk2TXQ
Content-Type:application/json
access_token_auth: true
Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA
project_id:SENDER_ID
{}
```

2. Send to the group's tokens (`sendEachForMulticast`). Snippet taken from https://firebase.google.com/docs/cloud-messaging/send/admin-sdk

Adapted (not in the official docs): each failure is reported by input index and error code instead of printing the registrations, and a rejected call is caught.

```javascript
// These registration tokens come from the client FCM SDKs.
const registrationTokens = [
  'YOUR_REGISTRATION_TOKEN_1',
  // ...
  'YOUR_REGISTRATION_TOKEN_N',
];

const message = {
  data: {score: '850', time: '2:45'},
  tokens: registrationTokens,
};

getMessaging().sendEachForMulticast(message)
  .then((response) => {
    if (response.failureCount > 0) {
      const failedTokens = [];
      response.responses.forEach((resp, idx) => {
        if (!resp.success) {
          failedTokens.push(registrationTokens[idx]);
          console.error('Send failed, input index', idx, resp.error.code);
        }
      });
      // Use failedTokens to retry or clean up; do not log the values.
    }
  })
  .catch((error) => {
    console.error('Error sending messages:', error);
  });
```

## Options / Props

| Step | Action |
| --- | --- |
| Own mapping | Store group (for example user ID) to FCM token in persistent storage such as Cloud Firestore, Realtime Database, or a relational database; capture tokens on app start and refresh |
| Export | Use the GET method with the `notification_key`; the data is not retained after September 29, 2027 |
| Send with Admin SDK | `sendEachForMulticast` to send one payload to many tokens |
| Send with HTTP v1 | One request per token, with `token` set |
| Large fanout | Consider topic messaging; it is not a direct replacement (throughput over latency) |

## Notes

- The page contains no code; both snippets are borrowed. New clients should register with FIDs (`fids`) instead of tokens; see [manage registrations](./manage-tokens.md).
- Source: https://firebase.google.com/docs/cloud-messaging/migrate-off-device-groups (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Device groups](./device-group.md)
- [Send with the Admin SDK](./send-admin-sdk.md)
- [Topic messaging](./topic-messaging.md)
