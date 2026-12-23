---
source: https://firebase.google.com/docs/cloud-messaging/send-topic-messages
---

# Send to topics and conditions

Send to a topic or a boolean condition of topics with the Admin SDK or HTTP v1 API.

## Signature / Usage

Topic:

```javascript
// The topic name can be optionally prefixed with "/topics/".
const topic = 'highScores';

const message = {
  data: {
    score: '850',
    time: '2:45'
  },
  topic: topic
};

// Send a message to devices subscribed to the provided topic.
getMessaging().send(message)
  .then((response) => {
    // Response is a message ID string.
    console.log('Successfully sent message:', response);
  })
  .catch((error) => {
    console.log('Error sending message:', error);
  });
```

```http
POST https://fcm.googleapis.com/v1/projects/myproject-b5ae1/messages:send HTTP/1.1

Content-Type: application/json
Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA
{
  "message":{
    "topic" : "foo-bar",
    "notification" : {
      "body" : "This is a Firebase Cloud Messaging Topic Message!",
      "title" : "FCM Message"
      }
   }
}
```

Adapted (not in the official docs): the stray `HTTP/1.1` after the URL is removed.

```bash
curl -X POST -H "Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA" -H "Content-Type: application/json" -d '{
  "message": {
    "topic" : "foo-bar",
    "notification": {
      "body": "This is a Firebase Cloud Messaging Topic Message!",
      "title": "FCM Message"
    }
  }
}' https://fcm.googleapis.com/v1/projects/myproject-b5ae1/messages:send
```

Condition:

```javascript
// Define a condition which will send to devices which are subscribed
// to either the Google stock or the tech industry topics.
const condition = '\'stock-GOOG\' in topics || \'industry-tech\' in topics';

// See documentation on defining a message payload.
const message = {
  notification: {
    title: '$FooCorp up 1.43% on the day',
    body: '$FooCorp gained 11.80 points to close at 835.67, up 1.43% on the day.'
  },
  condition: condition
};

// Send a message to devices subscribed to the combination of topics
// specified by the provided condition.
getMessaging().send(message)
  .then((response) => {
    // Response is a message ID string.
    console.log('Successfully sent message:', response);
  })
  .catch((error) => {
    console.log('Error sending message:', error);
  });
```

Adapted (not in the official docs): the trailing comma is removed.

```http
POST https://fcm.googleapis.com/v1/projects/myproject-b5ae1/messages:send HTTP/1.1

Content-Type: application/json
Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA
{
   "message":{
    "condition": "'dogs' in topics || 'cats' in topics",
    "notification" : {
      "body" : "This is a Firebase Cloud Messaging Topic Message!",
      "title" : "FCM Message"
    }
  }
}
```

Adapted (not in the official docs): the body is wrapped in `message`, the trailing comma is removed, and the single quotes of the condition are written as `'\''` inside the quoted payload.

```bash
curl -X POST -H "Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA" -H "Content-Type: application/json" -d '{
  "message": {
    "notification": {
      "title": "FCM Message",
      "body": "This is a Firebase Cloud Messaging Topic Message!"
    },
    "condition": "'\''dogs'\'' in topics || '\''cats'\'' in topics"
  }
}' https://fcm.googleapis.com/v1/projects/myproject-b5ae1/messages:send
```

## Options / Props

| Field | Description |
| --- | --- |
| `topic` | Topic name; the `/topics/` prefix is optional in the Admin SDK |
| `condition` | Boolean expression over topics such as `'a' in topics && ('b' in topics \|\| 'c' in topics)`; up to five topics, parentheses first, then left to right |

## Notes

- Client apps must be subscribed first. A fanout request, once received, cannot be cancelled by API, console, or Firebase support.
- For frequent combinations of topics, create a dedicated topic instead of a condition.
- The official curl condition example omits the `message` wrapper, nests single quotes inside a single-quoted argument, and both it and the REST example have trailing commas; the topic curl example ends with `HTTP/1.1`. All are fixed as marked above.
- If a topic name or condition comes from a client, check it on the server against `[a-zA-Z0-9-_.~%]{1,900}` and a list of allowed topics; do not build a condition from raw input.
- Source: https://firebase.google.com/docs/cloud-messaging/send-topic-messages (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Topic messaging](./topic-messaging.md)
- [Manage topic subscriptions](./manage-topic-subscriptions.md)
- [Send with the HTTP v1 API](./send-v1-api.md)
