---
source: https://firebase.google.com/docs/functions/custom-events
---

# Create and handle custom event triggers

Publish CloudEvents to Eventarc channels and trigger functions on them, including events from Firebase Extensions.

## Signature / Usage
> [!NOTE]
> **Note:** This feature is a public preview. This means that the functionality might change in backward-incompatible ways. A preview release is not subject to any SLA or deprecation policy and may receive limited or no support.

All custom events conform to the [CloudEvents JSON event format](https://cloud.google.com/eventarc/docs/workflows/cloudevents) and are published to [Eventarc](https://cloud.google.com/eventarc/docs/overview). Eventarc [usage fees](https://cloud.google.com/eventarc/pricing) apply.
### Publish an event to the default channel
To publish an event from a trusted server (or another function) using the default channel:
```javascript
import {getEventarc} from 'firebase-admin/eventarc';

getEventarc().channel().publish({
    type: 'achieved-leaderboard',
    subject: 'Welcome to the top 10',
    data: {
      message: 'You have achieved the nth position in our leaderboard!  To see . . .'
    }
});

```
In addition to automatically creating the default channel, Firebase sets the environment variable `EVENTARC_CLOUD_EVENT_SOURCE`, which specifies the source of the event. If you are publishing events outside of Cloud Functions for Firebase, you'll need to explicitly add the `source` field in your event payload.
### Handle custom events
```javascript
const {onCustomEventPublished} = require("firebase-functions/eventarc");
const logger = require("firebase-functions/logger");
const {initializeApp} = require("firebase-admin/app");
const {getFirestore} = require("firebase-admin/firestore");

```
In your function code, pass in the event name as shown for the example function:
Adapted (not in the official docs): `replaceAll` is used instead of `replace`.
```javascript
exports.onimageresized = onCustomEventPublished(
  "firebase.extensions.storage-resize-images.v1.complete",
  (event) => {
    logger.info("Received image resize completed event", event);
    // For example, write resized image details into Firestore.
    return getFirestore()
      .collection("images")
      .doc(event.subject.replaceAll("/", "_")) // original file path
      .set(event.data); // resized images paths and sizes
  },
);
```
### Non-default channels
In cases where a custom event is published on a non-default channel, you'll need to specify the channel in your function code. For example, if you want to handle events that are published in a non-default channel for the `us-west1` location, you need to specify the channel as shown:
```javascript
import { onCustomEventPublished } from "firebase-functions/v2/eventarc";

export const func = onCustomEventPublished(
    {
      eventType: "firebase.extensions.storage-resize-images.v1.complete",
      channel: "locations/us-west1/channels/firebase",
      region: "us-west1",
    },
    (event) => { ... });
```
### Channels
Eventarc events are published into [channels](https://cloud.google.com/eventarc/docs/third-parties/create-channels). Channels are a way to group related events and manage access permissions. When you install an extension or deploy a function that consumes custom events, Firebase automatically creates a default channel named `firebase` in the `us-central1` region. The Firebase Admin SDK provides an `eventarc` subpackage for publishing to channels.

Custom channels can be useful for cases where you have special permission needs or other requirements, and don't want the same level of visibility and access for all events. You can create your own channels using the [Google Cloud console](https://console.cloud.google.com/eventarc/channels). Publishing and subscribing for events must be done on the same channel.

## Notes
- Custom events are labeled public preview on the official page.
- Eventarc usage fees apply.
- Adapted: the official sample calls `replace("/", "_")`, which changes only the first slash. A file path with more slashes would still contain `/` and be read as a nested document path, so `replaceAll` is used.
- `subject` is optional in the `firebase-functions` 7.4.1 `CloudEvent` type. Check it before use when you handle events from publishers that may omit it.
- Source: https://firebase.google.com/docs/functions/custom-events (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Pub/Sub triggers](./pubsub-events.md)
- [Firebase Alerts triggers](./alert-events.md)
- [Run functions locally](./local-emulator.md)
