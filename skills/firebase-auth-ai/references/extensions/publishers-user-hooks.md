---
source: https://firebase.google.com/docs/extensions/publishers/user-hooks
---

# User hooks: Eventarc events and synchronous hooks

Two ways to let installers add their own logic: publish Eventarc events (asynchronous), or call a user-provided function at defined points and wait (synchronous). An extension can use either or both.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. Installed extensions keep running, but users can no longer update, reconfigure, or uninstall them with the console or the CLI, or download their configuration, after that date. Extension authors: see [migrate for publishers](./publishers-migrate.md).

## Signature / Usage

Declare event types in `extension.yaml` (publisher ID, extension name, and event name are required; version is recommended). Users choose which to subscribe to at installation.

```yaml
events:
  - type: publisher-id.extension-name.version.event-name
    description: event-description
  - type: publisher-id.extension-name.version.another-event-name
    description: another-event-description
```

The JavaScript examples on this page are ES modules and can be combined in one file.

Initialize a channel only if events are enabled:

Adapted (not in the official docs): `initializeApp` is imported from `firebase-admin/app`.

```javascript
import { initializeApp } from "firebase-admin/app";
import {getEventarc} from 'firebase-admin/eventarc';

initializeApp();

// Set eventChannel to a newly-initialized channel, or `undefined` if events
// aren't enabled.
const eventChannel =
  process.env.EVENTARC_CHANNEL &&
  getEventarc().channel(process.env.EVENTARC_CHANNEL, {
    allowedEventTypes: process.env.EXT_SELECTED_EVENTS,
  });
```

Publish where you want to expose the hook:

Adapted (not in the official docs): the call is in an async function that waits for `publish()`.

```javascript
// If events are enabled, publish a `complete` event to the configured
// channel.
async function publishComplete(filename) {
  if (!eventChannel) return;
  await eventChannel.publish({
    type: 'firebase.extensions.storage-resize-images.v1.complete',
    subject: filename,  // the name of the original file
    data: {
      // ...
    }
  });
}
```

A user's handler. **It deletes the original image**; check the bucket and project before deploying it.

Adapted (not in the official docs): the imports are added, `exports.` is written as `export const`, `getStorage()` replaces `admin.storage()`, and events without `subject` are skipped.

```javascript
import { getStorage } from "firebase-admin/storage";
import { logger } from "firebase-functions";
import { onCustomEventPublished } from "firebase-functions/v2/eventarc";

export const onimageresized = onCustomEventPublished(
    "firebase.extensions.storage-resize-images.v1.complete",
    (event) => {
      logger.info("Received image resize completed event", event);
      if (!event.subject) return;
      // For example, delete the original.
      return getStorage()
          .bucket("my-project.firebasestorage.app")
          .file(event.subject)
          .delete();
    });
```

For a synchronous hook, add a URL parameter:

```yaml
- param: PREPROCESSING_FUNCTION
  label: Pre-processing function URL
  description: >
    An HTTPS callable function that will be called to transform the input data
    before it is processed by this function.
  type: string
  example: https://us-west1-my-project-id.cloudfunctions.net/preprocessData
  required: false
```

Then call it before the main logic:

Adapted (not in the official docs): ES module syntax, the built-in `fetch`, `async` handler, callable-protocol `POST`, HTTP status check, and rethrow so that a failure fails the function.

```javascript
import * as functions from 'firebase-functions/v1';

const preprocessFunctionURL = process.env.PREPROCESSING_FUNCTION;

export const yourFunctionName = functions.firestore.document("collection/{doc_id}")
    .onWrite(async (change, context) => {
      // PREPROCESSING_FUNCTION hook begins here.
      // If a preprocessing function is defined, call it before continuing.
      if (preprocessFunctionURL) {
        try {
          const response = await fetch(preprocessFunctionURL, {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({data: {}}), // Put the data to send in `data`.
          });
          if (!response.ok) throw new Error(`HTTP ${response.status}`);
        } catch (e) {
          // Preprocessing failure causes the function to fail.
          functions.logger.error("Preprocessor error:", e);
          throw e;
        }
      }
      // End of PREPROCESSING_FUNCTION hook.

      // Main function logic follows.
      // ...
    });
```

## Options / Props

| Environment variable | Content |
| --- | --- |
| `EVENTARC_CHANNEL` | Fully qualified name of the channel the user chose |
| `EXT_SELECTED_EVENTS` | Comma-separated event types the user chose; passed to the channel, the Admin SDK filters out the rest |
| `EVENTARC_CLOUD_EVENT_SOURCE` | CloudEvent source; the Admin SDK sets `source` automatically |

## Notes

- Source: https://firebase.google.com/docs/extensions/publishers/user-hooks (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date and its effects)
- All three are undefined when events aren't enabled at installation.
- Document every event and hook in `PREINSTALL` or `POSTINSTALL`: purpose, where it runs, data (inputs and outputs), and conditions or options.
- **Warn users** not to do anything in handlers or hook functions that might trigger the same extension, causing an infinite loop.
- A synchronous hook calls a user-defined [HTTPS callable function](https://firebase.google.com/docs/functions/http-events) and waits for it, possibly using its return value; an error there should result in an error in the extension.
- Reasons for the adaptations (firebase-functions 7.4.1): `CloudEvent.subject` is optional. Callable functions accept only `POST` with `Content-Type: application/json` and a body whose only key is `data`. `await` needs an `async` function, the official `catch` returns normally so the function would not fail, and `fetch` needs the status check.
- Adapted: the official page mixes `import` with `require()` and `exports.`, which fails in one ES module, and its handler omits the imports. `firebase-admin` 14.7.0 has no `admin.storage()`; use `getStorage()` from `firebase-admin/storage`. In your project, set `"type": "module"` in `package.json`.
- In a real project, the event handler belongs to the user's own functions, not to the extension; call `initializeApp()` there too.
- `publish()` returns a promise, which the official example does not wait for. Also `await` `publishComplete()` in your function, so that the function does not end before the event is sent.
- Like the official example, the request sends no credentials. In `firebase-functions` 7.4.1 a callable function accepts a request without an ID token, but its `auth` context is unset, so the example works only with an endpoint that allows unauthenticated calls. Anyone can call such an endpoint, so validate its input and do not let it do sensitive work.
- The official example uses `node-fetch`. `firebase-admin` 14.7.0 requires Node.js 22 or later, which has a built-in `fetch`.
- More on handlers: [custom event triggers](https://firebase.google.com/docs/functions/custom-events#handle-events). Examples: [Resize Images](https://github.com/firebase/extensions/tree/next/storage-resize-images) publishes to Eventarc after resizing; [Algolia Search](https://github.com/algolia/firestore-algolia-search/) calls a user transform function before writing to Algolia.

## Related

- [Parameters](./publishers-parameters.md)
- [User documentation](./publishers-user-documentation.md)
- [Functions](./publishers-functions.md)
