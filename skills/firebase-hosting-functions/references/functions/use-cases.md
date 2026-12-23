---
source: https://firebase.google.com/docs/functions/use-cases
---

# Cloud Functions use cases

Typical use cases: notifying users, sanitizing and maintaining databases, running intensive tasks in the cloud, and integrating with third-party services.

## Signature / Usage

### Notify users when something interesting happens

Developers can use Cloud Functions to keep users engaged and up to date
with relevant information about an app. Consider, for example, an app that
allows users to follow one another's activities in the app. Each time a user
adds themselves as a follower of another user, a write occurs in the
Realtime Database. Then this write event could trigger a function
to create Firebase Cloud Messaging (FCM) notifications to let the appropriate
users know that they have gained new followers.

1. The function triggers on writes to the Realtime Database path where followers are stored.
2. The function composes a message to send via FCM.
3. FCM sends the notification message to the user's device.

To review working code, see the sample code in GitHub:

- Node.js: [fcm-notifications](https://github.com/firebase/functions-samples/tree/main/Node/fcm-notifications)

#### Other interesting notification use cases

- Send confirmation emails to users subscribing to a newsletter.
- Send a welcome email when a user completes signup.
- Send an SMS confirmation when a user creates a new account.

### Perform database sanitization and maintenance

With Cloud Functions database event handling, you can modify Realtime Database or
Cloud Firestore in response to user behavior, keeping the system in your desired
state. For example, you could monitor write events and change the format
(for example, change to all uppercase) of certain strings in users' messages.
Here's how that could work:

1. The function's database event handler listens for write events on a specific path, and retrieves event data containing the text of a messages.
2. The function processes the text to change strings to uppercase.
3. The function writes the updated text back to the database.

To review working code, see the sample code in GitHub:

- Node.js: [uppercase-rtdb](https://github.com/firebase/functions-samples/tree/main/Node/quickstarts/uppercase-rtdb)

#### Other database sanitization and maintenance use cases

- Purge a deleted user's content from Realtime Database.
- Limit the number of child nodes in a Firebase database.
- Track the number of elements in a Realtime Database list.
- Copy data from Realtime Database to Google Cloud BigQuery.
- Convert text to emoji.
- Manage computed metadata for database records.

Snippet taken from https://firebase.google.com/docs/functions/database-events

Adapted (not in the official docs): the handler exits when the value is not a string, as in [Realtime Database triggers](./database-events.md).
```javascript
// Listens for new messages added to /messages/:pushId/original and creates an
// uppercase version of the message to /messages/:pushId/uppercase
// for all databases in 'us-central1'
exports.makeuppercase = onValueCreated(
  "/messages/{pushId}/original",
  (event) => {
    // Grab the current value of what was written to the Realtime Database.
    const original = event.data.val();
    // Exit when the value is not a string.
    if (typeof original !== "string") {
      return null;
    }
    logger.log("Uppercasing", event.params.pushId, original);
    const uppercase = original.toUpperCase();
    // You must return a Promise when performing
    // asynchronous tasks inside a function, such as
    // writing to the Firebase Realtime Database.
    // Setting an "uppercase" sibling in the
    // Realtime Database returns a Promise.
    return event.data.ref.parent.child("uppercase").set(uppercase);
  },
);
```

### Execute intensive tasks in the cloud instead of in your app

You can take advantage of Cloud Functions to offload to the Google
cloud resource-intensive work (heavy CPU or networking) instead of running it
on a user's device, improving the responsiveness of your app.
For instance, you could write a function
to listen for image uploads to Cloud Storage, download the image to the instance
running the function, modify it, and upload it back to Cloud Storage. Your
modifications could include resizing, cropping, or converting images with tools
like [sharp](https://www.npmjs.com/package/sharp) or
[Pillow](https://pillow.readthedocs.io/en/stable/).

1. A function triggers when an image file is uploaded to Cloud Storage.
2. The function downloads the image and creates a thumbnail version of it.
3. The function writes that thumbnail location to the database, so a client app can find and use it.
4. The function uploads the thumbnail back to Cloud Storage in a new location.
5. The app downloads the thumbnail link.

For a walkthrough of an image processing example, see the guide to
[handling Cloud Storage events](./gcp-storage-events.md).

#### Other examples of batch jobs in the Firebase cloud

- Periodically delete unused Firebase accounts [Node.js](https://github.com/firebase/functions-samples/tree/main/Node/delete-unused-accounts-cron).
- Automatically back up uploaded images [Node.js](https://github.com/firebase/functions-samples/tree/main/Node/taskqueues-backup-images).
- Send bulk email to users.
- Aggregate and summarize data periodically.
- Process a queue of pending work.

### Integrate with third-party services and APIs

Cloud Functions can help your app work better with other services by
calling and exposing web APIs. For instance, an app used for collaboration on
development could post GitHub commits to a workgroup chat room.

1. A user pushes commits to a GitHub repo.
2. An HTTPS function triggers via the [GitHub webhook API](https://developer.github.com/webhooks/).
3. The function sends a notification of the commit to a team Slack channel.

#### Other ways to integrate with third-party services and APIs

- Use Google [Cloud Vision API](https://cloud.google.com/vision/) to analyze and tag uploaded images.
- Translate messages using Google Translate.
- Use [custom auth](https://firebase.google.com/docs/auth/where-to-start#custom-auth) to sign in users.
- Send a request to a webhook on Realtime Database writes.
- Enable full-text search on Realtime Database elements.
- Process payments from users.
- Create auto-responses to phone calls and SMS messages.
- Create a chatbot using Google Assistant.

## Notes

- Corrected: in the official notification steps the product name is missing ("send via ." and "sends the notification message"); it is Firebase Cloud Messaging.
- A webhook endpoint (such as the GitHub example) is public: verify the sender's signature before acting on a request.
- Source: https://firebase.google.com/docs/functions/use-cases (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started](./get-started.md)
- [Authentication triggers](./auth-events.md)
- [Realtime Database triggers](./database-events.md)
- [Cloud Storage triggers](./gcp-storage-events.md)
