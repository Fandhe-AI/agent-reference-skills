---
source: https://firebase.google.com/docs/functions/get-started
---

# Get started: write, test, and deploy your first functions

Tutorial that creates an HTTP function and a Cloud Firestore trigger, runs them in the Local Emulator Suite, and deploys them.

## Signature / Usage
### Full sample
Adapted (not in the official docs): `addmessage` rejects a missing, empty, repeated, or oversized `text` parameter with a 400 response, and `makeuppercase` exits when `original` is not a string.
```javascript
// The Cloud Functions for Firebase SDK to create Cloud Functions and triggers.
const {logger} = require("firebase-functions");
const {onRequest} = require("firebase-functions/https");
const {onDocumentCreated} = require("firebase-functions/firestore");

// The Firebase Admin SDK to access Firestore.
const {initializeApp} = require("firebase-admin/app");
const {getFirestore} = require("firebase-admin/firestore");

initializeApp();

// Example limit, far below the 1 MiB maximum size of a Firestore document.
const MAX_TEXT_BYTES = 10000;

// Take the text parameter passed to this HTTP endpoint and insert it into
// Firestore under the path /messages/:documentId/original
exports.addmessage = onRequest(async (req, res) => {
  // Grab the text parameter.
  const original = req.query.text;
  if (typeof original !== "string" || original.length === 0) {
    res.status(400).json({error: "Provide exactly one non-empty text parameter."});
    return;
  }
  if (Buffer.byteLength(original, "utf8") > MAX_TEXT_BYTES) {
    res.status(400).json({error: "The text parameter is too long."});
    return;
  }
  // Push the new message into Firestore using the Firebase Admin SDK.
  const writeResult = await getFirestore()
    .collection("messages")
    .add({original: original});
  // Send back a message that we've successfully written the message
  res.json({result: `Message with ID: ${writeResult.id} added.`});
});

// Listens for new messages added to /messages/:documentId/original
// and saves an uppercased version of the message
// to /messages/:documentId/uppercase
exports.makeuppercase = onDocumentCreated("/messages/{documentId}", (event) => {
  // Grab the current value of what was written to Firestore.
  const original = event.data.data().original;
  // Exit when the value is not a string.
  if (typeof original !== "string") {
    return null;
  }

  // Access the parameter `{documentId}` with `event.params`
  logger.log("Uppercasing", event.params.documentId, original);

  const uppercase = original.toUpperCase();

  // You must return a Promise when performing
  // asynchronous tasks inside a function
  // such as writing to Firestore.
  // Setting an 'uppercase' field in Firestore document returns a Promise.
  return event.data.ref.set({uppercase}, {merge: true});
});
```
You can emulate functions in any Firebase project, but to deploy functions, your project must be on the [Blaze pricing plan](https://firebase.google.com/pricing).
### Set up the CLI and initialize the project
> [!IMPORTANT]
> **Important:** Cloud Functions and the Firebase CLI support Node.js versions 22 and 24. Versions 18 and 20 are decommissioned. See [Set runtime options](./manage-functions.md) for important information regarding ongoing support for these versions of Node.js.

`npm install -g firebase-tools`

Update the CLI and the SDKs regularly, inside the `functions` folder of your Firebase project:
```bash
npm install firebase-functions@latest firebase-admin@latest --save
npm install -g firebase-tools
```
1. Run `firebase login` to log in via the browser and authenticate the Firebase CLI.
2. Go to your Firebase project directory.
3. Run `firebase init firestore`. For this tutorial, you can accept the default values when prompted for Firestore rules and index files. If you haven't used Cloud Firestore in this project yet, you'll also need to select a starting mode and location for Firestore as described in [Get started with Cloud Firestore](https://firebase.google.com/docs/firestore/quickstart#create).
4. Run `firebase init functions`. The CLI prompts you to choose an existing codebase or initialize and name a new one. When you're just getting started, a single codebase in the default location is adequate; later, as your implementation expands, you might want to [organize functions in codebases](./organize-functions.md).
5. The CLI gives you these options for language support:

   - JavaScript
   - TypeScript
   - Python

   For this tutorial, select **JavaScript** or **Python** . For authoring in TypeScript, see [Write Functions with TypeScript](https://firebase.google.com/docs/functions/typescript).
6. The CLI gives you an option to install dependencies. This is safe to decline if you want to manage dependencies in another way.

For Node.js, the `package.json` file created during initialization contains an important key: `"engines": {"node": "22"}`. This specifies your Node.js version for writing and deploying functions. You can [select other supported versions](https://firebase.google.com/docs/functions/manage-functions#set-node.js).
### How the two functions behave
The "add message" function is an HTTP endpoint. Any request to the endpoint results in request and response objects passed to the the request handler for your platform ([`onRequest()`](https://firebase.google.com/docs/reference/functions/2nd-gen/node/firebase-functions.https#httpsonrequest) or [`on_request`](https://firebase.google.com/docs/reference/functions/python/firebase_functions.https_fn#on_request)).

HTTP functions are synchronous (similar to [callable functions](./callable.md)), so you should send a response as quickly as possible and defer work using Cloud Firestore. The "add message" HTTP function passes a text value to the HTTP endpoint and inserts it into the database under the path `/messages/:documentId/original`.

The "make uppercase" function executes when Cloud Firestore is written to, defining the document to listen on. For performance reasons, you should be as specific as possible.

Braces---for example, `{documentId}`---surround "parameters," wildcards that expose their matched data in the callback. Cloud Firestore triggers the callback whenever new messages are added.

> [!CAUTION]
> **Caution:** Be careful to avoid any situation in which the function's result actually retriggers the function, creating an infinite loop --- for example, a function triggered by writes to a specific Cloud Firestore document that terminates by writing to that same path. Also make sure to write functions in an [idempotent](https://en.wikipedia.org/wiki/Idempotence) way, so that they produce the same result if they run multiple times for a single event.

In Node.js, event-driven functions such as Cloud Firestore events are asynchronous. The callback function should return either a `null`, an Object, or a [Promise](https://developer.mozilla.org/en/docs/Web/JavaScript/Reference/Global_Objects/Promise). If you do not return the promise of asynchronous work, the function can finish before that work completes, and the work can be lost. Failed events are retried only when you enable [retries](./retries.md). See [Sync, Async, and Promises](./terminate-functions.md).
### Emulate
1. Run `firebase emulators:start` and check the output for the URL of the Emulator Suite UI. It defaults to [localhost:4000](http://localhost:4000), but may be hosted on a different port on your machine. Enter that URL in your browser to open the Emulator Suite UI.

2. Check the output of the `firebase emulators:start` command for the URL of the HTTP function. It will look similar to `http://localhost:5001/MY_PROJECT/us-central1/addmessage`, except that:

   1. `MY_PROJECT` will be replaced with your project ID.
   2. The port may be different on your local machine.
3. Add the query string `?text=uppercaseme` to the end of the function's URL. This should look something like: `http://localhost:5001/MY_PROJECT/us-central1/addmessage?text=uppercaseme`. Optionally, you can change the message "uppercaseme" to a custom message.

4. Create a new message by opening the URL in a new tab in your browser.
### Deploy
1. Run this command to deploy your functions:

   ```
    firebase deploy --only functions
    
   ```

   After you run this command, the Firebase CLI outputs the URL for any HTTP function endpoints. In your terminal, you should see a line like the following:

   Adapted (not in the official docs): the function name matches the export.
   ```text
   Function URL (addmessage): https://us-central1-MY_PROJECT.cloudfunctions.net/addmessage
   ```

   The URL contains your project ID as well as a region for the HTTP function. Though you don't need to worry about it now, some production HTTP functions should specify a [location](https://firebase.google.com/docs/functions/locations) to minimize network latency.

   If you encounter access errors such as "Unable to authorize access to project," try checking your [project aliasing](https://firebase.google.com/docs/cli#project_aliases).
2. Using the URL output by the CLI, add a text query parameter, and open it in a browser:

   Adapted (not in the official docs): the function name matches the export.
   ```text
   https://us-central1-MY_PROJECT.cloudfunctions.net/addmessage?text=uppercasemetoo
   ```

   The function executes, stores the text string in Cloud Firestore, and returns a JSON message with the document ID. This write event triggers the "make uppercase" function, which writes an uppercase version of the string.

After deploying and executing functions, you can view logs in the [Google Cloud console](https://console.cloud.google.com/functions/list). If you need to [delete functions](./manage-functions.md) in development or production, use the Firebase CLI.

In production, you may want to optimize function performance and control costs by setting minimum and maximum numbers of instances to run. See [Control scaling behavior](./manage-functions.md) for more information on these runtime options.

> [!NOTE]
> **Note:** Deployment of functions from Firebase CLI is subject to rate limits. See [Quota limits for Firebase CLI deployment](./quotas.md).

## Notes
- Corrected: the official page still lists Node.js 20 (and 18) as usable versions. The runtime table bundled with `firebase-tools` 16.0.1 gives decommission dates of 2025-10-30 for Node.js 18 and 2026-10-30 for Node.js 20, after which the CLI refuses to deploy them; Node.js 22 and 24 are GA and 26 is beta (checked 2026-12-23). The CLI itself requires Node.js 22 or later.
- Corrected: the generated `package.json` example `"engines": {"node": "18"}` in the official text is shown here with `22`.
- Corrected: the official text and URLs say `addMessage`, but the sample exports `addmessage`. Function URLs follow the exported names.
- Corrected: the official text says the function redirects the browser to the Firebase console, but the `addmessage` sample returns a JSON message with `res.json()`.
- Corrected: the official text says that a function that returns nothing times out and is retried. According to [Sync, async, and promises](./terminate-functions.md) and [Retry asynchronous functions](./retries.md), a function keeps running only until the returned promise settles, and retries are off by default.
- Adapted: the official `addmessage` sample stores `req.query.text` without checking it. The value is `undefined` when the parameter is missing and an array when it is repeated, which breaks the Firestore write or `toUpperCase()` in `makeuppercase`. The endpoint is also unauthenticated; add authorization and adjust the example `MAX_TEXT_BYTES` limit to your app before production use.
- Console steps for creating a Firebase project are omitted.
- Adapted: the uppercase sample exits when `original` is missing or not a string, because any client with write access can store another type and `toUpperCase()` would throw.
- Source: https://firebase.google.com/docs/functions/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Manage functions](./manage-functions.md)
- [Run functions locally](./local-emulator.md)
- [Cloud Firestore triggers](./firestore-events.md)
- [Sync, async, and promises](./terminate-functions.md)
