---
source: https://firebase.google.com/docs/cloud-messaging/manage-topic-subscriptions
---

# Manage topic subscriptions

Subscribe, unsubscribe, and list topic subscriptions with the Admin SDK or the v1 topic subscription API.

## Signature / Usage

Admin SDK subscribe and unsubscribe.

Adapted (not in the official docs): the `then` handlers report the success count and each failed input, because the promise also resolves when some or all registrations fail.

```javascript
// These registration tokens come from the client FCM SDKs.
const registrationTokens = [
  'YOUR_REGISTRATION_TOKEN_1',
  // ...
  'YOUR_REGISTRATION_TOKEN_n'
];

// Subscribe the devices corresponding to the registration tokens to the
// topic.
getMessaging().subscribeToTopic(registrationTokens, topic)
  .then((response) => {
    // See the MessagingTopicManagementResponse reference documentation
    // for the contents of response.
    console.log('Successfully subscribed to topic:', response.successCount);
    response.errors.forEach(({ index, error }) => {
      console.error('Error subscribing to topic, input index', index, error.code);
    });
  })
  .catch((error) => {
    console.log('Error subscribing to topic:', error);
  });
```

```javascript
// These registration tokens come from the client FCM SDKs.
const registrationTokens = [
  'YOUR_REGISTRATION_TOKEN_1',
  // ...
  'YOUR_REGISTRATION_TOKEN_n'
];

// Unsubscribe the devices corresponding to the registration tokens from
// the topic.
getMessaging().unsubscribeFromTopic(registrationTokens, topic)
  .then((response) => {
    // See the MessagingTopicManagementResponse reference documentation
    // for the contents of response.
    console.log('Successfully unsubscribed from topic:', response.successCount);
    response.errors.forEach(({ index, error }) => {
      console.error('Error unsubscribing from topic, input index', index, error.code);
    });
  })
  .catch((error) => {
    console.log('Error unsubscribing from topic:', error);
  });
```

Server API, subscribe (POST) and response:

```http
POST https://fcm.googleapis.com/v1/projects/${PROJECT_ID}/registrations/${REGISTRATION_ID}/topicSubscriptions?topicName=${TOPIC_NAME}

Content-Type: application/json
Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA

{}
```

Adapted (not in the official docs): the URL is joined to the command and quoted so the shell passes it to `curl`.

```bash
curl -X POST -H "Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA" -H "Content-Type: application/json" -d '{}' \
"https://fcm.googleapis.com/v1/projects/${PROJECT_ID}/registrations/${REGISTRATION_ID}/topicSubscriptions?topicName=${TOPIC_NAME}"
```

Unsubscribe (DELETE).

Adapted (not in the official docs): the URL is joined to the command and quoted.

```bash
curl -X DELETE -H "Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA" -H "Content-Type: application/json" -d '{}' \
"https://fcm.googleapis.com/v1/projects/${PROJECT_ID}/registrations/${REGISTRATION_ID}/topicSubscriptions/${TOPIC_NAME}"
```

List (GET).

Adapted (not in the official docs): the URL is joined to the command and quoted.

```bash
curl -X GET -H "Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA" -H "Content-Type: application/json" \
"https://fcm.googleapis.com/v1/projects/${PROJECT_ID}/registrations/${REGISTRATION_ID}/topicSubscriptions"
```

## Options / Props

| Operation | Request | Permission |
| --- | --- | --- |
| Subscribe | `POST .../registrations/{id}/topicSubscriptions?topicName=` (409 if it exists) | `cloudmessaging.topicSubscriptions.create` |
| Unsubscribe | `DELETE .../registrations/{id}/topicSubscriptions/{topic}` | `cloudmessaging.topicSubscriptions.delete` |
| List | `GET .../registrations/{id}/topicSubscriptions` | `cloudmessaging.topicSubscriptions.list` |

## Notes

- `{id}` is a Firebase Installation ID or registration token. The permissions are in `roles/firebasecloudmessaging.admin`; `roles/firebase.sdkAdminServiceAgent` or custom roles with only `cloudmessaging.messages.create` lack them.
- Admin SDKs that use the v1 API: Node.js 14.5.0+, Python 7.7.0+, Java 9.11.0+, Go 4.22.0+, .NET 3.7.0+. Earlier versions cannot manage subscriptions after September 29, 2027.
- Subscribing to a topic that does not exist creates it. The Admin examples need `getMessaging` from `firebase-admin/messaging` and a `topic` value.
- Subscriptions are not migrated when the FID or token changes; save subscribed topics and resubscribe the new ID. FCM keeps no history, so recover deleted subscriptions from your own record.
- Recovery: a `409` on `POST` can be treated as success, `404` usually means the registration is invalid; spread bulk resubscribes and back off on `429`. Client-side resubscribe on app open no more than once a month.
- The legacy Instance ID API is deprecated and removed on September 29, 2027. Client SDK subscription methods are platform pages not copied here.
- The official curl examples put the URL on its own line without a continuation and leave variables unquoted; fixed as marked above.
- Official example correction: the official handlers log "Successfully subscribed" for any resolved response. In 14.7.0 per-registration failures are in `response.failureCount` and `response.errors[]` (`index`, `error`). Use `index` to find the input; do not log the token itself.
- Percent-encode `REGISTRATION_ID` and `TOPIC_NAME` before you put them in the URL. If a topic name comes from a client, check it on the server against `[a-zA-Z0-9-_.~%]{1,900}` and a list of the topics that user may join.
- Source: https://firebase.google.com/docs/cloud-messaging/manage-topic-subscriptions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Topic messaging](./topic-messaging.md)
- [Send to topics](./send-topic-messages.md)
- [Control access](./control-access.md)
