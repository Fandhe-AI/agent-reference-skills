---
source: https://firebase.google.com/docs/functions/pubsub-events
---

# Pub/Sub triggers

Run code when a message is published to a Pub/Sub topic.

## Signature / Usage
### Import
```javascript
const {onMessagePublished} = require("firebase-functions/pubsub");
const logger = require("firebase-functions/logger");
```
### Trigger the function
You must specify the Pub/Sub topic name that you want to trigger your function, and set the event within the event handler:
```javascript
exports.hellopubsub = onMessagePublished("topic-name", (event) => {
```
### Read a JSON payload
The payload for the Pub/Sub message is accessible from the message object returned to your function. For messages with JSON in the Pub/Sub message body, the Firebase SDK for Cloud Functions has a helper property to decode the message. For example, here is a message published with a simple JSON payload:
```bash
gcloud pubsub topics publish topic-name --message '{"name":"Xenia"}'
```
```javascript
  // Get the `name` attribute of the PubSub message JSON body.
  let name = null;
  try {
    name = event.data.message.json.name;
  } catch (e) {
    logger.error("PubSub message was not JSON", e);
  }
```
### Read a non-JSON payload
Other, non-JSON payloads are contained in the Pub/Sub message as base64 encoded strings in the message object. To read a message like the following, you must decode the base64 encoded string as shown:
```bash
gcloud pubsub topics publish topic-name --message 'MyMessage'
```
```javascript
// Decode the PubSub Message body.
const message = event.data.message;
const messageBody = message.data
  ? Buffer.from(message.data, "base64").toString()
  : null;
```
### Read message attributes
Pub/Sub message can be sent with data attributes set in the publish command. For example, you could publish a message with a `name` attribute:
```bash
gcloud pubsub topics publish topic-name --attribute name=Xenia
```
```javascript
// Get the `name` attribute of the message.
const name = event.data.message.attributes.name;
```

## Notes
- Pub/Sub messages are base64-encoded; the encoded size counts toward the event size limit.
- Publishing commands require a topic that exists in your project.
- Source: https://firebase.google.com/docs/functions/pubsub-events (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Retry asynchronous functions](./retries.md)
- [Quotas and limits](./quotas.md)
- [Create and handle custom event triggers](./custom-events.md)
